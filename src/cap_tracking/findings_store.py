"""Read adapter: work items, joined with their population, atlas and
decisions, as one flat row per work item.

A row is keyed by exactly schema.FIELDNAMES (plus last_synced), the shape
the dashboard, cap_note.py, ntr_render.py, ntr_preview.py and status.py
read, so none of them needs to know how the records are stored:

    data/work_items/<id>.yaml   what we're doing (kind, problem, proposal, outputs)
    data/populations/<id>.yaml  what CAP says about the cells, per label and dataset
    data/atlases/<id>.yaml      the atlas and its CAP versions
    data/decisions.jsonl        who decided what, when and why

A work item's decisions are its own plus those of the old tracker rows it
`continues` (a row split during the move to this format).

Writing works only two ways: append_decision() for anything someone
decided, and records.update() for cached facts a sync pulls from CAP or
GitHub. There is no general update_row(), deliberately: it is what
enforces "record decisions, with a reason" in code.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from cap_tracking import cap_note, decisions, ntr_render, records, schema

DATA = Path("data")

# Decisions whose latest one sets the current mapping.
# reject_proposal clears it rather than leaving an earlier accepted one showing.
_MAPPING_ACTIONS = ("accept_proposal", "override", "reject_proposal")

# What a work item's kind means for the route column, when no set_route
# decision says otherwise.
KIND_ROUTE = {"mapping_fix": "cap_comment", "new_term": "github_issue", "cl_change": "github_issue"}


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


def assignee(decs: list[decisions.Decision]) -> tuple[str, str]:
    """Who is working on it now, and since when: the latest assign or
    unassign decision ("" if nobody)."""
    for d in reversed(decs):
        if d.action == "assign":
            return d.get("assigned_to"), d.get("date")
        if d.action == "unassign":
            return "", ""
    return "", ""


def _label_as_link(label: dict) -> dict:
    """A PopulationLabel in the flat "cap link" shape rows and the dashboard
    read: joined marker strings, n_cells, rationale, synonyms."""
    link = {k: label[k] for k in ("project_id", "dataset_id", "labelset_name", "label_id", "label_name",
                                   "ontology_assessment", "feedback", "current_cl_id", "current_cl_term")
            if label.get(k)}
    for new, old in (("evidence_markers", "markers"), ("canonical_markers", "canonical_markers")):
        if label.get(new):
            link[old] = ", ".join(label[new])
    for new, old in (("author_rationale", "rationale"), ("author_synonyms", "synonyms"), ("cells", "n_cells")):
        if label.get(new) not in (None, ""):
            link[old] = label[new]
    return link


def _joined(links: list[dict]) -> dict[str, str]:
    """The labels' facts as single strings, for one row."""
    dataset_ids = ",".join(dict.fromkeys(lk["dataset_id"] for lk in links if lk.get("dataset_id")))
    urls = [f"https://celltype.info/project/{lk['project_id']}/dataset/{lk['dataset_id']}/label/{lk['label_id']}"
            for lk in links if lk.get("project_id") and lk.get("dataset_id") and lk.get("label_id")]
    labelset_name = ", ".join(dict.fromkeys(lk["labelset_name"] for lk in links if lk.get("labelset_name")))
    # The same label in several datasets reads once, not "BeamA / BeamA".
    label = " / ".join(dict.fromkeys(lk.get("label_name", "") for lk in links))

    def per_label(key: str) -> str:
        multi = len(links) > 1
        return " | ".join(f"{lk.get('label_name', '')}: {lk[key]}" if multi else lk[key]
                          for lk in links if lk.get(key))

    # Cell counts are per dataset; identical ones read once ("184", not "184;184").
    counts = [str(lk["n_cells"]) for lk in links if lk.get("n_cells") not in (None, "")]
    distinct = list(dict.fromkeys(counts))
    n_cells = (distinct[0] if distinct else "") if len(distinct) <= 1 else ";".join(counts)
    return {"dataset_ids": dataset_ids, "cap_url": "; ".join(urls), "labelset_name": labelset_name,
            "label": label, "markers": per_label("markers"), "canonical_markers": per_label("canonical_markers"),
            "rationale": per_label("rationale"), "synonyms": per_label("synonyms"),
            "ontology_assessment": per_label("ontology_assessment"), "n_cells": n_cells}


