"""The shared decisions log: data/decisions.jsonl.

One JSON object per line, oldest first, appended but never edited once
written. Each line is a dated, attributed record of a choice someone (or an
agent, accepted by someone) made about one finding. See
docs/findings_and_decisions.md.

This module only validates and appends lines; it does not check a decision's
row_id against the findings that actually exist — there's no cross-file
reference in a closed single-document schema, so that check belongs to
findings_store, which can see both.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

SCHEMA = Path(__file__).parent / "schemas" / "decision.yaml"

# Which slot each action requires beyond the schema's own required list.
# Checked here, not in the schema: LinkML's conditional-required slots are
# awkward, and this mirrors how evidence.py hand-checks `date` beyond its regex.
REQUIRES = {
    "set_route": ("route",),
    "accept_proposal": ("proposed_cl_id",),
    "override": ("proposed_cl_id",),
    "set_priority": ("priority",),
    "file_ntr": ("issue_url",),
}


@dataclass
class Decision:
    fields: dict
    line: int  # 1-based line number in decisions.jsonl
    problems: list[str] = field(default_factory=list)

    def get(self, key: str, default: str = "") -> str:
        value = self.fields.get(key, default)
        return value if isinstance(value, str) else value

    @property
    def row_id(self) -> str:
        return self.get("row_id")

    @property
    def action(self) -> str:
        return self.get("action")


@cache
def _validator():
    from linkml.validator import Validator
    from linkml.validator.plugins import JsonschemaValidationPlugin

    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


def validate(fields: dict) -> list[str]:
    """Every schema problem with this decision, plus the per-action slot it needs that the schema can't enforce."""
    problems = [r.message for r in _validator().validate(fields, "Decision").results]
    for slot in REQUIRES.get(fields.get("action", ""), ()):
        if not fields.get(slot):
            problems.append(f"{slot!r} is required when action is {fields.get('action')!r}")
    return problems


def parse_line(text: str, line: int) -> Decision:
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        return Decision({}, line, [f"not valid JSON: {e}"])
    if not isinstance(data, dict):
        return Decision({}, line, ["should be a JSON object"])
    return Decision(data, line, validate(data))


def read_all(path: Path = Path("data/decisions.jsonl")) -> list[Decision]:
    """Every decision in file order (the last for a given row_id is the latest)."""
    if not path.exists():
        return []
    return [parse_line(text, n) for n, text in enumerate(path.read_text().splitlines(), 1) if text.strip()]


def for_row(row_id: str, path: Path = Path("data/decisions.jsonl")) -> list[Decision]:
    return [d for d in read_all(path) if d.row_id == row_id]


def check_file(path: Path = Path("data/decisions.jsonl")) -> list[str]:
    """Every problem anywhere in the decisions log, each prefixed with the path and line."""
    return [f"{path}:{d.line}: {p}" for d in read_all(path) for p in d.problems]


def check_last_line(path: Path = Path("data/decisions.jsonl")) -> list[str]:
    """Problems in the last line only — cheap enough to run on every edit, unlike check_file."""
    if not path.exists():
        return []
    lines = [t for t in path.read_text().splitlines() if t.strip()]
    if not lines:
        return []
    d = parse_line(lines[-1], len(lines))
    return [f"{path}:{d.line}: {p}" for p in d.problems]


def append(fields: dict, path: Path = Path("data/decisions.jsonl")) -> list[str]:
    """Validate and append one decision. Returns problems; appends nothing if there are any."""
    problems = validate(fields)
    if problems:
        return problems
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(fields, sort_keys=False) + "\n")
    return []
