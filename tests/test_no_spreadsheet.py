"""Guard: the old spreadsheet tracker is retired (2026-12-03). Nothing that
runs -- code, hooks, CI, the justfile, skills -- may read or mention it, so
it can't quietly become a source of truth again."""

from pathlib import Path

REPO = Path(__file__).parents[1]
RETIRED = ("findings_tracker.xlsx", "xlsx_store", "data/findings/")
# Where something that runs could pick it up again.
WATCHED = ["src/**/*.py", "dashboard/**/*.py", ".claude/hooks/*.py", ".claude/skills/**/*.md",
           ".githooks/*", ".github/workflows/*.yml", "justfile", "pyproject.toml", "CLAUDE.md"]
# Allowed: CLAUDE.md saying the archived copy is retired.
ALLOWED = {("CLAUDE.md", "data/archive/findings_tracker.xlsx")}


def test_nothing_that_runs_uses_the_old_spreadsheet_or_findings():
    hits = []
    for pattern in WATCHED:
        for path in REPO.glob(pattern):
            if not path.is_file() or "generated" in path.parts:
                continue
            rel = str(path.relative_to(REPO))
            for n, line in enumerate(path.read_text().splitlines(), 1):
                for word in RETIRED:
                    if word in line and not any(rel == f and a in line for f, a in ALLOWED):
                        hits.append(f"{rel}:{n}: {line.strip()}")
    assert hits == [], "the retired spreadsheet tracker is mentioned:\n" + "\n".join(hits)
