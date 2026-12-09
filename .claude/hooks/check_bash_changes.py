"""Pre/PostToolUse hook on Bash: check tracker files a shell command changed.

check_written_file.py only sees Edit and Write. Records also change through
Bash -- the `just` CLI, sed, heredocs, scripts -- and those went unchecked
until commit. This runs the same checks (cap_tracking.checks) on them:

- PreToolUse: note every uncommitted tracker file (git status) and a hash of
  its content, plus decisions.jsonl's text if it is uncommitted, in
  .cache/bash_hook/{tool_use_id}.json. Notes over a day old (from a command
  that was interrupted or refused, so never reached PostToolUse) go.
- PostToolUse: a tracker file that is new or different since then was
  changed by the command; check it. For decisions.jsonl, the log must only
  have grown since before the command, and only new lines are checked.

Problems exit 2 with the list on stderr, so Claude sees and fixes them.
Warnings are shown without blocking, and so is a change under data/ by a
command that didn't go through the CLI (`just` or `cap_tracking`), since
records should change only that way. Files the command deleted are left to
pre-commit and CI.
"""

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

from cap_tracking import checks

CLI_WORDS = ("just ", "cap_tracking")


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True).stdout


def dirty_tracker_files(root: Path) -> dict[str, str]:
    """Uncommitted (changed or untracked) tracker files that exist -> content hash."""
    out = {}
    for entry in git(root, "status", "--porcelain", "-z", "-uall", "--no-renames").split("\0"):
        rel = entry[3:]
        if rel and checks.kind(Path(rel)) is not None and (root / rel).is_file():
            out[rel] = hashlib.sha256((root / rel).read_bytes()).hexdigest()
    return out


def snapshot_path(root: Path, hook: dict) -> Path:
    key = hook.get("tool_use_id") or hook.get("session_id") or "last"
    return root / ".cache" / "bash_hook" / f"{key}.json"


def before(root: Path, hook: dict) -> None:
    dirty = dirty_tracker_files(root)
    decisions = checks.DECISIONS.as_posix()
    snap = {"files": dirty, "decisions": (root / decisions).read_text() if decisions in dirty else None}
    path = snapshot_path(root, hook)
    path.parent.mkdir(parents=True, exist_ok=True)
    for old in path.parent.glob("*.json"):
        if time.time() - old.stat().st_mtime > 86400:
            old.unlink(missing_ok=True)
    path.write_text(json.dumps(snap))


def after(root: Path, hook: dict) -> int:
    path = snapshot_path(root, hook)
    if not path.exists():
        return 0  # no PreToolUse note (e.g. the hook was added mid-session): nothing to compare with
    snap = json.loads(path.read_text())
    path.unlink()
    changed = sorted(rel for rel, h in dirty_tracker_files(root).items() if snap["files"].get(rel) != h)
    if not changed:
        return 0

    report = checks.Report()
    for rel in changed:
        full = root / rel
        decisions_from = None
        if Path(rel) == checks.DECISIONS:
            old = snap["decisions"]
            if old is None:
                old = git(root, "show", f"HEAD:{rel}") or None
            if checks.merging():
                # Mid-merge (e.g. `just update-branch` stopped before committing):
                # both sides' lines must be kept in order; they may interleave.
                res, decisions_from = checks.check_merge_append_only(new_text=full.read_text())
            else:
                res, decisions_from = checks.append_only(old, full.read_text(), Path(rel))
            report.add(rel, res)
        report.add(rel, checks.check_file(full, decisions_from=decisions_from))

    command = hook.get("tool_input", {}).get("command", "")
    by_hand = [rel for rel in changed if rel.startswith("data/")]
    if by_hand and not any(w in command for w in CLI_WORDS):
        report.add(by_hand[0], checks.verify.Result(warnings=[
            f"{', '.join(by_hand)} changed by a command that didn't use the CLI (`just ...`). "
            "Records change only through the CLI: undo this and use the right `just` command."]))

    if report.problems:
        print("That command changed tracker files, and they have problems:", file=sys.stderr)
        print("\n".join(m for ms in report.problems.values() for m in ms), file=sys.stderr)
        if report.warnings:
            print("\nAlso (not blocking):\n" + "\n".join(m for ms in report.warnings.values() for m in ms),
                  file=sys.stderr)
        return 2
    if report.warnings:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": f"Checked {', '.join(changed)}, not blocking:\n"
                                 + "\n".join(m for ms in report.warnings.values() for m in ms),
        }}))
    return 0


def main() -> int:
    hook = json.load(sys.stdin)
    top = git(Path(hook.get("cwd") or "."), "rev-parse", "--show-toplevel").strip()
    if not top:
        return 0
    root = Path(top)
    if hook.get("hook_event_name") == "PreToolUse":
        before(root, hook)
        return 0
    return after(root, hook)


if __name__ == "__main__":
    sys.exit(main())
