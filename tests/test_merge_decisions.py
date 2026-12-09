"""The decisions.jsonl merge driver (cap_tracking.merge_decisions)."""

import subprocess
import sys
from pathlib import Path

from cap_tracking import merge_decisions

REPO = Path(__file__).resolve().parents[1]
BASE = "a\nb\n"


def test_the_incoming_sides_new_lines_come_first():
    assert merge_decisions.merge(BASE, BASE + "ours1\nours2\n", BASE + "theirs1\n") == "a\nb\ntheirs1\nours1\nours2\n"


def test_one_side_unchanged_gives_the_other_side():
    assert merge_decisions.merge(BASE, BASE, BASE + "t\n") == BASE + "t\n"
    assert merge_decisions.merge(BASE, BASE + "o\n", BASE) == BASE + "o\n"


def test_a_line_added_on_both_sides_is_kept_once():
    assert merge_decisions.merge(BASE, BASE + "same\no\n", BASE + "same\n") == BASE + "same\no\n"


def test_a_changed_or_removed_earlier_line_is_left_to_a_person():
    assert merge_decisions.merge(BASE, "a\nB\no\n", BASE + "t\n") is None   # ours edited line 2
    assert merge_decisions.merge(BASE, BASE + "o\n", "a\n") is None          # theirs removed line 2


def test_the_driver_writes_the_result_or_leaves_ours_alone(tmp_path):
    base, ours, theirs = tmp_path / "O", tmp_path / "A", tmp_path / "B"
    base.write_text(BASE), ours.write_text(BASE + "o\n"), theirs.write_text(BASE + "t\n")
    assert merge_decisions.main([str(base), str(ours), str(theirs)]) == 0
    assert ours.read_text() == BASE + "t\no\n"
    ours.write_text("changed\n")
    assert merge_decisions.main([str(base), str(ours), str(theirs)]) == 1
    assert ours.read_text() == "changed\n"


def _git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def _merge_main_into_branch(tmp_path, driver: str | None) -> str:
    repo = tmp_path / "repo"
    (repo / "data").mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "t@example.org")
    _git(repo, "config", "user.name", "t")
    _git(repo, "config", "commit.gpgsign", "false")
    log = repo / "data" / "decisions.jsonl"
    (repo / ".gitattributes").write_text(f"data/decisions.jsonl merge={'decisions' if driver else 'union'}\n")
    if driver:
        _git(repo, "config", "merge.decisions.driver", driver)
    log.write_text(BASE)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    _git(repo, "switch", "-q", "-c", "pr")
    log.write_text(BASE + "pr\n")
    _git(repo, "commit", "-q", "-am", "pr decision")
    _git(repo, "switch", "-q", "main")
    log.write_text(BASE + "main\n")
    _git(repo, "commit", "-q", "-am", "main decision")
    _git(repo, "switch", "-q", "pr")
    _git(repo, "merge", "-q", "--no-edit", "main")
    return log.read_text()


def test_merging_main_into_a_branch_keeps_mains_log_as_the_start(tmp_path):
    # What went wrong on PR #39: union put the branch's line before main's.
    assert _merge_main_into_branch(tmp_path / "union", None) == BASE + "pr\nmain\n"
    driver = f'"{sys.executable}" -m cap_tracking.merge_decisions %O %A %B'
    assert _merge_main_into_branch(tmp_path / "driver", driver) == BASE + "main\npr\n"


def test_gitattributes_and_install_hooks_name_the_same_driver():
    assert "data/decisions.jsonl merge=decisions" in (REPO / ".gitattributes").read_text()
    justfile = (REPO / "justfile").read_text()
    assert 'git config merge.decisions.driver ".githooks/py -m cap_tracking.merge_decisions %O %A %B"' in justfile
