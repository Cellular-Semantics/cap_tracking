"""Git merge driver for data/decisions.jsonl: both sides' new lines, the
incoming side's first.

Both branches only ever append to the log, so a merge has two sets of new
lines after the shared history. Git's built-in `union` merge kept both but
put the current branch's lines first. Merging main into a PR branch then
put the PR's decisions before main's, and CI, which checks that main's log
is an untouched start of the PR's log, failed (PR #39, 2026-12-09).

This writes the shared history, then the incoming side's new lines, then
the current branch's. Merging main into a branch therefore keeps main's log
as the start. If either side changed or removed a line of the shared
history, it writes nothing and exits 1, so git shows a normal conflict.

Registered by `just install-hooks` (see .gitattributes):

    git config merge.decisions.name "decisions.jsonl: incoming side's lines first"
    git config merge.decisions.driver ".githooks/py -m cap_tracking.merge_decisions %O %A %B"

Git calls it with the common ancestor (%O), the current branch's version
(%A, where the result goes) and the incoming version (%B).
"""

from __future__ import annotations

import sys
from pathlib import Path


def merge(base: str, ours: str, theirs: str) -> str | None:
    """The merged log, or None if either side is not `base` plus new lines."""
    base_lines, ours_lines, theirs_lines = base.splitlines(), ours.splitlines(), theirs.splitlines()
    n = len(base_lines)
    if ours_lines[:n] != base_lines or theirs_lines[:n] != base_lines:
        return None
    theirs_new = theirs_lines[n:]
    seen = set(theirs_new)
    ours_new = [line for line in ours_lines[n:] if line not in seen]  # the same line on both sides: once
    lines = base_lines + theirs_new + ours_new
    return "\n".join(lines) + "\n" if lines else ""


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: python -m cap_tracking.merge_decisions BASE OURS THEIRS", file=sys.stderr)
        return 2
    base, ours, theirs = (Path(p) for p in argv)
    merged = merge(base.read_text(), ours.read_text(), theirs.read_text())
    if merged is None:
        print("decisions.jsonl: a side changed or removed an earlier decision; resolve by hand "
              "(the log is append-only)", file=sys.stderr)
        return 1
    ours.write_text(merged)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
