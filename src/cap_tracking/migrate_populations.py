"""One-time migration: data/findings/*.yaml -> atlases/, populations/, work_items/.

Reads the old finding files and the decisions log; writes the new files
into a folder you name, never into data/. Spec: tests/test_migrate_populations.py.

- Each old finding becomes one Population (pop-{row number}) and one
  WorkItem (the old row_id, since dossiers and drafts are named after it).
- CAP facts go on each PopulationLabel, per label and per dataset.
- Decisions (route, accepted term, done, issue URL) stay in decisions.jsonl.
  They're read here only to pick each work item's kind and to hold back rows.
- Rows that need a person's judgment are held back and reported, not
  guessed: bundles of several labels, a label name that stands for several
  labels, and routes `both` (two work items), `blocked` and `skip`.
- With a CAP reader (cap=), CAP's current facts replace the old copy, and
  every difference is reported. Only datasets cap-current-dataset says are
  current are read; anything else is reported, never switched silently.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from cap_tracking import decisions, findings
from cap_tracking.slugify import slug

# Where every old field goes: "Class.slot" in population.yaml/work_item.yaml,
# a list for more than one place, or None for a field deliberately dropped.
FIELD_MAP: dict[str, str | list[str] | None] = {
    "Finding.row_id": ["WorkItem.work_item_id", "Population.population_id"],
    "Finding.atlas": "Population.atlas_id",
    "Finding.cap_links": "Population.labels",
    "Finding.current_cl_id": "PopulationLabel.current_cl_id",
    "Finding.current_cl_term": "PopulationLabel.current_cl_term",
    "Finding.class": ["WorkItem.problem", "WorkItem.status", "WorkItem.found_by"],
    "Finding.evidence_level": "WorkItem.evidence_level",
    "Finding.dataset_name": None,
    "Finding.project_name": "Atlas.atlas_name",
    "Finding.project_version": "CapVersion.project_version",
    "Finding.publication_date": "CapVersion.publication_date",
    "Finding.source_tags": ["WorkItem.source_tags", "WorkItem.found_by"],
    "Finding.evidence": "WorkItem.evidence",
    "Finding.feedback_filed": None,
    "Finding.feedback_scope": None,
    "Finding.github_issue_state": "NewTermRequestOutput.github_issue_state",
    "Finding.closing_pr": "NewTermRequestOutput.closing_pr",
    "Finding.created": "WorkItem.created",
    "Finding.last_synced": ["Population.last_synced", "WorkItem.last_synced"],
    "CapLink.project_id": ["PopulationLabel.project_id", "CapVersion.project_id"],
    "CapLink.dataset_id": ["PopulationLabel.dataset_id", "CapVersion.dataset_ids"],
    "CapLink.labelset_name": "PopulationLabel.labelset_name",
    "CapLink.label_id": "PopulationLabel.label_id",
    "CapLink.label_name": "PopulationLabel.label_name",
    "CapLink.markers": "PopulationLabel.evidence_markers",
    "CapLink.canonical_markers": "PopulationLabel.canonical_markers",
    "CapLink.rationale": "PopulationLabel.author_rationale",
    "CapLink.synonyms": "PopulationLabel.author_synonyms",
    "CapLink.ontology_assessment": "PopulationLabel.ontology_assessment",
    "CapLink.n_cells": "PopulationLabel.cells",
    "CapLink.feedback": "PopulationLabel.feedback",
    "Feedback.fb_type": "Feedback.fb_type",
    "Feedback.fb_date": "Feedback.fb_date",
    "Feedback.fb_author": "Feedback.fb_author",
    "Feedback.fb_to_term_ids": "Feedback.fb_to_term_ids",
    "Feedback.fb_comment": "Feedback.fb_comment",
}

# Old FindingClass value -> (WorkItem slot, value) pairs. The Q11 full split
# (docs/population_schema_open_questions.md): origins go to found_by,
# problems to problem, states of the work to status.
CLASS_MAP: dict[str, list[tuple[str, str]]] = {
    "new-term-requested-by-curators": [("found_by", "curators_term_list"), ("problem", "new-term-needed")],
    "new-term-found-here": [("problem", "new-term-needed")],
    "under-specific": [("problem", "under-specific")],
    "mis-mapping": [("problem", "mis-mapping")],
    "annotation-defect": [("problem", "annotation-defect")],
    "needs-disambiguation": [("problem", "needs-disambiguation")],
    "new-term-needed": [("problem", "new-term-needed")],
    "internal-inconsistency": [("problem", "internal-inconsistency")],
    "correct-mapping-but-annotation-defect": [("problem", "correct-mapping-but-annotation-defect")],
    "needs-resolution-before-mapping": [("status", "needs-resolution-before-mapping")],
    "unresolved": [("status", "unresolved")],
    "interim-mapping-available": [("status", "interim-mapping-available")],
    "new-term-proposal-needs-work": [("status", "new-term-proposal-needs-work")],
    "new-term-rejected": [("status", "new-term-rejected")],
}

# When the class doesn't say where a finding came from, its source tags do:
# the curators' new-term list, or the cheap signals triage uses.
SOURCE_FOUND_BY = {"cl_new_term_candidates.tsv": "curators_term_list",
                   "CAS": "triage", "OLS": "triage", "CL": "triage", "OBS": "triage"}

# Old atlas display name -> atlas_id (short, never changes).
ATLAS_IDS = {
    "Retina": "retina",
    "Optic nerve": "optic-nerve",
    "Ocular surface": "ocular-surface",
    "Trabecular meshwork": "trabecular-meshwork",
    "RPE & choroid": "rpe-choroid",
    "Gut": "gut",
    "Kidney": "kidney",
    "Human liver cell atlas": "liver",
    "HEOCA lung organoid": "heoca-lung-organoid",
    "HLCA core": "hlca-core",
    "Human Reproductive System Cell Atlas": "reproductive-system",
}

# Route -> the kind(s) of work item. Decided 2026-12-02: `both` becomes two
# work items on the same population (the mapping fix keeps the old id, the
# new term gets "-new-term"); `blocked` is a mapping fix whose status says
# what it waits on; `skip` is kept as a record, its status saying why.
ROUTES = {"cap_comment", "github_issue", "both", "blocked", "skip"}

# Labels whose id is right but whose name the spreadsheet changed, confirmed
# by a person to be CAP's label: (dataset_id, label_id) -> CAP's name.
CONFIRMED_CAP_NAMES = {
    ("1375", "297793"): "club cells",  # spreadsheet added "(level_1)"; confirmed 2026-12-02
}
# Rows whose "label" stood for a group of CAP labels, replaced by the real
# labels, looked up on CAP and confirmed by a person on 2026-12-02. Labels
# that already have their own row (HAC72 is 048, Fibroblasts IL6+ is 030) are
# left out. `route` overrides the row's own route; `no_work_item` labels get
# a population but no work item.
EXPANSIONS = {
    # Ten HAC* labels share one ontologyAssessment proposing "GABAergic
    # Glycinergic amacrine cell"; retina dataset 1155 (current, v4.0).
    "049_retina_hac-10-labels-gabaergic-glycinergic-amac": {
        "route": "github_issue",
        "no_work_item": set(),
        "links": [
            {"label_name": "HAC2", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212722"},
            {"label_name": "HAC17", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212733"},
            {"label_name": "HAC50", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212771"},
            {"label_name": "HAC65", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212795"},
            {"label_name": "HAC74", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212779"},
            {"label_name": "HAC80", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212800"},
            {"label_name": "HAC90", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212808"},
            {"label_name": "HAC91", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212802"},
            {"label_name": "HAC95", "project_id": "544", "dataset_id": "1155", "labelset_name": "author_cell_type", "label_id": "212805"},
        ],
    },
    # Eleven fibroblast labels share the rationale "This Fibroblasts PI16+
    # sub-class is annotated by markers PDGFRA, X". Project 1058 was
    # superseded; these are its current copy, project 1091 dataset 3632. Only
    # PI16+'s rationale is right, so it has nothing to fix.
    "031_rpe-choroid_11-fibroblast-labels-pi16-rationale-temp": {
        "route": None,
        "no_work_item": {"Fibroblasts PI16+"},
        "links": [
            {"label_name": "Fibroblasts PI16+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993678"},
            {"label_name": "Fibroblasts APOD+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993681"},
            {"label_name": "Fibroblasts C3+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993691"},
            {"label_name": "Fibroblasts FGF7+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993677"},
            {"label_name": "Fibroblasts LPL+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993682"},
            {"label_name": "Fibroblasts MEDAG+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993679"},
            {"label_name": "Fibroblasts SOX6+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993687"},
            {"label_name": "Fibroblasts TRDN+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993683"},
            {"label_name": "Fibroblasts WDR45B+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993685"},
            {"label_name": "Fibroblasts ZMAT4+", "project_id": "1091", "dataset_id": "3632", "labelset_name": "author_cell_type", "label_id": "993684"},
        ],
    },
}

PLACEHOLDER = "unknown"
SEVERAL_LABELS = re.compile(r"\b\d+\b[^)]*\blabels\b", re.IGNORECASE)

# CAP's own label field -> PopulationLabel slot, for the live comparison.
CAP_FIELDS = {
    "ontology_term_id": "current_cl_id",
    "ontology_term": "current_cl_term",
    "marker_genes": "evidence_markers",
    "canonical_marker_genes": "canonical_markers",
    "count": "cells",
    "rationale": "author_rationale",
    "synonyms": "author_synonyms",
    "ontology_assessment": "ontology_assessment",
}


@dataclass
class Report:
    held_back: dict[str, list[str]] = field(default_factory=dict)
    orphan_decisions: list[str] = field(default_factory=list)
    # (population_id, slot, old value, CAP's value, dataset_id, label_id)
    mismatches: list[tuple] = field(default_factory=list)
    # (population_id, dataset_id, label_id, why CAP wasn't read)
    not_read: list[tuple] = field(default_factory=list)
    # (population_id, dataset_id, label_id, what we call it, what CAP calls it)
    name_mismatches: list[tuple] = field(default_factory=list)
    # (population_id, label_name): no CAP ids, so nothing could be read
    not_looked_up: list[tuple] = field(default_factory=list)
    written: dict[str, int] = field(default_factory=dict)
    found_by_from_tags: list[str] = field(default_factory=list)
    # old row_id -> the work item ids made from it
    items_from: dict[str, list[str]] = field(default_factory=dict)
    # (population_id, dataset_id, label_id, why): an old version dropped because the current one is there
    dropped_old: list[tuple] = field(default_factory=list)
    # (population_id, dataset_id, label_id, old name, CAP's name): confirmed renames
    renamed: list[tuple] = field(default_factory=list)

    def render(self) -> str:
        out = ["# Population migration report", ""]
        out.append("Written: " + ", ".join(f"{n} {k}" for k, n in self.written.items()))
        out += ["", f"## Held back for a person ({len(self.held_back)})", ""]
        out += [f"- `{rid}`: " + "; ".join(why) for rid, why in sorted(self.held_back.items())]
        split = {rid: ids for rid, ids in self.items_from.items() if len(ids) > 1}
        out += ["", f"## Rows that became more than one work item ({len(split)})", "",
                "A bundle gives one population per CAP label; route `both` gives a mapping fix and a new term.",
                "The old row's decisions apply to each.", ""]
        out += [f"- `{rid}` -> " + ", ".join(f"`{i}`" for i in ids) for rid, ids in sorted(split.items())]
        out += ["", f"## Old dataset versions dropped ({len(self.dropped_old)})", "",
                "The same label is on the current version, so the old link was removed.", ""]
        out += [f"- `{p}` dataset {d}, label {lab}: {why}" for p, d, lab, why in self.dropped_old]
        out += ["", f"## Label names taken from CAP ({len(self.renamed)})", ""]
        out += [f"- `{p}` dataset {d}, label {lab}: {old!r} -> {new!r}" for p, d, lab, old, new in self.renamed]
        out += ["", f"## Decisions whose finding no longer exists ({len(self.orphan_decisions)})", ""]
        out += [f"- `{rid}`" for rid in self.orphan_decisions]
        out += ["", f"## Label id points at a different label on CAP ({len(self.name_mismatches)})", "",
                "The old file's label id and label name disagree with CAP. CAP's facts were NOT applied to these;",
                "a person checks which label the row really means.", ""]
        out += [f"- `{p}` dataset {d}, label {lab}: we call it {ours!r}, CAP calls it {theirs!r}"
                for p, d, lab, ours, theirs in self.name_mismatches]
        out += ["", f"## Not yet looked up on CAP ({len(self.not_looked_up)})", "",
                "Known by name only, so every fact on these still comes from the old spreadsheet.",
                "Looking them up is the accept step's job.", ""]
        out += [f"- `{p}` {name!r}" for p, name in self.not_looked_up]
        out += ["", f"## CAP differs from the old copy ({len(self.mismatches)})", "",
                "CAP's value was written. Check any that look wrong.", ""]
        out += [f"- `{p}` {slot} (dataset {d}, label {lab}): {old!r} -> {new!r}"
                for p, slot, old, new, d, lab in self.mismatches]
        out += ["", f"## CAP not read ({len(self.not_read)})", "",
                "The old copy was kept. A superseded or unclear dataset needs a person to choose the version.", ""]
        out += [f"- `{p}` dataset {d}, label {lab}: {why}" for p, d, lab, why in self.not_read]
        out += ["", f"## found_by worked out from source tags ({len(self.found_by_from_tags)})", ""]
        out += [f"- `{rid}`" for rid in self.found_by_from_tags]
        return "\n".join(out) + "\n"


def _genes(text) -> list[str]:
    return [g.strip() for g in str(text or "").split(",") if g.strip()]


def _dedupe(values):
    return list(dict.fromkeys(values))


def latest_routes(decisions_path: Path) -> dict[str, str]:
    route = {}
    for d in decisions.read_all(decisions_path):
        if d.action == "set_route":
            route[d.row_id] = d.get("route")
    return route


def hold_reasons(f: dict, route: str) -> list[str]:
    names = _dedupe(link["label_name"] for link in f["cap_links"])
    why = []
    if any(SEVERAL_LABELS.search(n) for n in names):
        why.append("several labels in one name: needs splitting into real CAP labels first")
    if route not in ROUTES:
        why.append(f"no usable route ({route!r}) to say what kind of work this is")
    return why


def to_label(f: dict, link: dict) -> dict:
    label = {k: link[k] for k in ("project_id", "dataset_id", "labelset_name", "label_id", "label_name") if link.get(k)}
    for old, new in (("current_cl_id", "current_cl_id"), ("current_cl_term", "current_cl_term")):
        if f.get(old):
            label[new] = f[old]
    if link.get("n_cells") is not None:
        label["cells"] = link["n_cells"]
    for old, new in (("markers", "evidence_markers"), ("canonical_markers", "canonical_markers")):
        if _genes(link.get(old)):
            label[new] = _genes(link[old])
    for old, new in (("rationale", "author_rationale"), ("synonyms", "author_synonyms"),
                     ("ontology_assessment", "ontology_assessment")):
        if link.get(old):
            label[new] = link[old]
    if link.get("feedback"):
        label["feedback"] = [dict(fb) for fb in link["feedback"]]
    return label


def apply_cap(pop_id: str, label: dict, cap, report: Report) -> str:
    """Replace the old copy with CAP's facts for this label, noting every change.

    Returns "read", "no_ids", "not_current" (the dataset is an old or unclear
    version) or "not_read" (anything else).
    """
    if not (label.get("dataset_id") and label.get("label_id")):
        report.not_looked_up.append((pop_id, label["label_name"]))
        return "no_ids"
    key = (label["dataset_id"], label["label_id"])
    facts = cap.label(*key)
    if facts is None:
        why = getattr(cap, "why_not", lambda d, lab: "CAP had nothing for this label")(*key)
        current = getattr(cap, "is_current", lambda d: True)(label["dataset_id"])
        return ("not_current", why) if not current else (report.not_read.append((pop_id, *key, why)) or "not_read")
    # The id must still mean the label we think it does, or CAP's facts are about something else.
    ours = (label.get("labelset_name"), label["label_name"])
    theirs = (facts.get("labelset_name"), facts.get("name"))
    if (theirs[1] and theirs[1] != ours[1]) or (theirs[0] and ours[0] and theirs[0] != ours[0]):
        if theirs[1] and CONFIRMED_CAP_NAMES.get(key) == theirs[1] and not (theirs[0] and ours[0] and theirs[0] != ours[0]):
            report.renamed.append((pop_id, *key, ours[1], theirs[1]))
            label["label_name"] = theirs[1]
        else:
            fmt = lambda ls, nm: f"{ls}/{nm}" if ls else nm
            report.name_mismatches.append((pop_id, *key, fmt(*ours), fmt(*theirs)))
            return "not_read"
    for cap_key, slot in CAP_FIELDS.items():
        new = facts.get(cap_key)
        # CAP writes the literal "unknown" where an author left a field blank;
        # that is no value, so store nothing (decided 2026-12-02).
        if isinstance(new, list):
            new = [v for v in new if str(v).strip().lower() != PLACEHOLDER]
        elif isinstance(new, str) and new.strip().lower() == PLACEHOLDER:
            new = None
        if new in (None, "", []):
            continue
        if slot == "author_synonyms" and isinstance(new, list):
            new = ", ".join(new)
        if slot in ("evidence_markers", "canonical_markers"):
            new = list(new)
        if label.get(slot) != new:
            report.mismatches.append((pop_id, slot, label.get(slot), new, label["dataset_id"], label["label_id"]))
            label[slot] = new
    return "read"


def drop_old_versions(pop_id: str, labels: list[dict], status: list, report: Report) -> list[dict]:
    """Drop a label on an old dataset version when the same label (labelset and
    name) was read from a current one; otherwise keep it and report it unread."""
    current = {(lb.get("labelset_name"), lb["label_name"]) for lb, s in zip(labels, status) if s == "read"}
    kept = []
    for lb, s in zip(labels, status):
        if isinstance(s, tuple):  # ("not_current", why)
            if (lb.get("labelset_name"), lb["label_name"]) in current:
                report.dropped_old.append((pop_id, lb["dataset_id"], lb["label_id"], s[1]))
                continue
            report.not_read.append((pop_id, lb["dataset_id"], lb["label_id"], s[1]))
        kept.append(lb)
    return kept


def _unique_slugs(names: list[str]) -> dict[str, str]:
    """A distinct slug per label name; "+" is spelled out so VSMC_REN and VSMC_REN+ differ."""
    out: dict[str, str] = {}
    for name in names:
        s = base = slug(name.replace("+", " plus"))
        n = 2
        while s in out.values():
            s, n = f"{base}-{n}", n + 1
        out[name] = s
    return out


def _is_new_term(value: str) -> bool:
    return value.startswith("new-term")


def work_items(base_id: str, pop_id: str, f: dict, route: str) -> list[dict]:
    """The work item(s) for one population. Route `both` splits the old row's
    problems and statuses: anything about a new term goes to the new-term item."""
    mapped = [pair for c in f.get("class", []) for pair in CLASS_MAP[c]]
    if route == "both":
        parts = [(base_id, "mapping_fix", lambda v: not _is_new_term(v)),
                 (f"{base_id}-new-term", "new_term", _is_new_term)]
    elif route == "skip":
        kind = "new_term" if any(_is_new_term(v) for s, v in mapped if s == "status") else "mapping_fix"
        parts = [(base_id, kind, lambda v: True)]
    else:
        parts = [(base_id, "new_term" if route == "github_issue" else "mapping_fix", lambda v: True)]

    found_by = _dedupe(v for s, v in mapped if s == "found_by") or \
        _dedupe(SOURCE_FOUND_BY[t] for t in f.get("source_tags", []) if t in SOURCE_FOUND_BY)
    out = []
    for item_id, kind, keep in parts:
        item = {"work_item_id": item_id, "population_id": pop_id, "kind": kind}
        if found_by:
            item["found_by"] = found_by[0]
        if problems := _dedupe(v for s, v in mapped if s == "problem" and keep(v)):
            item["problem"] = problems
        if statuses := _dedupe(v for s, v in mapped if s == "status" and keep(v)):
            item["status"] = statuses[0]
        for key in ("evidence_level", "evidence", "source_tags", "created", "last_synced"):
            if f.get(key):
                item[key] = f[key]
        ntr = {k: f[k] for k in ("github_issue_state", "closing_pr") if f.get(k)}
        if ntr and kind == "new_term":
            item["new_term_request"] = ntr
        out.append(item)
    return out


def merge_atlas(existing: dict, new: dict) -> dict:
    """An atlas already in data/ (e.g. made by `accept`) plus what the
    migration found: its name kept, every project's datasets combined."""
    out = dict(existing)
    versions = {v["project_id"]: dict(v, dataset_ids=list(v.get("dataset_ids", [])))
                for v in existing.get("cap_versions", [])}
    for v in new.get("cap_versions", []):
        cur = versions.setdefault(v["project_id"], {"project_id": v["project_id"], "dataset_ids": []})
        for d in v.get("dataset_ids", []):
            if d not in cur["dataset_ids"]:
                cur["dataset_ids"].append(d)
        for key in ("project_version", "publication_date"):
            if v.get(key):
                cur.setdefault(key, v[key])
    out["cap_versions"] = [dict(v, dataset_ids=sorted(v["dataset_ids"], key=int))
                           for _, v in sorted(versions.items(), key=lambda kv: int(kv[0]))]
    return out


