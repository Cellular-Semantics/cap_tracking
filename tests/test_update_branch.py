"""update-branch: bring main into a branch, keeping both sides' decisions."""

import subprocess
from pathlib import Path

from cap_tracking import checks, update_branch

LOG = "data/decisions.jsonl"


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def write(repo: Path, rel: str, text: str) -> None:
    (repo / rel).parent.mkdir(parents=True, exist_ok=True)
    (repo / rel).write_text(text)


def make_repo(tmp_path: Path, union: bool = True) -> Path:
    """A repo with a shared log on main and a branch, each of which then adds a decision."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "t@example.org")
    git(repo, "config", "user.name", "T")
    if union:
        write(repo, ".gitattributes", f"{LOG} merge=union\n")
    write(repo, LOG, '{"n": 1}\n{"n": 2}\n')
    write(repo, "notes.md", "a\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "base")
    git(repo, "switch", "-qc", "branch")
    write(repo, LOG, '{"n": 1}\n{"n": 2}\n{"branch": 1}\n')
    git(repo, "commit", "-qam", "branch decision")
    git(repo, "switch", "-q", "main")
    write(repo, LOG, '{"n": 1}\n{"n": 2}\n{"main": 1}\n')
    git(repo, "commit", "-qam", "main decision")
    git(repo, "switch", "-q", "branch")
    return repo


def test_base_first_puts_the_incoming_lines_before_the_branchs():
    assert update_branch.base_first("a\nb\n", "a\nb\nm\n", "a\nb\nx\n") == "a\nb\nm\nx\n"


def test_base_first_keeps_a_line_both_sides_added_once():
    assert update_branch.base_first("a\n", "a\nsame\nm\n", "a\nsame\n") == "a\nsame\nm\n"


def test_base_first_refuses_when_a_side_changed_an_old_line():
    assert update_branch.base_first("a\nb\n", "a\nB\nm\n", "a\nb\nx\n") is None
    assert update_branch.base_first("a\nb\n", "a\nb\n", "a\nx\n") is None


def test_both_sides_decisions_are_kept_with_mains_first(tmp_path):
    repo = make_repo(tmp_path)
    code, msg = update_branch.merge("main", repo)
    assert code == 0, msg
    assert (repo / LOG).read_text() == '{"n": 1}\n{"n": 2}\n{"main": 1}\n{"branch": 1}\n'
    assert git(repo, "status", "--porcelain") == ""  # merge committed
    assert len(git(repo, "log", "-1", "--format=%P").split()) == 2  # a real merge commit
    # what CI checks: main's log is the start of the branch's
    res, new = checks.append_only(git(repo, "show", f"main:{LOG}"), (repo / LOG).read_text())
    assert res.problems == [] and new == 4


def test_it_works_without_the_union_rule_too(tmp_path):
    """A clone where git reports a real conflict on the log is resolved the same way."""
    repo = make_repo(tmp_path, union=False)
    code, msg = update_branch.merge("main", repo)
    assert code == 0, msg
    assert (repo / LOG).read_text() == '{"n": 1}\n{"n": 2}\n{"main": 1}\n{"branch": 1}\n'


def test_another_conflicting_file_is_left_to_a_person(tmp_path):
    repo = make_repo(tmp_path)
    write(repo, "notes.md", "branch\n")
    git(repo, "commit", "-qam", "branch notes")
    git(repo, "switch", "-q", "main")
    write(repo, "notes.md", "main\n")
    git(repo, "commit", "-qam", "main notes")
    git(repo, "switch", "-q", "branch")
    before = git(repo, "rev-parse", "HEAD")
    code, msg = update_branch.merge("main", repo)
    assert code == 1 and "notes.md" in msg
    assert git(repo, "rev-parse", "HEAD") == before  # nothing changed
    assert git(repo, "status", "--porcelain") == ""  # merge undone


def test_an_up_to_date_branch_is_left_alone(tmp_path):
    repo = make_repo(tmp_path)
    assert update_branch.merge("main", repo)[0] == 0
    code, msg = update_branch.merge("main", repo)
    assert code == 0 and "up to date" in msg


def test_a_plain_union_merge_now_passes_the_since_check():
    """git's own union merge puts the branch's lines first; --since (CI) accepts
    that as long as every line of the base is kept, unchanged and in order."""
    base = '{"n": 1}\n{"n": 2}\n{"main": 1}\n'
    union = '{"n": 1}\n{"n": 2}\n{"branch": 1}\n{"main": 1}\n'
    res, new = checks.keeps_in_order(base, union)
    assert res.problems == [] and new == {3}
    changed = '{"n": 1}\n{"n": 2}\n{"branch": 1}\n{"main": 2}\n'
    res, _ = checks.keeps_in_order(base, changed)
    assert res.problems and "line 3" in res.problems[0]
    reordered = '{"n": 2}\n{"n": 1}\n{"main": 1}\n'
    assert checks.keeps_in_order(base, reordered)[0].problems
