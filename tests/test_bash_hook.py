"""The Bash hook (.claude/hooks/check_bash_changes.py), end to end in a throwaway git repo."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from test_decisions import GOOD

HOOK = Path(__file__).parent.parent / ".claude" / "hooks" / "check_bash_changes.py"


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "decisions.jsonl").write_text(json.dumps(GOOD) + "\n")
    for args in (["init", "-q"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x"]):
        subprocess.run(["git", *args], cwd=tmp_path, check=True)
    return tmp_path


def run_command(repo: Path, command: str) -> subprocess.CompletedProcess:
    """What Claude Code does: the hook before, the command, the hook after."""
    hook = {"tool_use_id": "t1", "cwd": str(repo), "tool_input": {"command": command}}
    def call(event):
        return subprocess.run([sys.executable, str(HOOK)], input=json.dumps({**hook, "hook_event_name": event}),
                              capture_output=True, text=True)
    assert call("PreToolUse").returncode == 0
    subprocess.run(command, shell=True, cwd=repo, check=True)
    return call("PostToolUse")


def test_a_new_decision_through_the_cli_passes(repo):
    line = json.dumps({**GOOD, "date": "2026-11-06"})
    p = run_command(repo, f"echo '{line}' >> data/decisions.jsonl  # stands in for: just mark-cap-done")
    assert p.returncode == 0 and p.stdout == ""
    assert not (repo / ".cache" / "bash_hook" / "t1.json").exists()


def test_a_bad_new_decision_is_blocked(repo):
    line = json.dumps({**GOOD, "action": "bogus"})
    p = run_command(repo, f"echo '{line}' >> data/decisions.jsonl  # just")
    assert p.returncode == 2 and "'bogus' is not one of" in p.stderr


def test_changing_an_earlier_decision_is_blocked(repo):
    p = run_command(repo, "sed -i 's/Courtney/Someone/' data/decisions.jsonl")
    assert p.returncode == 2 and "an existing decision was changed" in p.stderr


def test_an_edit_by_hand_under_data_warns(repo):
    line = json.dumps({**GOOD, "date": "2026-11-06"})
    p = run_command(repo, f"echo '{line}' >> data/decisions.jsonl")
    assert p.returncode == 0 and "didn't use the CLI" in p.stdout


def test_only_files_the_command_changed_are_checked(repo):
    # Already broken before the command, and not touched by it: not this command's doing.
    (repo / "data" / "decisions.jsonl").write_text("{not json\n")
    p = run_command(repo, "echo hi > notes.txt")
    assert p.returncode == 0 and p.stdout == ""


def test_a_stale_note_from_an_interrupted_command_is_removed(repo):
    stale = repo / ".cache" / "bash_hook" / "gone.json"
    stale.parent.mkdir(parents=True)
    stale.write_text("{}")
    subprocess.run(["touch", "-d", "2 days ago", str(stale)], check=True)
    run_command(repo, "true")
    assert not stale.exists()