def migrate(findings_dir: Path, decisions_path: Path, out_dir: Path, cap=None, into_data: bool = False) -> Report:
    report = Report()
    routes = latest_routes(decisions_path)
    found = findings.find_findings(findings_dir)
    atlases: dict[str, dict] = {}
    pops: dict[str, dict] = {}
    items: dict[str, dict] = {}

    for rid, path in found.items():
        f = findings.parse(path.read_text()).fields
        route = routes.get(rid, "")
        if rid in EXPANSIONS:
            exp = EXPANSIONS[rid]
            # The old version and date belong to the old project, so they don't carry over.
            f = {k: v for k, v in f.items() if k not in ("project_version", "publication_date")}
            f["cap_links"] = [dict(link) for link in exp["links"]]
            route = exp["route"] or route
        if why := hold_reasons(f, route):
            report.held_back[rid] = why
            continue
        if f["atlas"] not in ATLAS_IDS:
            report.held_back[rid] = [f"atlas {f['atlas']!r} has no atlas_id in ATLAS_IDS"]
            continue
        atlas_id = ATLAS_IDS[f["atlas"]]
        # One population per distinct CAP label (decided 2026-12-02): a row
        # that bundled several is split, each part named after its label.
        groups: dict[str, list[dict]] = {}
        for link in f["cap_links"]:
            groups.setdefault(link["label_name"], []).append(link)
        report.items_from[rid] = []
        if not any(p == "found_by" for c in f.get("class", []) for p, _ in CLASS_MAP[c]) \
                and any(t in SOURCE_FOUND_BY for t in f.get("source_tags", [])):
            report.found_by_from_tags.append(rid)

        slugs = _unique_slugs(list(groups))
        for name, links in groups.items():
            if len(groups) == 1:
                pop_id, base_id = f"pop-{rid[:3]}", rid
            else:
                pop_id = f"pop-{rid[:3]}-{slugs[name]}"
                base_id = f"{rid[:3]}_{rid.split('_')[1]}_{slugs[name]}"
            labels = [to_label(f, link) for link in links]
            if cap is not None:
                status = [apply_cap(pop_id, label, cap, report) for label in labels]
                labels = drop_old_versions(pop_id, labels, status, report)
            pop = {"population_id": pop_id, "atlas_id": atlas_id, "labels": labels}
            if f.get("last_synced"):
                pop["last_synced"] = f["last_synced"]
            pops[pop_id] = pop
            if name in EXPANSIONS.get(rid, {}).get("no_work_item", ()):
                continue
            for item in work_items(base_id, pop_id, f, route):
                if item["work_item_id"] != rid:
                    # A new id carries on the old row: its decisions and dossier apply.
                    item["continues"] = [rid]
                items[item["work_item_id"]] = item
                report.items_from[rid].append(item["work_item_id"])

            atlas = atlases.setdefault(atlas_id, {"atlas_id": atlas_id,
                                                  "atlas_name": f.get("project_name") or f["atlas"], "_versions": {}})
            projects = {link["project_id"] for link in f["cap_links"] if link.get("project_id")}
            for label in labels:
                if label.get("project_id") and label.get("dataset_id"):
                    v = atlas["_versions"].setdefault(label["project_id"],
                                                      {"project_id": label["project_id"], "dataset_ids": []})
                    if label["dataset_id"] not in v["dataset_ids"]:
                        v["dataset_ids"].append(label["dataset_id"])
                    # A finding's version and date are only safe when all its links share one project.
                    if len(projects) == 1:
                        for key in ("project_version", "publication_date"):
                            if f.get(key):
                                v.setdefault(key, f[key])

    for atlas in atlases.values():
        versions = atlas.pop("_versions")
        if versions:
            atlas["cap_versions"] = [{**v, "dataset_ids": sorted(v["dataset_ids"], key=int)}
                                     for _, v in sorted(versions.items(), key=lambda kv: int(kv[0]))]

    # Work items already in data/ (e.g. accepted from triage) aren't orphans.
    accepted = {p.stem for p in (Path(findings_dir).parent / "work_items").glob("*.yaml")}
    report.orphan_decisions = sorted({d.row_id for d in decisions.read_all(decisions_path)} - set(found) - accepted)

    from cap_tracking import records as rec

    if into_data:
        # Check everything before writing anything: no id may already exist
        # (except an atlas, which is merged), and every record must validate.
        clashes = [str(rec.path_for(k, i, out_dir)) for k, group in (("population", pops), ("work_item", items))
                   for i in group if rec.path_for(k, i, out_dir).exists()]
        if clashes:
            raise FileExistsError("would overwrite existing records: " + ", ".join(clashes))
        existing_atlases = rec.load_all("atlas", out_dir)
        atlases = {a: merge_atlas(existing_atlases[a], data) if a in existing_atlases else data
                   for a, data in atlases.items()}
        bad = [f"{k} {i}: {p}" for k, group in (("atlas", atlases), ("population", pops), ("work_item", items))
               for i, data in group.items() for p in rec.validate(k, data)]
        if bad:
            raise ValueError("records would not be valid: " + "; ".join(bad[:10]))

    for kind, folder_kind, group in (("atlases", "atlas", atlases), ("populations", "population", pops),
                                     ("work_items", "work_item", items)):
        folder = out_dir / kind
        folder.mkdir(parents=True, exist_ok=True)
        for name, data in group.items():
            (folder / f"{name}.yaml").write_text(rec.render(folder_kind, data))
        report.written[kind] = len(group)
    return report


