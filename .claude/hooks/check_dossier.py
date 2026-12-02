"""PostToolUse hook: check a tracker file after Claude edits it.

Reads the hook's JSON from stdin. Runs two kinds of check on the edited
file, and exits 2 with the problems on stderr so Claude sees and fixes
them. Any other file is left alone.

Format -- is the file well formed?
- An evidence dossier (reports/*/evidence/*.md) -- same check as
  `just evidence --check` (docs/evidence_dossiers.md).
- A finding (data/findings/*.yaml) -- same check as `findings.check_file`
  (docs/findings_and_decisions.md).
- The decisions log (data/decisions.jsonl) -- checks only the last line.
  The file is append-only, so an earlier line can't have just changed,
  and re-validating the whole log on every edit would only get slower as
  it grows. `just decisions --check` (once that exists) checks the lot.
- A LinkML schema, a generated file, or a Markdown file with a generated
  block -- same check as `just generate-check`: is everything derived from
  the schemas still current?

Facts -- is what it says real? (cap_tracking.verify; anti-hallucination)
- Dossiers, new-term drafts (reports/*/cl_term_requests/), CAP edit notes
  (reports/*/cap_edit_notes/), and tracker data under data/ (YAML, and the
  last line of decisions.jsonl): every CL term id is checked in OLS4 --
  it must exist; a term we propose must not be obsolete and must carry
  its current name. A dossier verdict's `data:` path must exist.
  Warnings (e.g. OLS4 unreachable, a CAP-copied term now obsolete) are
  shown to Claude without blocking.
"""

import json
import sys
from pathlib import Path

path = Path(json.load(sys.stdin).get("tool_input", {}).get("file_path", ""))
if not path.exists():
    sys.exit(0)

FACT_DIRS = {"evidence", "cl_term_requests", "cap_edit_notes"}
problems: list[str] = []
label = ""

# ---- format ----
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
elif (
    (path.suffix == ".yaml" and path.parent.name == "schemas" and "cap_tracking" in path.parts)
    or "generated" in path.parts
    or (path.suffix == ".md" and "<!-- BEGIN GENERATED" in path.read_text())
):
    from cap_tracking import generate  # noqa: E402
    try:
        problems = [f"out of date: {p.relative_to(generate.REPO)}" for p in generate.stale(generate.expected())]
    except generate.SchemaError as e:
        problems = [str(e)]
    if problems:
        problems.append(
            "Run `just generate`. Never edit generated files or GENERATED blocks by hand; change the schema."
        )
    label = "schema-derived files (see src/cap_tracking/generate.py)"

# ---- facts ----
warnings: list[str] = []
checks_facts = (
    (path.suffix == ".md" and "reports" in path.parts and path.parent.name in FACT_DIRS)
    or ("data" in path.parts and path.suffix in (".yaml", ".yml", ".jsonl"))
)
if checks_facts:
    from cap_tracking import verify  # noqa: E402
    result = verify.check_file(path.resolve())
    if result.problems:
        problems += result.problems
        label = label or "file"
    warnings = result.warnings

if problems:
    print(f"The {label} has problems:", file=sys.stderr)
    print("\n".join(problems), file=sys.stderr)
    if warnings:
        print("\nAlso (not blocking):\n" + "\n".join(warnings), file=sys.stderr)
    sys.exit(2)
if warnings:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "Checked, not blocking:\n" + "\n".join(warnings),
    }}))
sys.exit(0)
