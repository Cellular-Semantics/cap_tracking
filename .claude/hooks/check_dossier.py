"""PostToolUse hook: check an evidence dossier after Claude edits it.

Reads the hook's JSON from stdin. If the edited file is a dossier
(reports/*/evidence/*.md), runs the same check as `just evidence --check`
on it and exits 2 with the problems on stderr, so Claude sees and fixes them.
Any other file is left alone.
"""

import json
import sys
from pathlib import Path

path = Path(json.load(sys.stdin).get("tool_input", {}).get("file_path", ""))
if path.suffix != ".md" or path.parent.name != "evidence" or "reports" not in path.parts or not path.exists():
    sys.exit(0)

from cap_tracking import evidence  # noqa: E402  (only paid for when a dossier was edited)

problems = evidence.check_file(path)
if problems:
    print("The evidence dossier has format problems (see docs/evidence_dossiers.md):", file=sys.stderr)
    print("\n".join(problems), file=sys.stderr)
    sys.exit(2)
