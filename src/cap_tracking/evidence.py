"""Per-row evidence dossiers: reports/{atlas}/evidence/{row_id}.md.

One section per investigation step (triage, mapping-check, annotation-check,
literature-check). Each section ends with a fenced ```verdict block of
`key: value` lines, which is the only part this module parses — the prose
above it is for people. A value can continue onto following lines indented
by two or more spaces.

Read-only with respect to the tracker: nothing here writes the xlsx.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from cap_tracking.slugify import slug

STEPS = ("triage", "mapping-check", "annotation-check", "literature-check")
REQUIRED_KEYS = ("step", "date", "verdict", "confidence", "assumptions", "next")
CONFIDENCE = {"low", "med", "high"}

_BLOCK_RE = re.compile(r"^```verdict[ \t]*\n(.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL)
_KEY_RE = re.compile(r"^([a-z_]+):[ \t]?(.*)$")
# "stop", or "<step>" optionally followed by a dash and a reason.
_NEXT_RE = re.compile(r"^(stop|[a-z-]+)\s*(?:(?:—|–|-{1,2})\s*(.*))?$", re.DOTALL)


@dataclass
class Verdict:
    fields: dict[str, str]
    problems: list[str] = field(default_factory=list)

    @property
    def step(self) -> str:
        return self.fields.get("step", "")

    @property
    def next_step(self) -> str:
        m = _NEXT_RE.match(self.fields.get("next", ""))
        return m.group(1) if m else ""

    @property
    def next_reason(self) -> str:
        m = _NEXT_RE.match(self.fields.get("next", ""))
        return (m.group(2) or "").strip() if m else ""


def _parse_block(body: str) -> Verdict:
    fields: dict[str, str] = {}
    problems: list[str] = []
    key = None
    for line in body.splitlines():
        if not line.strip():
            continue
        m = _KEY_RE.match(line)
        if m and not line.startswith(" "):
            key = m.group(1)
            if key in fields:
                problems.append(f"duplicate key {key!r}")
            fields[key] = m.group(2).strip()
        elif key and line.startswith("  "):
            fields[key] = f"{fields[key]} {line.strip()}".strip()
        else:
            problems.append(f"unreadable line: {line.strip()!r}")

    verdict = Verdict(fields, problems)
    for k in REQUIRED_KEYS:
        if not fields.get(k):
            problems.append(f"missing {k!r}")
    if verdict.step and verdict.step not in STEPS:
        problems.append(f"unknown step {verdict.step!r}")
    conf = fields.get("confidence", "").split()[0:1]
    if conf and conf[0].rstrip(",;—-") not in CONFIDENCE:
        problems.append(f"confidence must start with one of {sorted(CONFIDENCE)}")
    if fields.get("next"):
        if not verdict.next_step:
            problems.append(f"unreadable next {fields['next']!r}")
        elif verdict.next_step not in ("stop", *STEPS):
            problems.append(f"next must be 'stop' or a step, not {verdict.next_step!r}")
    if fields.get("date"):
        try:
            date.fromisoformat(fields["date"])
        except ValueError:
            problems.append(f"date is not YYYY-MM-DD: {fields['date']!r}")
    return verdict


def parse_dossier(text: str) -> list[Verdict]:
    """Every verdict block in file order; the last one is the latest."""
    return [_parse_block(m.group(1)) for m in _BLOCK_RE.finditer(text)]


def evidence_path(row: dict, reports_dir: Path = Path("reports")) -> Path:
    return reports_dir / slug(row["atlas"]) / "evidence" / f"{row['row_id']}.md"


def find_dossiers(reports_dir: Path = Path("reports")) -> dict[str, Path]:
    """row_id -> dossier path, for every dossier on disk."""
    return {p.stem: p for p in sorted(reports_dir.glob("*/evidence/*.md"))}


def render_header(row: dict, today: date | None = None) -> str:
    today = today or date.today()

    def cl(prefix: str) -> str:
        cid, term = row.get(f"{prefix}_cl_id", ""), row.get(f"{prefix}_cl_term", "")
        if cid and term:
            return f"`{cid}` {term}"
        return f"`{cid}`" if cid else (term or "—")

    facts = [
        ("Atlas", row.get("atlas", "")),
        ("Dataset(s)", row.get("dataset_ids", "")),
        ("CAP link(s)", row.get("cap_url", "")),
        ("Labelset", row.get("labelset_name", "")),
        ("Current CL mapping", cl("current")),
        ("Tracker's proposed mapping", cl("proposed")),
        ("Tracker class", row.get("class", "")),
        ("Action route", row.get("action_route", "")),
        ("Markers", row.get("markers", "")),
        ("Canonical markers", row.get("canonical_markers", "")),
        ("Synonyms", row.get("synonyms", "")),
        ("Rationale", row.get("rationale", "")),
        ("CAP ontologyAssessment", row.get("ontology_assessment", "")),
        ("Tracker evidence", row.get("evidence", "")),
        ("Tracker notes", row.get("notes", "")),
    ]
    lines = [
        f"# {row['row_id']}: {row.get('label', '')}",
        "",
        f"Evidence dossier, started {today.isoformat()} from the tracker row. One",
        "section per investigation step, each ending in a `verdict` block.",
        "",
        "## The row as recorded in the tracker",
        "",
        "| Field | Value |",
        "|---|---|",
    ]
    for name, value in facts:
        if value:
            value = str(value).replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {name} | {value} |")
    lines.append("")
    return "\n".join(lines)


def write_header(row: dict, reports_dir: Path = Path("reports")) -> tuple[Path, bool]:
    """Create the dossier with its header. Never overwrites; returns (path, created)."""
    path = evidence_path(row, reports_dir)
    if path.exists():
        return path, False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_header(row))
    return path, True
