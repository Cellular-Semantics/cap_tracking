"""Read adapter: data/findings/*.yaml + data/decisions.jsonl, combined into
the same row-dict shape xlsx_store.load_rows() returns, keyed by exactly
schema.FIELDNAMES.

This is what lets cap_note.py, ntr_render.py, ntr_preview.py and status.py
keep working unmodified against the new store. Nothing here changes those
modules, and nothing here writes the xlsx.

Writing works only two ways: append_decision() for anything someone decided,
and refresh_finding() for cached facts a sync pulls from CAP or GitHub.
There is no general update_row() -- that's deliberate, not an oversight: it
is what actually enforces "record decisions, with a reason" in code.
"""

from __future__ import annotations

from pathlib import Path

from cap_tracking import cap_note, decisions, findings, ntr_render, schema
from cap_tracking.slugify import slug

# Decisions whose latest one (by date) sets the finding's current mapping.
# reject_proposal clears it rather than leaving an earlier accepted one showing.
_MAPPING_ACTIONS = ("accept_proposal", "override", "reject_proposal")


def _latest(decs: list[decisions.Decision], action: str, key: str) -> str:
    for d in reversed(decs):
        if d.action == action:
            return d.get(key)
    return ""


def _current_mapping(decs: list[decisions.Decision]) -> tuple[str, str]:
    for d in reversed(decs):
        if d.action in _MAPPING_ACTIONS:
            if d.action == "reject_proposal":
                return "", ""
            return d.get("proposed_cl_id"), d.get("proposed_cl_term")
    return "", ""


def _rejoin_cap_links(cap_links: list[dict]) -> dict[str, str]:
    """The legacy joined-string shape these fields had in the xlsx, rebuilt
    from the structured list. The inverse of what import_findings splits apart."""
    dataset_ids = ",".join(dict.fromkeys(l["dataset_id"] for l in cap_links if l.get("dataset_id")))
    urls = [
        f"https://celltype.info/project/{l['project_id']}/dataset/{l['dataset_id']}/label/{l['label_id']}"
        for l in cap_links
        if l.get("project_id") and l.get("dataset_id") and l.get("label_id")
    ]
    labelset_name = ", ".join(dict.fromkeys(l["labelset_name"] for l in cap_links if l.get("labelset_name")))
    # Identical label_names collapse to one -- two links are often the same
    # named population in two datasets (e.g. scRNA + snRNA), not two
    # different labels, and shouldn't read as "BeamA / BeamA".
    label = " / ".join(dict.fromkeys(l.get("label_name", "") for l in cap_links))

    def per_label(key: str) -> str:
        multi = len(cap_links) > 1
        parts = [f"{l.get('label_name', '')}: {l[key]}" if multi else l[key] for l in cap_links if l.get(key)]
        return " | ".join(parts)

    # n_cells varies per CAP link (per dataset occurrence), not per label --
    # the kidney-style grouping doesn't apply, so it's joined with ";", matching
    # how the xlsx already wrote it when one label spans several datasets.
    # Identical values collapse to one (two links sharing the same migrated
    # count shouldn't read as "184;184" when the xlsx only ever had "184").
    n_cells_vals = [str(l["n_cells"]) for l in cap_links if l.get("n_cells") not in (None, "")]
    distinct = list(dict.fromkeys(n_cells_vals))
    n_cells = (distinct[0] if distinct else "") if len(distinct) <= 1 else ";".join(n_cells_vals)

    return {
        "dataset_ids": dataset_ids,
        "cap_url": "; ".join(urls),
        "labelset_name": labelset_name,
        "label": label,
        "markers": per_label("markers"),
        "canonical_markers": per_label("canonical_markers"),
        "rationale": per_label("rationale"),
        "synonyms": per_label("synonyms"),
        "ontology_assessment": per_label("ontology_assessment"),
        "n_cells": n_cells,
    }


def _computed_github_issue_status(row_id: str, atlas: str, decs: list[decisions.Decision],
                                   github_ticket: str, github_issue_state: str, reports_dir: Path) -> str:
    if not github_ticket:
        drafted = ntr_render.ntr_output_path({"row_id": row_id, "atlas": atlas}, reports_dir).exists()
        return "drafted" if drafted else "not_started"
    return "done" if github_issue_state == "closed" else "filed"