def _drafted(path_for, ids: list[str], atlas: str, reports_dir: Path) -> bool:
    """A draft exists under this id or any old id the work item continues."""
    return any(path_for({"row_id": i, "atlas": atlas}, reports_dir).exists() for i in ids)


def _feedback_scope(fb: dict) -> str:
    if not fb:
        return ""
    terms = f" proposing {', '.join(fb['proposed_term_ids'])}" if fb.get("proposed_term_ids") else ""
    return (f"Filed by {fb.get('filed_by', '?')} on {fb.get('feedback_date', '?')}, dataset(s) "
            f"{', '.join(fb.get('datasets', []))}{terms}")


def work_item_ids(data_dir: Path = DATA) -> list[str]:
    return sorted(p.stem for p in records.folder("work_item", data_dir).glob("*.yaml"))


def known_ids(data_dir: Path = DATA) -> list[str]:
    """Every row the tracker has: one per work item."""
    return work_item_ids(data_dir)


def _parts(row_id: str, data_dir: Path) -> tuple[dict, dict, dict]:
    path = records.path_for("work_item", row_id, data_dir)
    problems = records.check_file(path, "work_item")
    if problems:
        raise ValueError(f"{path}: " + "; ".join(problems))
    item = yaml.safe_load(path.read_text())
    pop_path = records.path_for("population", item["population_id"], data_dir)
    pop = yaml.safe_load(pop_path.read_text()) if pop_path.exists() else {"labels": []}
    atlas_path = records.path_for("atlas", pop.get("atlas_id", ""), data_dir)
    atlas = yaml.safe_load(atlas_path.read_text()) if pop.get("atlas_id") and atlas_path.exists() else {}
    return item, pop, atlas


def atlas_name(atlas_id: str, atlas: dict | None = None) -> str:
    """The short atlas name rows group by (and reports/<slug>/ folders use)."""
    return records.ATLAS_SHORT_NAMES.get(atlas_id) or (atlas or {}).get("atlas_name") or atlas_id


def cap_links(row_id: str, data_dir: Path = DATA) -> list[dict]:
    """The work item's CAP labels, in the flat cap-link shape."""
    _, pop, _ = _parts(row_id, data_dir)
    return [_label_as_link(lb) for lb in pop.get("labels", [])]


def continued_ids(row_id: str, data_dir: Path = DATA) -> list[str]:
    """The work item's id, then any old tracker row ids it carries on."""
    item, _, _ = _parts(row_id, data_dir)
    return [row_id, *item.get("continues", [])]


