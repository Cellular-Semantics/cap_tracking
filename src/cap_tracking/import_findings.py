"""Migrate data/findings_tracker.xlsx into data/findings/*.yaml and
data/decisions.jsonl. Reads the xlsx with xlsx_store, unchanged; never
writes it, and never deletes or modifies anything that already exists.

Each row becomes one Finding (findings.write() -- never overwrites), plus
backfill Decision lines recording today's action_route, proposed mapping,
filed GitHub issue and CAP-done status as if they'd been decided properly,
all attributed to "migration" so that's visible later.

CAP identity (project_id/dataset_id/label_id) is only ever recorded when
the row's own joined fields (cap_url, labelset_name, label) agree on how
many distinct CAP labels there are and line up unambiguously. Anything
that doesn't line up is left blank rather than guessed, and reported.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from cap_tracking import decisions, findings, xlsx_store

_URL_RE = re.compile(r"project/(?P<project>\d+)/dataset/(?P<dataset>\d+)/label/(?P<label>\d+)")
_PER_LABEL_FIELDS = ("markers", "canonical_markers", "rationale", "synonyms", "ontology_assessment")

REASON = "backfilled from findings_tracker.xlsx on import"


def _split(value: str, sep: str) -> list[str]:
    return [v.strip() for v in value.split(sep) if v.strip()] if value else []


def _per_label_fields(row: dict, label_names: list[str]) -> list[dict]:
    """Split markers/canonical_markers/rationale/synonyms/ontology_assessment
    on '|' where that matches the label count; share a single value across
    every label where there's only one; leave blank (not guessed) otherwise."""
    per_label: list[dict] = [dict() for _ in label_names]
    for key in _PER_LABEL_FIELDS:
        raw = row.get(key, "")
        if not raw:
            continue
        parts = [p.strip() for p in raw.split("|")]
        if len(parts) == len(label_names):
            for i, part in enumerate(parts):
                name, sep, value = part.partition(": ")
                per_label[i][key] = value if sep else part
        elif len(parts) == 1:
            for i in range(len(label_names)):
                per_label[i][key] = parts[0]
        # else: ambiguous -- left blank for every label on purpose
    return per_label


def _split_n_cells(row: dict, n_links: int) -> list[str]:
    """n_cells varies per CAP link (per dataset occurrence), not per label.
    Splits on ';' when every part is a plain integer and the count matches
    the link count; a single plain integer is shared across all links;
    anything else (a hyphenated range, e.g. "202-5342") is left blank
    everywhere -- there's no safe way to assign it."""
    raw = row.get("n_cells", "")
    if not raw:
        return [""] * n_links
    parts = [p.strip() for p in raw.split(";")]
    if not all(p.isdigit() for p in parts):
        return [""] * n_links
    if len(parts) == n_links:
        return parts
    if len(parts) == 1:
        return [parts[0]] * n_links
    return [""] * n_links


def _resolve_labelsets(row: dict, label_names: list[str]) -> tuple[list[str], list[str]]:
    """One labelset_name per label name, only when it's unambiguous.

    Shared when there's only one value; matched 1:1 when the count equals
    the label count (the kidney row: 2 labels, 2 labelsets); left blank
    for every label otherwise, with a note (057_kidney_pod-ecmmodulating:
    1 label, 2 labelsets -- no way to say which dataset belongs to which)."""
    labelsets = _split(row.get("labelset_name", ""), ",")
    if not labelsets:
        return [""] * len(label_names), []
    if len(labelsets) == 1:
        return labelsets * len(label_names), []
    if len(labelsets) == len(label_names):
        return labelsets, []
    return [""] * len(label_names), [
        f"{len(labelsets)} labelset_name values don't line up with {len(label_names)} label name(s); "
        "labelset_name left blank -- needs a human to confirm which dataset each belongs to"
    ]


