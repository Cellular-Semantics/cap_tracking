"""Bring the latest base branch (e.g. origin/main) into the current branch.

What a curator runs when GitHub says a pull request has conflicts. Two
people adding decisions at once both append to the end of
data/decisions.jsonl, which GitHub reports as a conflict even though
nothing clashes. This merges the base in, keeps every decision from both
sides with the base's first and the branch's after (the order CI checks
for, and the order they reached the shared log), commits the merge, and runs
the same checks CI runs. Any other conflicting file is left to a person: the
merge is undone and the files named.

It never pushes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from cap_tracking import checks

DECISIONS = checks.DECISIONS


def base_first(base: str | None, theirs: str | None, ours: str | None) -> str | None:
    """decisions.jsonl after a merge: the base's lines, then the lines the
    incoming side added, then the lines this branch added (each once).
    None if either side changed or removed a line of the base: that is not
    an append-only log, and a person must look."""
    b = (base or "").splitlines()
    t, o = (theirs or "").splitlines(), (ours or "").splitlines()
    if t[:len(b)] != b or o[:len(b)] != b:
        return None
    added_t = t[len(b):]
    seen = set(added_t)
    added_o = [line for line in o[len(b):] if line not in seen]
    lines = b + added_t + added_o
    return "\n".join(lines) + "\n" if lines else ""


def _git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=check)


def _show(repo: Path, ref: str) -> str | None:
    r = _git(repo, "show", f"{ref}:{DECISIONS.as_posix()}", check=False)
    return r.stdout if r.returncode == 0 else None


def merge(base: str, repo: Path) -> tuple[int, str]:
    """Merge `base` into the current branch and commit. Returns an exit code
    and a message for the curator."""
    if _git(repo, "rev-parse", "-q", "--verify", "MERGE_HEAD", check=False).returncode == 0:
        return 1, "A merge is already in progress. Finish it, or undo it with `git merge --abort`, then run this again."
    if _git(repo, "merge-base", "--is-ancestor", base, "HEAD", check=False).returncode == 0:
        return 0, f"Already up to date with {base}."

    r = _git(repo, "merge", "--no-commit", "--no-ff", base, check=False)
    if _git(repo, "rev-parse", "-q", "--verify", "MERGE_HEAD", check=False).returncode != 0:
        # git refused before starting, e.g. local edits to a file the merge changes.
        return 1, f"git could not start the merge:\n{(r.stderr or r.stdout).strip()}"

    conflicted = _git(repo, "diff", "--name-only", "--diff-filter=U").stdout.split()
    others = [f for f in conflicted if f != DECISIONS.as_posix()]
    if others:
        _git(repo, "merge", "--abort")
        return 1, ("These files conflict and need a person; nothing was changed:\n"
                   + "\n".join(f"  {f}" for f in others))

    fork = _git(repo, "merge-base", "HEAD", "MERGE_HEAD").stdout.strip()
    ours = _show(repo, "HEAD")
    if ours is not None or _show(repo, "MERGE_HEAD") is not None:
        text = base_first(_show(repo, fork), _show(repo, "MERGE_HEAD"), ours)
        if text is None:
            _git(repo, "merge", "--abort")
            return 1, (f"{DECISIONS}: a line from before the branch split off was changed or removed on one "
                       "side, so this is not a plain append. Nothing was changed; ask for help.")
        (repo / DECISIONS).write_text(text)
        _git(repo, "add", DECISIONS.as_posix())

    c = _git(repo, "commit", "--no-edit", check=False)
    if c.returncode != 0:
        return 1, ("The merge is ready but the commit was stopped:\n" + (c.stderr or c.stdout).strip()
                   + "\nFix what it says and commit, or undo it with `git merge --abort`.")
    return 0, f"Merged {base} into this branch."


def run(base: str = "origin/main", fetch: bool = True, repo: Path | None = None) -> int:
    repo = repo or checks.REPO
    if fetch and "/" in base:
        remote, branch = base.split("/", 1)
        f = _git(repo, "fetch", remote, branch, check=False)
        if f.returncode != 0:
            print(f"Could not fetch {base}:\n{f.stderr.strip()}", file=sys.stderr)
            return 1
    code, message = merge(base, repo)
    print(message)
    if code:
        return code
    if repo != checks.REPO:
        return 0
    # The same checks CI runs on a pull request.
    since = checks.merge_base(base)
    report = checks.run_checks(checks.changed_files(since), since=since, interleave=True)
    print(report.text())
    if report.problems:
        print("Fix those before pushing.")
        return 1
    print("Safe to push: `git push` (nothing was pushed).")
    return 0