def _computed_comment_status(row_id: str, atlas: str, decs: list[decisions.Decision], reports_dir: Path) -> str:
    if any(d.action == "mark_cap_done" for d in decs):
        return "done"
    drafted = cap_note.cap_note_output_path({"row_id": row_id, "atlas": atlas}, reports_dir).exists()
    return "drafted" if drafted else "not_started"


def get_row(row_id: str, findings_dir: Path = Path("data/findings"),
            decisions_path: Path = Path("data/decisions.jsonl"),
            reports_dir: Path = Path("reports")) -> dict:
    """The row for one finding, keyed by exactly schema.FIELDNAMES."""
    path = findings.finding_path(row_id, findings_dir)
    f = findings.parse(path.read_text())
    if f.problems:
        raise ValueError(f"{path}: " + "; ".join(f.problems))
    fi = f.fields
    cap_links = fi.get("cap_links", [])
    atlas = fi.get("atlas", "")

    decs = decisions.for_row(row_id, decisions_path)
    route = _latest(decs, "set_route", "route")
    proposed_cl_id, proposed_cl_term = _current_mapping(decs)
    github_ticket = _latest(decs, "file_ntr", "issue_url")
    github_issue_state = fi.get("github_issue_state", "")

    rejoined = _rejoin_cap_links(cap_links)
    project_id = next((l.get("project_id", "") for l in cap_links if l.get("project_id")), "")

    row = {name: "" for name in schema.FIELDNAMES}
    row.update(rejoined)
    row.update({
        "row_id": row_id,
        "atlas": atlas,
        "project_id": project_id,
        "current_cl_id": fi.get("current_cl_id", ""),
        "current_cl_term": fi.get("current_cl_term", ""),
        "proposed_cl_id": proposed_cl_id,
        "proposed_cl_term": proposed_cl_term,
        "class": "; ".join(fi.get("class", [])),
        "action_route": route,
        "github_issue_status": _computed_github_issue_status(row_id, atlas, decs, github_ticket, github_issue_state, reports_dir),
        "comment_status": _computed_comment_status(row_id, atlas, decs, reports_dir),
        "evidence": fi.get("evidence", ""),
        "dataset_name": fi.get("dataset_name", ""),
        "project_name": fi.get("project_name", ""),
        "project_version": fi.get("project_version", ""),
        "publication_date": fi.get("publication_date", ""),
        "source_tags": "; ".join(fi.get("source_tags", [])),
        "feedback_filed": fi.get("feedback_filed", ""),
        "feedback_scope": fi.get("feedback_scope", ""),
        "notes": "",  # now the reason on each decision, not one current value
        "github_ticket": github_ticket,
        "github_issue_state": github_issue_state,
        "closing_pr": fi.get("closing_pr", ""),
        "last_synced": fi.get("last_synced", ""),
    })
    return row


def all_rows(findings_dir: Path = Path("data/findings"), decisions_path: Path = Path("data/decisions.jsonl"),
             reports_dir: Path = Path("reports")) -> list[dict]:
    return [get_row(row_id, findings_dir, decisions_path, reports_dir)
            for row_id in sorted(findings.find_findings(findings_dir))]


def append_decision(fields: dict, findings_dir: Path = Path("data/findings"),
                     decisions_path: Path = Path("data/decisions.jsonl")) -> list[str]:
    """Validate and append a decision, checking row_id against a real finding first.

    This is the one check decisions.py itself can't do (no cross-file
    reference in a closed single-document schema) -- it needs to see both.
    """
    row_id = fields.get("row_id", "")
    if row_id not in findings.find_findings(findings_dir):
        return [f"{row_id!r} is not a known finding"]
    return decisions.append(fields, decisions_path)


def refresh_finding(row_id: str, findings_dir: Path = Path("data/findings"), **cached_fields) -> list[str]:
    """Update a finding's cached facts in place (what a CAP/GitHub sync writes).

    Only fields finding.yaml actually defines may be refreshed this way --
    never action_route, proposed_cl_id/term or priority, which are decisions.
    """
    path = findings.finding_path(row_id, findings_dir)
    if not path.exists():
        return [f"{row_id!r} is not a known finding"]
    f = findings.parse(path.read_text())
    updated = {**f.fields, **cached_fields}
    problems = findings.validate(updated)
    if problems:
        return problems
    path.write_text(findings.render(updated))
    return []