def _chunked_identity(urls: list[str], n_labels: int) -> list[list[str]] | None:
    """If urls splits into n_labels equal chunks with the same dataset order
    repeated in each chunk, return the chunks. None if that can't be confirmed."""
    k = len(urls)
    if n_labels <= 1 or k % n_labels != 0:
        return None
    d = k // n_labels
    chunks = [urls[i * d:(i + 1) * d] for i in range(n_labels)]
    first = [_URL_RE.search(u)["dataset"] for u in chunks[0]]
    for chunk in chunks[1:]:
        if [_URL_RE.search(u)["dataset"] for u in chunk] != first:
            return None
    return chunks


def build_cap_links(row: dict) -> tuple[list[dict], list[str]]:
    """Returns (cap_links, notes); notes record anything left unresolved."""
    notes: list[str] = []
    # The real multi-label separator is " / " with spaces -- a bare "/" is
    # part of a single name (e.g. "Limbus/Sclera Fibroblasts C1/C2").
    label_names = _split(row.get("label", ""), " / ") or [row.get("label", "")]
    per_label = _per_label_fields(row, label_names)
    labelsets, labelset_notes = _resolve_labelsets(row, label_names)
    notes += labelset_notes
    urls = _split(row.get("cap_url", ""), ";")
    project_id = row.get("project_id", "")

    def with_labelset(fields: dict, labelset: str) -> dict:
        return {**fields, "labelset_name": labelset} if labelset else fields

    if not urls:
        notes.append("no cap_url; recording label name(s) only, pending a CAP lookup")
        return [
            {"label_name": name, **({"project_id": project_id} if project_id else {}), **with_labelset(fields, ls)}
            for name, fields, ls in zip(label_names, per_label, labelsets)
        ], notes

    if len(urls) == len(label_names):
        n_cells = _split_n_cells(row, len(urls))
        links = []
        for url, name, fields, ls, nc in zip(urls, label_names, per_label, labelsets, n_cells):
            m = _URL_RE.search(url)
            link = {"label_name": name, "project_id": m["project"], "dataset_id": m["dataset"],
                    "label_id": m["label"], **with_labelset(fields, ls)}
            if nc:
                link["n_cells"] = int(nc)
            links.append(link)
        return links, notes

    if len(label_names) == 1:
        # Same single label across several dataset versions -- safe to repeat.
        n_cells = _split_n_cells(row, len(urls))
        links = []
        for url, nc in zip(urls, n_cells):
            m = _URL_RE.search(url)
            link = {"label_name": label_names[0], "project_id": m["project"], "dataset_id": m["dataset"],
                    "label_id": m["label"], **with_labelset(per_label[0], labelsets[0])}
            if nc:
                link["n_cells"] = int(nc)
            links.append(link)
        return links, notes

    chunks = _chunked_identity(urls, len(label_names))
    if chunks:
        links = []
        for name, fields, ls, chunk in zip(label_names, per_label, labelsets, chunks):
            for url in chunk:
                m = _URL_RE.search(url)
                links.append({"label_name": name, "project_id": m["project"], "dataset_id": m["dataset"],
                              "label_id": m["label"], **with_labelset(fields, ls)})
        return links, notes

    notes.append(f"{len(urls)} cap_url entries don't split cleanly across {len(label_names)} label name(s); "
                 "recording label name(s) and markers only, no CAP ids -- needs a human to confirm the grouping")
    return [
        {"label_name": name, **({"project_id": project_id} if project_id else {}), **with_labelset(fields, ls)}
        for name, fields, ls in zip(label_names, per_label, labelsets)
    ], notes


@dataclass
class ImportResult:
    row_id: str
    status: str  # "written" | "exists" | "invalid"
    cap_links_resolved: int
    cap_links_total: int
    notes: list[str] = field(default_factory=list)


def _build_finding(row: dict, cap_links: list[dict], today: date) -> dict:
    finding: dict = {"row_id": row["row_id"], "atlas": row["atlas"], "cap_links": cap_links, "created": today.isoformat()}
    for key in ("current_cl_id", "current_cl_term", "dataset_name", "project_name", "project_version",
                "evidence", "feedback_filed", "feedback_scope", "github_issue_state", "closing_pr"):
        value = row.get(key, "")
        if value:
            finding[key] = value
    if row.get("publication_date"):
        finding["publication_date"] = row["publication_date"][:10]
    if row.get("class"):
        finding["class"] = _split(row["class"], ";")
    if row.get("source_tags"):
        finding["source_tags"] = _split(row["source_tags"], ";")
    return finding


