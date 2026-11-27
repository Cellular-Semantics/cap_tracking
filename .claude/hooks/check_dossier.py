"""PostToolUse hook: check a tracker file after Claude edits it.

Reads the hook's JSON from stdin. Checks whichever of these the edited
file is, and exits 2 with the problems on stderr so Claude sees and fixes
them. Any other file is left alone.

- An evidence dossier (reports/*/evidence/*.md) -- same check as
  `just evidence --check` (docs/evidence_dossiers.md).
- A finding (data/findings/*.yaml) -- same check as `findings.check_file`
  (docs/findings_and_decisions.md).
- The decisions log (data/decisions.jsonl) -- checks only the last line.
  The file is append-only, so an earlier line can't have just changed,
  and re-validating the whole log on every edit would only get slower as
  it grows. `just decisions --check` (once that exists) checks the lot.
"""

import json
import sys
from pathlib import Path

path = Path(json.load(sys.stdin).get("tool_input", {}).get("file_path", ""))
if not path.exists():
    sys.exit(0)

if path.suffix == ".md" and path.parent.name == "evidence" and "reports" in path.parts:
    from cap_tracking import evidence  # noqa: E402  (only paid for when this path matches)
    problems = evidence.check_file(path)
    label = "evidence dossier (see docs/evidence_dossiers.md)"
elif path.suffix == ".yaml" and path.parent.name == "findings" and "data" in path.parts:
    from cap_tracking import findings  # noqa: E402
    problems = findings.check_file(path)
    label = "finding (see docs/findings_and_decisions.md)"
elif path.name == "decisions.jsonl" and path.parent.name == "data":
    from cap_tracking import decisions  # noqa: E402
    problems = decisions.check_last_line(path)
    label = "decisions log (see docs/findings_and_decisions.md)"
else:
    sys.exit(0)

if problems:
    print(f"The {label} has format problems:", file=sys.stderr)
    print("\n".join(problems), file=sys.stderr)
    sys.exit(2)
