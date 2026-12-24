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
import re
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

SCHEMA = Path(__file__).parent / "schemas" / "decision.yaml"


@cache
def requires() -> dict[tuple[str, str], tuple[str, ...]]:
    """Which slots a value requires, read from the rules on Decision in
    decision.yaml, keyed by (slot, value): ("action", "set_route") needs
    route, ("route", "awaiting_release") needs waiting_for. The validator
    already enforces them; this is only so the error can say which value
    made the slot required."""
    from linkml_runtime.utils.schemaview import SchemaView

    out: dict[tuple[str, str], tuple[str, ...]] = {}
    for rule in SchemaView(str(SCHEMA)).get_class("Decision").rules:
        (slot, cond), = rule.preconditions.slot_conditions.items()
        needed = tuple(n for n, c in rule.postconditions.slot_conditions.items() if c.required)
        key = (slot, cond.equals_string)
        out[key] = out.get(key, ()) + needed
    return out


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
    """Every schema problem with this decision.

    A slot required by one of the schema's rules gets a message naming the
    value that requires it (an action, or a route), in place of the
    validator's bare "is a required property"; an empty value counts as
    missing.
    """
    needed = [(slot, on, fields.get(on)) for (on, value), slots in requires().items()
              if fields.get(on) == value for slot in slots]
    generic = {f"{slot!r} is a required property in /" for slot, _, _ in needed}
    problems = [r.message for r in _validator().validate(fields, "Decision").results if r.message not in generic]
    for slot, on, value in needed:
        if not fields.get(slot):
            problems.append(f"{slot!r} is required when {on} is {value!r}")
    problems += number_range_problems(fields)
    return problems


def number_range_problems(fields: dict) -> list[str]:
    """A work item accepted with a number from FIRST_RANGED_NUMBER up must
    come from its accepter's own range (TeamMember id_numbers), so numbers
    given out on two copies of the repo can never clash."""
    from cap_tracking.generated import vocab

    m = re.match(r"(\d{3})_", fields.get("row_id") or "")
    if fields.get("action") != "accept_candidate" or not m or int(m[1]) < vocab.FIRST_RANGED_NUMBER:
        return []
    number, who = int(m[1]), fields.get("who", "")
    lo, hi = vocab.ID_NUMBER_RANGES.get(who, (None, None))
    if lo is None:
        return [f"work item number {number} was accepted by {who!r}, who has no range of work-item numbers "
                f"({', '.join(f'{k} {a}-{b}' for k, (a, b) in vocab.ID_NUMBER_RANGES.items())})"]
    if not lo <= number <= hi:
        return [f"work item number {number} is outside {who}'s range {lo}-{hi}; accept numbers it from there"]
    return []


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
