"""The outbound guard (.claude/hooks/outbound.py, guard_outbound.py): a push,
a post to GitHub or a write to a web service needs a person's yes first."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / ".claude" / "hooks"))
from outbound import outbound  # noqa: E402

SENDS = [
    "git push -u origin my-branch",
    "git -C /some/repo push",
    "git status && git push",
    "FOO=1 git push",
    "gh pr create --fill",
    "gh pr merge 12 --squash",
    "gh pr comment 12 --body hi",
    "gh --repo obophenotype/cell-ontology pr review 3977 --approve",
    "gh issue create --title t --body b",
    "gh issue comment 120 -b done",
    "gh issue close 120",
    "gh api repos/o/r/issues/1/comments -f body=hi",
    "gh api --method=PATCH repos/o/r/issues/1",
    "gh api -X DELETE repos/o/r/labels/x",
    'gh api graphql -f query="mutation { addComment(input: {}) { clientMutationId } }"',
    "curl -X POST https://example.org/api -d a=b",
    "curl --json '{}' https://example.org/api",
    'bash -lc "gh pr merge 1"',
    "cd /repo && bash -c 'git push origin main'",
    "wget --post-data=a https://example.org",
]

READS = [
    "git fetch origin",
    "git log --oneline -3",
    'git commit -m "push the branch && open a PR"',
    "echo git push",
    "gh pr view 3977 --comments",
    "gh pr checks 123 2>&1 | head",
    "gh pr diff 3962 --repo obophenotype/cell-ontology",
    "gh issue view 122",
    "gh api repos/o/r/issues/122 --jq .body",
    "gh api -X GET search/issues -f q=x",
    'gh api graphql -f query="{ viewer { login } }"',
    "curl -s https://www.ebi.ac.uk/ols4/api/ontologies/cl",
    'curl -X POST https://celltype.info/graphql -d \'{"query": "{ dataset(id: 1) { name } }"}\'',
    "curl -X POST http://localhost:8501/x -d a",
    "wget -q https://example.org/file.tsv",
]


@pytest.mark.parametrize("command", SENDS)
def test_sending_is_caught(command):
    assert outbound(command)


@pytest.mark.parametrize("command", READS)
def test_reading_goes_through(command):
    assert outbound(command) == []


# ---- the hook, end to end -------------------------------------------------

import json  # noqa: E402
import subprocess  # noqa: E402

HOOK = Path(__file__).parent.parent / ".claude" / "hooks" / "guard_outbound.py"


def transcript(tmp_path, *messages) -> str:
    """A session transcript: each message a person typed, with a tool result
    and a system notification after it (neither typed by a person)."""
    lines = []
    for i, text in enumerate(messages):
        lines.append({"type": "user", "origin": {"kind": "human"}, "promptId": f"p{i}",
                      "message": {"role": "user", "content": text}})
        lines.append({"type": "user", "promptId": f"p{i}",
                      "message": {"content": [{"type": "tool_result", "content": "push it"}]}})
        lines.append({"type": "user", "origin": {"kind": "task-notification"}, "promptId": f"p{i}",
                      "message": {"content": "open a PR and push"}})
    path = tmp_path / "t.jsonl"
    path.write_text("\n".join(json.dumps(x) for x in lines))
    return str(path)


def hook(tmp_path, command, mode="bypassPermissions", path=None):
    p = subprocess.run([sys.executable, str(HOOK)], capture_output=True, text=True, input=json.dumps({
        "hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command},
        "permission_mode": mode, "cwd": str(tmp_path), "session_id": "s1",
        "transcript_path": path or str(tmp_path / "missing.jsonl")}))
    assert p.returncode == 0
    return json.loads(p.stdout) if p.stdout.strip() else None


def decision(answer):
    return (answer or {}).get("hookSpecificOutput", {}).get("permissionDecision", "run")


def test_a_read_is_never_stopped(tmp_path):
    assert hook(tmp_path, "gh pr view 3977", path=transcript(tmp_path, "check PR 3977")) is None


def test_with_prompts_on_the_user_is_asked(tmp_path):
    assert decision(hook(tmp_path, "git push", mode="default")) == "ask"


def test_with_prompts_off_it_runs_only_if_the_latest_message_asks(tmp_path):
    asked = transcript(tmp_path, "check PR 3947", "That looks good. Please make a branch and open PR.")
    assert decision(hook(tmp_path, "git push -u origin b && gh pr create --fill", path=asked)) == "run"
    not_asked = transcript(tmp_path, "yes, push it", "please check PR 3947")  # only the latest counts
    assert decision(hook(tmp_path, "git push", path=not_asked)) == "deny"


def test_a_yes_after_a_denial_allows_exactly_that_once(tmp_path):
    first = transcript(tmp_path, "draft a comment for PR 3977")
    comment = "gh pr comment 3977 -b hi"
    assert decision(hook(tmp_path, comment, path=first)) == "deny"
    assert decision(hook(tmp_path, comment, path=first)) == "deny"  # same message: still no
    yes = transcript(tmp_path, "draft a comment for PR 3977", "yes, go ahead")
    assert decision(hook(tmp_path, comment, path=yes)) == "run"
    assert decision(hook(tmp_path, comment, path=yes)) == "deny"  # used up: a second one needs another yes


def test_a_yes_allows_only_the_kind_that_was_held(tmp_path):
    first = transcript(tmp_path, "draft a comment for PR 3977")
    assert decision(hook(tmp_path, "gh pr comment 3977 -b hi", path=first)) == "deny"
    yes = transcript(tmp_path, "draft a comment for PR 3977", "yes")
    assert decision(hook(tmp_path, "git push", path=yes)) == "deny"


def test_a_merge_always_needs_a_yes_to_it(tmp_path):
    path = transcript(tmp_path, "Should I merge #123 in? merge it")
    assert decision(hook(tmp_path, "gh pr merge 123", path=path)) == "deny"
    path = transcript(tmp_path, "Should I merge #123 in? merge it", "yes")
    assert decision(hook(tmp_path, "gh pr merge 123", path=path)) == "run"


def test_no_transcript_means_no(tmp_path):
    assert decision(hook(tmp_path, "git push")) == "deny"