class LiveCap:
    """CAP's current facts per label, read only from datasets cap-current-dataset
    says are current. Anything else returns None, with the reason kept for
    the report: the user picks the version, the migration never switches."""

    def __init__(self):
        from cap_tracking import cap_sync

        self._cap = cap_sync.Cap(cap_sync.load_resolver())
        self._why: dict[tuple[str, str], str] = {}

    def label(self, dataset_id: str, label_id: str) -> dict | None:
        r = self._cap.resolve(None, dataset_id)
        if r.get("status") != "current":
            extra = f" (now project {r.get('current_project')}, dataset {r.get('current_dataset')})" \
                if r.get("status") == "superseded" else ""
            self._why[(dataset_id, label_id)] = f"dataset is {r.get('status')}{extra}: {r.get('note', '')}".rstrip(": ")
            return None
        for (labelset, _), lab in self._cap.snapshot(dataset_id)["labels"].items():
            if str(lab.get("id")) == str(label_id):
                return {**lab, "labelset_name": labelset}
        self._why[(dataset_id, label_id)] = "label id not in the current dataset"
        return None

    def is_current(self, dataset_id: str) -> bool:
        return self._cap.resolve(None, dataset_id).get("status") == "current"

    def why_not(self, dataset_id: str, label_id: str) -> str:
        return self._why.get((dataset_id, label_id), "CAP had nothing for this label")


def run(out_dir: Path, live: bool, findings_dir: Path = Path("data/findings"),
        decisions_path: Path = Path("data/decisions.jsonl"), into_data: bool = False) -> int:
    if into_data:
        # The real move (step 8): straight into data/, CAP facts required.
        if not live:
            print("ERROR: --into-data needs --live: the records must carry CAP's own facts.", file=sys.stderr)
            return 1
        out_dir = Path(findings_dir).parent
        report_dir = Path("reports/population_migration")
    else:
        out_dir = out_dir.resolve()
        if Path("data").resolve() in (out_dir, *out_dir.parents):
            print("ERROR: a dry run writes outside data/; use --into-data for the real move.", file=sys.stderr)
            return 1
        report_dir = out_dir
    try:
        report = migrate(findings_dir, decisions_path, out_dir, cap=LiveCap() if live else None, into_data=into_data)
    except (FileExistsError, ValueError) as e:
        print(f"ERROR: nothing written: {e}", file=sys.stderr)
        return 1
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "report.md").write_text(report.render())
    print(report.render())
    print(f"Wrote {out_dir}/ and {report_dir / 'report.md'}")
    return 0
