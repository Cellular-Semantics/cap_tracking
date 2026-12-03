"""PostToolUse hook: check a tracker file after Claude edits it.

Reads the hook's JSON from stdin and runs cap_tracking.checks on the edited
file -- the same checks as `just check`, pre-commit and CI:

- Format: findings, decisions, dossiers and everything generated from the
  schemas must be well formed. For data/decisions.jsonl only the last line
  is checked: the log is append-only, so an earlier line can't have just
  changed, and CI checks the whole file.
- Facts (anti-hallucination, cap_tracking.verify): every CL term id is
  checked in OLS4 -- it must exist; a term we propose must not be obsolete
  and must carry its current name. A dossier verdict's `data:` path must
  exist.

Problems exit 2 with the list on stderr, so Claude sees and fixes them.
Warnings (e.g. OLS4 unreachable, a CAP-copied term renamed in CL) are shown
to Claude without blocking. Any other file is left alone.
"""

import json
import sys
from pathlib import Path

path = Path(json.load(sys.stdin).get("tool_input", {}).get("file_path", ""))
if not path.exists():
    sys.exit(0)

from cap_tracking import checks  # noqa: E402

path = path.resolve()
rel = checks._rel(path)
if checks.kind(rel) is None:
    sys.exit(0)

last_line = None
if rel == checks.DECISIONS:
    last_line = len([ln for ln in path.read_text().splitlines() if ln.strip()])
result = checks.check_file(path, decisions_from=last_line)

if result.problems:
    print(f"{rel} has problems:", file=sys.stderr)
    print("\n".join(result.problems), file=sys.stderr)
    if result.warnings:
        print("\nAlso (not blocking):\n" + "\n".join(result.warnings), file=sys.stderr)
    sys.exit(2)
if result.warnings:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "Checked, not blocking:\n" + "\n".join(result.warnings),
    }}))
sys.exit(0)
