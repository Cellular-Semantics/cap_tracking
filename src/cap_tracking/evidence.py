"""Per-row evidence dossiers: reports/{atlas}/evidence/{row_id}.md.

One section per investigation step (triage, mapping-check, annotation-check,
literature-check), headed `## <step> — <date>`. Each section ends with one
fenced ```verdict block of YAML, checked against the LinkML schema in
schemas/evidence_verdict.yaml. The verdict blocks and the section headings are
the only parts read here; the prose is for people.

Read-only with respect to the tracker: nothing here writes the xlsx.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from functools import cache
from pathlib import Path

import yaml

from cap_tracking.slugify import slug

SCHEMA = Path(__file__).parent / "schemas" / "evidence_verdict.yaml"
STEPS = ("triage", "mapping-check", "annotation-check", "literature-check")

_FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})(.*)$")
_TOP_KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):")


@dataclass
class Verdict:
    fields: dict
    line: int  # line number of the opening fence
    problems: list[str] = field(default_factory=list)

    def get(self, key: str) -> str:
        value = self.fields.get(key, "")
        return value if isinstance(value, str) else str(value)

    @property
    def step(self) -> str:
        return self.get("step")

    @property
    def next_step(self) -> str:
        return self.get("next")

    @property
    def next_reason(self) -> str:
        return self.get("next_reason")


@dataclass
class Dossier:
    verdicts: list[Verdict]
    problems: list[str] = field(default_factory=list)  # about the file, not one verdict

    @property
    def n_problems(self) -> int:
        return len(self.problems) + sum(len(v.problems) for v in self.verdicts)

    def problem_lines(self) -> list[str]:
        out = list(self.problems)
        for v in self.verdicts:
            out += [f"line {v.line}: verdict ({v.step or '?'}): {p}" for p in v.problems]
        return out


@cache
def _validator():
    # Imported here so that commands which never read a dossier don't pay for linkml.
    from linkml.validator import Validator
    from linkml.validator.plugins import JsonschemaValidationPlugin

    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


def _parse_block(body: str, line: int) -> Verdict:
    problems: list[str] = []
    seen: set[str] = set()
    for text in body.splitlines():
        m = _TOP_KEY_RE.match(text)
        if m:
            if m.group(1) in seen:
                problems.append(f"duplicate key {m.group(1)!r}")
            seen.add(m.group(1))
    try:
        # BaseLoader keeps every value a string, so dates stay YYYY-MM-DD text.
        data = yaml.load(body, Loader=yaml.BaseLoader)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        where = f" (line {line + 1 + mark.line})" if mark else ""
        problem = getattr(e, "problem", None) or str(e)
        hint = "; quote the value, or write it as `key: >-` with the text indented below" if "mapping" in problem else ""
        return Verdict({}, line, problems + [f"not valid YAML{where}: {problem}{hint}"])
    if not isinstance(data, dict):
        return Verdict({}, line, problems + ["should be `key: value` lines"])

    fields = {k: v.strip() if isinstance(v, str) else v for k, v in data.items()}
    fields = {k: v for k, v in fields.items() if v != ""}  # an empty value counts as missing
    for result in _validator().validate(fields, "Verdict").results:
        problems.append(result.message)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(fields.get("date", ""))):
        try:
            date.fromisoformat(fields["date"])
        except ValueError:
            problems.append(f"{fields['date']!r} is not a real date")
    return Verdict(fields, line, problems)


def check_file(path: Path) -> list[str]:
    """Every problem in one dossier, each prefixed with the path."""
    return [f"{path}: {p}" for p in parse_dossier(path.read_text()).problem_lines()]


def parse_dossier(text: str) -> Dossier:
    """Every verdict block in file order (the last is the latest), plus layout problems.

    Layout rules: every `## <step> ...` section has exactly one verdict block,
    whose `step` matches the heading; every verdict sits in such a section;
    every code block is closed; verdict fences are written exactly ```verdict.
    """
    verdicts: list[Verdict] = []
    problems: list[str] = []
    sections: list[tuple[str | None, int, list[Verdict]]] = [(None, 0, [])]  # (step, line, verdicts)
    fence: tuple[str, str, int, str] | None = None  # (marker, info, line, opening text)
    body: list[str] = []

    for n, text in enumerate(text.splitlines(), 1):
        if fence is None:
            m = _FENCE_RE.match(text)
            if m:
                fence, body = (m.group(1), m.group(2).strip(), n, text), []
            elif text.startswith("## "):
                words = text[3:].split()
                step = words[0] if words and words[0] in STEPS else None
                sections.append((step, n, []))
            continue
        marker, info, start, opening = fence
        if re.fullmatch(rf"[ \t]*{re.escape(marker[0])}{{{len(marker)},}}[ \t]*", text):
            fence = None
            if "verdict" in info.lower():
                v = _parse_block("\n".join(body), start)
                if opening != "```verdict":
                    v.problems.insert(0, f"write the opening fence as ```verdict, not {opening.strip()!r}")
                verdicts.append(v)
                sections[-1][2].append(v)
        else:
            if "verdict" not in info.lower() and text.lstrip().lower().startswith(("```verdict", "``` verdict")):
                problems.append(f"line {n}: a verdict fence inside the code block opened on line {start}; "
                                "is that block's closing ``` missing?")
            body.append(text)

    if fence is not None:
        problems.append(f"line {fence[2]}: code block {fence[3].strip()!r} is never closed")

    for step, line, in_section in sections:
        if step is None:
            for v in in_section:
                v.problems.append("not under a step section (`## <step> — <date>`)")
            continue
        if not in_section:
            problems.append(f"line {line}: the {step} section has no ```verdict block")
        elif len(in_section) > 1:
            problems.append(f"line {line}: the {step} section has {len(in_section)} verdict blocks; keep one")
        for v in in_section:
            if v.step and v.step != step:
                v.problems.append(f"step is {v.step!r} but the section is {step!r}")

    return Dossier(verdicts, problems)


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