def get_row(row_id: str, data_dir: Path = DATA, decisions_path: Path | None = None,
            reports_dir: Path = Path("reports")) -> dict:
    """The row for one work item, keyed by schema.FIELDNAMES (plus last_synced)."""
    decisions_path = decisions_path or data_dir / "decisions.jsonl"
    item, pop, atlas = _parts(row_id, data_dir)
    links = [_label_as_link(lb) for lb in pop.get("labels", [])]
    name = atlas_name(pop.get("atlas_id", ""), atlas)
    ids = [row_id, *item.get("continues", [])]

    decs = [d for d in decisions.read_all(decisions_path) if d.row_id in ids]
    # An old route of "both" now means two work items; each takes its kind's route.
    route = _latest(decs, "set_route", "route")
    if route in ("", "both"):
        route = KIND_ROUTE.get(item.get("kind", ""), "")
    proposed_cl_id, proposed_cl_term = _current_mapping(decs)
    if not (proposed_cl_id or any(d.action == "reject_proposal" for d in decs)):
        proposed_cl_id, proposed_cl_term = item.get("proposed_cl_id", ""), item.get("proposed_cl_term", "")
    ntr = item.get("new_term_request") or {}
    github_ticket = _latest(decs, "file_ntr", "issue_url") or ntr.get("issue_url", "")
    github_issue_state = ntr.get("github_issue_state", "")
    # Only a closed issue has a reason; one closed before reasons were synced reads as completed.
    close_reason = ntr.get("github_issue_close_reason", "") if github_issue_state == "closed" else ""
    if github_ticket:
        # Closed as not planned or duplicate: CL didn't add the term, so it isn't done; a
        # curator decides what next (ntr_rejected). It stays "filed": our part was done.
        github_issue_status = ("done" if github_issue_state == "closed" and close_reason not in schema.REJECTED_CLOSE_REASONS
                               else "filed")
    else:
        github_issue_status = "drafted" if _drafted(ntr_render.ntr_output_path, ids, name, reports_dir) else "not_started"
    if any(d.action == "mark_cap_done" for d in decs):
        comment_status = "done"
    else:
        comment_status = "drafted" if _drafted(cap_note.cap_note_output_path, ids, name, reports_dir) else "not_started"

    project_id = next((lk.get("project_id", "") for lk in links if lk.get("project_id")), "")
    version = next((v for v in atlas.get("cap_versions", []) if v.get("project_id") == project_id), {})
    current = next((lk for lk in links if lk.get("current_cl_id")), {})
    classes = list(item.get("problem", [])) + ([item["status"]] if item.get("status") else [])

    row = {field: "" for field in schema.FIELDNAMES}
    row.update(_joined(links))
    row.update({
        "row_id": row_id,
        "atlas": name,
        "project_id": project_id,
        "current_cl_id": current.get("current_cl_id", ""),
        "current_cl_term": current.get("current_cl_term", ""),
        "proposed_cl_id": proposed_cl_id,
        "proposed_cl_term": proposed_cl_term,
        "class": "; ".join(classes),
        "action_route": route,
        "github_issue_status": github_issue_status,
        "comment_status": comment_status,
        "evidence": item.get("evidence", ""),
        "project_name": atlas.get("atlas_name", ""),
        "project_version": version.get("project_version", ""),
        "publication_date": version.get("publication_date", ""),
        "source_tags": "; ".join(item.get("source_tags", [])),
        "notes": item.get("found_note", ""),
        # Our team's own CAP feedback for this work item (cap_feedback), so it
        # isn't shown as unreviewed outside feedback.
        "feedback_filed": "yes" if item.get("cap_feedback") else "",
        "feedback_scope": _feedback_scope(item.get("cap_feedback") or {}),
        "github_ticket": github_ticket,
        "github_issue_state": github_issue_state,
        "github_issue_close_reason": close_reason,
        "closing_pr": ntr.get("closing_pr", ""),
        "atlas_id": pop.get("atlas_id", ""),
        "kind": item.get("kind", ""),
        "created": item.get("created", ""),
        "n_labels": str(len(links)),
        "priority": _latest(decs, "set_priority", "priority"),
        # What an awaiting_release work item waits for: a CL id or a CL issue/PR URL.
        "waiting_for": _latest(decs, "set_route", "waiting_for") if route == "awaiting_release" else "",
        "assigned_to": assignee(decs)[0],
        "assigned_since": assignee(decs)[1],
        "last_synced": item.get("last_synced", "") or pop.get("last_synced", ""),
    })
    return row


def all_rows(data_dir: Path = DATA, decisions_path: Path | None = None,
             reports_dir: Path = Path("reports")) -> list[dict]:
    return [get_row(row_id, data_dir, decisions_path, reports_dir) for row_id in known_ids(data_dir)]


def record_assignment(row_id: str, who: str, to: str | None = None, reason: str = "",
                      data_dir: Path = DATA, today: str | None = None) -> list[str]:
    """Record who is working on a work item (`to`), or that nobody is
    (`to` None). Used by `just assign` and the dashboard, so both record it
    the same way and through the same checks."""
    from datetime import date

    from cap_tracking.generated import vocab

    if to and to not in vocab.ASSIGNABLE:
        return [f"{to!r} can't be assigned work items (assignable: {', '.join(vocab.ASSIGNABLE)})"]
    if to:
        fields = {"action": "assign", "assigned_to": to}
        default = "Taking this on." if who == to else f"Handed to {to}."
    else:
        fields = {"action": "unassign"}
        default = "No longer working on it."
    return append_decision({"row_id": row_id, "date": today or date.today().isoformat(), "who": who,
                            "reason": reason.strip() or default, **fields}, data_dir)


def append_decision(fields: dict, data_dir: Path = DATA, decisions_path: Path | None = None) -> list[str]:
    """Validate and append a decision, checking row_id against a real work item first.

    This is the one check decisions.py itself can't do (no cross-file
    reference in a closed single-document schema) -- it needs to see both.
    """
    row_id = fields.get("row_id", "")
    if row_id not in known_ids(data_dir):
        return [f"{row_id!r} is not a known work item"]
    return decisions.append(fields, decisions_path or data_dir / "decisions.jsonl")
