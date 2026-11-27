"""One CAP label under investigation: data/findings/{row_id}.yaml.

Cached facts about a finding, refreshed in place by sync. What was decided
about it — route, accepted mapping, priority — lives in decisions.jsonl
instead, not here. See docs/findings_and_decisions.md.

This module only reads and writes one finding file at a time, validated
against schemas/finding.yaml. Combining a finding with its decision history
into the row dict the rest of the CLI expects is findings_store's job, not
this module's.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

import yaml

SCHEMA = Path(__file__).parent / "schemas" / "finding.yaml"


@dataclass
class Finding:
    fields: dict
    problems: list[str] = field(default_factory=list)

    def get(self, key: str, default: str = "") -> str:
        value = self.fields.get(key, default)
        return value if isinstance(value, str) else value

    @property
    def row_id(self) -> str:
        return self.get("row_id")


@cache
def _validator():
    # Imported here so that commands which never read a finding don't pay for linkml.
    from linkml.validator import Validator
    from linkml.validator.plugins import JsonschemaValidationPlugin

    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


def validate(fields: dict) -> list[str]:
    """Every schema problem with this finding's fields, as plain messages."""
    return [r.message for r in _validator().validate(fields, "Finding").results]


def parse(text: str) -> Finding:
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        return Finding({}, [f"not valid YAML: {e}"])
    if not isinstance(data, dict):
        return Finding({}, ["should be a YAML mapping of key: value"])
    return Finding(data, validate(data))


def check_file(path: Path) -> list[str]:
    """Every problem in one finding file, each prefixed with the path."""
    return [f"{path}: {p}" for p in parse(path.read_text()).problems]


def finding_path(row_id: str, findings_dir: Path = Path("data/findings")) -> Path:
    return findings_dir / f"{row_id}.yaml"


def find_findings(findings_dir: Path = Path("data/findings")) -> dict[str, Path]:
    """row_id -> finding path, for every finding on disk."""
    return {p.stem: p for p in sorted(findings_dir.glob("*.yaml"))}


def render(fields: dict) -> str:
    """Fields as YAML, in the schema's own slot order where a slot is present."""
    from linkml_runtime.utils.schemaview import SchemaView

    order = SchemaView(str(SCHEMA)).class_slots("Finding")
    ordered = {k: fields[k] for k in order if k in fields}
    ordered.update({k: v for k, v in fields.items() if k not in ordered})
    return yaml.safe_dump(ordered, sort_keys=False, allow_unicode=True)


def write(fields: dict, findings_dir: Path = Path("data/findings")) -> tuple[Path, bool]:
    """Create a new finding file. Never overwrites; returns (path, created)."""
    path = finding_path(fields["row_id"], findings_dir)
    if path.exists():
        return path, False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(fields))
    return path, True