def _backfill_decisions(row: dict, today: date, decisions_path: Path) -> None:
    row_id, when = row["row_id"], today.isoformat()
    if row.get("action_route"):
        decisions.append({"row_id": row_id, "date": when, "who": "migration", "action": "set_route",
                           "route": row["action_route"], "reason": REASON}, decisions_path)
    if row.get("proposed_cl_id"):
        decisions.append({"row_id": row_id, "date": when, "who": "migration", "action": "accept_proposal",
                           "proposed_cl_id": row["proposed_cl_id"], "proposed_cl_term": row.get("proposed_cl_term", ""),
                           "reason": REASON}, decisions_path)
    if row.get("github_ticket"):
        decisions.append({"row_id": row_id, "date": when, "who": "migration", "action": "file_ntr",
                           "issue_url": row["github_ticket"], "reason": REASON}, decisions_path)
    if row.get("comment_status") == "done":
        decisions.append({"row_id": row_id, "date": when, "who": "migration", "action": "mark_cap_done",
                           "reason": REASON}, decisions_path)


def import_row(row: dict, findings_dir: Path, decisions_path: Path, today: date) -> ImportResult:
    cap_links, notes = build_cap_links(row)
    resolved = sum(1 for link in cap_links if link.get("dataset_id"))
    finding = _build_finding(row, cap_links, today)

    problems = findings.validate(finding)
    if problems:
        return ImportResult(row["row_id"], "invalid", resolved, len(cap_links), notes + problems)

    path, created = findings.write(finding, findings_dir)
    if not created:
        return ImportResult(row["row_id"], "exists", resolved, len(cap_links), notes)

    _backfill_decisions(row, today, decisions_path)
    return ImportResult(row["row_id"], "written", resolved, len(cap_links), notes)


def import_all(xlsx_path: Path = Path("data/findings_tracker.xlsx"),
               findings_dir: Path = Path("data/findings"),
               decisions_path: Path = Path("data/decisions.jsonl"),
               today: date | None = None) -> list[ImportResult]:
    today = today or date.today()
    rows = xlsx_store.load_rows(xlsx_path)
    return [import_row(row, findings_dir, decisions_path, today) for row in rows]


def render_report(results: list[ImportResult], today: date | None = None) -> str:
    today = today or date.today()
    written = [r for r in results if r.status == "written"]
    exists = [r for r in results if r.status == "exists"]
    invalid = [r for r in results if r.status == "invalid"]
    fully = [r for r in written if r.cap_links_total and r.cap_links_resolved == r.cap_links_total]
    partly = [r for r in written if 0 < r.cap_links_resolved < r.cap_links_total]
    unresolved = [r for r in written if r.cap_links_resolved == 0]

    lines = [
        f"# Import from findings_tracker.xlsx, {today.isoformat()}",
        "",
        f"- {len(results)} rows read",
        f"- {len(written)} findings written",
        f"- {len(exists)} already existed, left untouched",
        f"- {len(invalid)} failed validation, not written",
        f"- of the written findings: {len(fully)} fully resolved against CAP, "
        f"{len(partly)} partly resolved, {len(unresolved)} label name(s) only (pending CAP sync)",
        "",
    ]
    if invalid:
        lines += ["## Rejected"] + [f"- `{r.row_id}`: " + "; ".join(r.notes) for r in invalid] + [""]
    if exists:
        lines += ["## Already existed (left untouched)"] + [f"- `{r.row_id}`" for r in exists] + [""]
    flagged = [r for r in written if r.notes]
    if flagged:
        lines += ["## Written, but flagged for follow-up"] + [f"- `{r.row_id}`: " + "; ".join(r.notes) for r in flagged] + [""]
    return "\n".join(lines)
