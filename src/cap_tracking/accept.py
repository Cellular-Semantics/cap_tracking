"""Accept triage candidates: each becomes a population and a work item.

Triage (step 1) writes reports/triage/<date>_<atlas>.candidates.tsv and
never touches the tracker. A curator reads it and accepts the candidates
worth working on:

    just accept reports/triage/2026-11-18_hgca.candidates.tsv T009 T011 --who Courtney --reason "..."

For each candidate this:
1. Refuses anything already tracked (triage's `tracked` / `tracked-needs-update`,
   or a work item or old finding with the same label) or `dismissed`, and
   says which row it is.
2. Checks every dataset is the current version on CAP (cap-current-dataset).
   A superseded or unclear dataset stops it: the curator picks the version.
3. Finds the label on CAP by labelset and name -- never by an old id -- and
   takes CAP's own facts: ids, current term, cell count, evidence and
   canonical markers, rationale, synonyms, assessment, feedback.
4. Checks a proposed CL term in OLS4 (exists, not obsolete, right name).
5. Writes data/populations/pop-NNN.yaml and data/work_items/NNN_<atlas>_<label>.yaml
   (and adds the dataset to data/atlases/<atlas>.yaml), validated against
   the schemas, and records an accept_candidate decision.

Without --yes nothing is written: it shows what it would do.
"""

from __future__ import annotations

import csv
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from cap_tracking import decisions, findings, records, verify
from cap_tracking.generated import vocab
from cap_tracking.migrate_populations import ATLAS_IDS, CAP_FIELDS, PLACEHOLDER
from cap_tracking.slugify import slug

REFUSE_STATUS = {
    "tracked": "triage found it already tracked",
    "tracked-needs-update": "triage found it already tracked, with something to update",
    "dismissed": "triage dismissed it",
}


class Refused(Exception):
    """A candidate that must not be accepted, with the reason for the curator."""


@dataclass
class Plan:
    candidate: dict
    population: dict
    work_item: dict
    atlas: dict
    atlas_is_new: bool
    notes: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def read_candidates(path: Path) -> dict[str, dict]:
    with path.open(newline="") as fh:
        return {row["id"]: row for row in csv.DictReader(fh, delimiter="\t")}


def _datasets(text: str) -> list[str]:
    return [d for d in re.split(r"[,;\s]+", text or "") if d]


def _clean(value):
    """CAP writes the literal "unknown" for a blank field; that's no value."""
    if isinstance(value, list):
        value = [v for v in value if str(v).strip().lower() != PLACEHOLDER]
        return value or None
    if isinstance(value, str) and value.strip().lower() == PLACEHOLDER:
        return None
    return value if value not in ("", None) else None


def label_from_cap(project: str, dataset: str, labelset: str, lab: dict, feedback: list[dict]) -> dict:
    """A PopulationLabel, every fact taken from CAP's own label record."""
    label = {"project_id": str(project), "dataset_id": str(dataset), "labelset_name": labelset,
             "label_id": str(lab["id"]), "label_name": lab["name"]}
    for cap_key, slot in CAP_FIELDS.items():
        value = _clean(lab.get(cap_key))
        if value is None:
            continue
        if slot == "author_synonyms" and isinstance(value, list):
            value = ", ".join(value)
        label[slot] = list(value) if slot in ("evidence_markers", "canonical_markers") else value
    if feedback:
        label["feedback"] = feedback
    return label


def atlas_for(project_id: str, data_dir: Path) -> str | None:
    """The atlas_id a CAP project belongs to: from data/atlases/, else from an
    old finding in the same project."""
    for aid, atlas in records.load_all("atlas", data_dir).items():
        if any(v.get("project_id") == project_id for v in atlas.get("cap_versions", [])):
            return aid
    for p in (data_dir / "findings").glob("*.yaml"):
        f = findings.parse(p.read_text()).fields
        if any(link.get("project_id") == project_id for link in f.get("cap_links", [])):
            return ATLAS_IDS.get(f.get("atlas"))
    return None


def already_tracked(project_id: str, labelset: str, name: str, label_ids: set[str], data_dir: Path) -> list[str]:
    """Work items or old findings that already cover this label."""
    hits = []
    pops = records.load_all("population", data_dir)
    for wid, item in records.load_all("work_item", data_dir).items():
        for lb in pops.get(item.get("population_id"), {}).get("labels", []):
            if lb.get("label_id") in label_ids or (lb.get("label_name") == name and lb.get("labelset_name") == labelset):
                hits.append(wid)
                break
    for p in sorted((data_dir / "findings").glob("*.yaml")):
        f = findings.parse(p.read_text()).fields
        for link in f.get("cap_links", []):
            if link.get("label_id") in label_ids or (
                    link.get("label_name") == name and link.get("project_id") in (project_id, None)):
                hits.append(p.stem)
                break
    return hits


def plan(candidate: dict, cap, ols: verify.Ols, data_dir: Path, number: int, today: str,
         atlas_id: str | None = None) -> Plan:
    """Everything accepting this candidate would write, checked, or Refused."""
    cid, name, labelset = candidate["id"], candidate["label"], candidate["labelset"]
    status = candidate.get("status", "")
    if status in REFUSE_STATUS:
        rows = candidate.get("tracker_rows") or "none named"
        raise Refused(f"{cid} {name!r}: {REFUSE_STATUS[status]} (rows: {rows}). "
                      + (f"Triage's note: {candidate['notes']}" if candidate.get("notes") else ""))
    if status != "new":
        raise Refused(f"{cid} {name!r}: status {status!r}; only 'new' candidates can be accepted")

    project = candidate["project_id"]
    labels, notes, warnings = [], [], []
    for dataset in _datasets(candidate["dataset_ids"]):
        r = cap.resolve(project, dataset)
        if r.get("status") != "current":
            where = (f"; the current copy is project {r.get('current_project')}, dataset {r.get('current_dataset')}"
                     if r.get("status") == "superseded" else "")
            raise Refused(f"{cid} {name!r}: dataset {dataset} is {r.get('status')}{where}. "
                          "Pick the version to use (cap-current-dataset), then re-run triage on it.")
        from cap_tracking.cap_sync import feedback_for, find_label

        hit = find_label(cap.snapshot(dataset), name=name, labelset=labelset)
        if not hit:
            raise Refused(f"{cid} {name!r}: no single label of that name in labelset {labelset!r} "
                          f"of dataset {dataset} on CAP")
        ls, _, lab = hit
        fb, fb_error = feedback_for(cap, project, dataset, lab["id"])
        if fb_error:
            warnings.append(f"dataset {dataset}: couldn't read feedback ({fb_error})")
        labels.append(label_from_cap(project, dataset, ls, lab, fb))

    hits = already_tracked(project, labelset, name, {lb["label_id"] for lb in labels}, data_dir)
    if hits:
        raise Refused(f"{cid} {name!r}: already tracked as {', '.join(hits)}")

    if candidate.get("current_id") and labels[0].get("current_cl_id") != candidate["current_id"]:
        notes.append(f"CAP now maps it to {labels[0].get('current_cl_id')}; triage saw {candidate['current_id']}")

    atlas_id = atlas_id or atlas_for(project, data_dir)
    if not atlas_id:
        raise Refused(f"{cid} {name!r}: project {project} isn't in any atlas yet; give --atlas-id")

    pop_id = f"pop-{number:03d}"
    work_id = f"{number:03d}_{atlas_id}_{slug(name.replace('+', ' plus'))}"
    population = {"population_id": pop_id, "atlas_id": atlas_id, "labels": labels, "last_synced": today}

    cls = candidate.get("class", "")
    item = {"work_item_id": work_id, "population_id": pop_id,
            "kind": "new_term" if cls == "new-term-needed" else "mapping_fix",
            "found_by": "triage",
            "found_note": f"{candidate['_file']} {cid}" + (f": {candidate['notes']}" if candidate.get("notes") else ""),
            "created": today, "last_synced": today, "source_tags": ["triage"]}
    if cls in vocab.PROBLEM:
        item["problem"] = [cls]
    elif cls:
        warnings.append(f"triage class {cls!r} isn't a Problem value; left off the work item")
    if candidate.get("proposed_id"):
        check = verify.check_term(ols, candidate["proposed_id"], "claim", candidate.get("proposed_term") or None,
                                  f"{cid} proposed term")
        if check.problems:
            raise Refused("; ".join(check.problems))
        warnings += check.warnings
        item["proposed_cl_id"] = candidate["proposed_id"]
        term = ols.term(candidate["proposed_id"])
        item["proposed_cl_term"] = term.label or candidate.get("proposed_term", "")
    if candidate.get("signals"):
        item["evidence"] = f"triage signals: {candidate['signals']}"

    existing = records.load_all("atlas", data_dir).get(atlas_id)
    atlas = dict(existing) if existing else {"atlas_id": atlas_id, "atlas_name": candidate.get("atlas") or atlas_id}
    versions = [dict(v, dataset_ids=list(v.get("dataset_ids", []))) for v in atlas.get("cap_versions", [])]
    v = next((v for v in versions if v["project_id"] == project), None)
    if v is None:
        v = {"project_id": project, "dataset_ids": []}
        versions.append(v)
    for lb in labels:
        if lb["dataset_id"] not in v["dataset_ids"]:
            v["dataset_ids"].append(lb["dataset_id"])
    atlas["cap_versions"] = versions

    return Plan(candidate, population, item, atlas, existing is None, notes, warnings)


def write_plan(p: Plan, who: str, reason: str, data_dir: Path, today: str) -> list[Path]:
    """Write the records and the decision. Everything is validated before anything is written."""
    for kind, data in (("population", p.population), ("work_item", p.work_item), ("atlas", p.atlas)):
        problems = records.validate(kind, data)
        if problems:
            raise Refused(f"{kind} would not be valid: " + "; ".join(problems))
    decision = {"row_id": p.work_item["work_item_id"], "date": today, "who": who,
                "action": "accept_candidate", "reason": reason}
    if p.work_item.get("proposed_cl_id"):
        decision["proposed_cl_id"] = p.work_item["proposed_cl_id"]
        decision["proposed_cl_term"] = p.work_item["proposed_cl_term"]
    problems = decisions.validate(decision)
    if problems:
        raise Refused("decision would not be valid: " + "; ".join(problems))
    paths = [records.write("population", p.population, data_dir),
             records.write("work_item", p.work_item, data_dir),
             records.write("atlas", p.atlas, data_dir, overwrite=True)]
    decisions.append(decision, data_dir / "decisions.jsonl")
    return paths


def describe(p: Plan) -> str:
    w, pop = p.work_item, p.population
    out = [f"{p.candidate['id']} {p.candidate['label']!r} -> {w['work_item_id']} ({w['kind']}), {pop['population_id']}"]
    for lb in pop["labels"]:
        out.append(f"    CAP: project {lb['project_id']} dataset {lb['dataset_id']} label {lb['label_id']} "
                   f"[{lb['labelset_name']}] {lb.get('current_cl_id', '?')} {lb.get('current_cl_term', '')}, "
                   f"{lb.get('cells', '?')} cells, {len(lb.get('feedback', []))} feedback")
    if w.get("problem"):
        out.append(f"    problem: {', '.join(w['problem'])}")
    if w.get("proposed_cl_id"):
        out.append(f"    proposed: {w['proposed_cl_id']} {w['proposed_cl_term']} (checked in OLS4)")
    if p.atlas_is_new:
        out.append(f"    new atlas: {p.atlas['atlas_id']}")
    out += [f"    note: {n}" for n in p.notes] + [f"    warning: {x}" for x in p.warnings]
    return "\n".join(out)


def run(candidates_file: Path, ids: list[str], who: str, reason: str, yes: bool = False,
        atlas_id: str | None = None, cap=None, ols: verify.Ols | None = None,
        data_dir: Path = records.DATA, today: str | None = None) -> int:
    today = today or date.today().isoformat()
    cands = read_candidates(candidates_file)
    missing = [i for i in ids if i not in cands]
    if missing:
        print(f"ERROR: no candidate {', '.join(missing)} in {candidates_file}", file=sys.stderr)
        return 1
    if yes and not (who and reason):
        print("ERROR: --who and --reason are required to accept (they go in the decisions log).", file=sys.stderr)
        return 1
    if cap is None:
        from cap_tracking import cap_sync

        cap = cap_sync.Cap(cap_sync.load_resolver())
    ols = ols or verify.Ols()

    taken = records.used_numbers(data_dir)
    refused = 0
    for cid in ids:
        number = max(taken | {0}) + 1
        try:
            p = plan({**cands[cid], "_file": str(candidates_file)}, cap, ols, data_dir, number, today, atlas_id)
        except Refused as e:
            print(f"REFUSED {e}")
            refused += 1
            continue
        print(describe(p))
        if yes:
            for path in write_plan(p, who, reason, data_dir, today):
                print(f"    wrote {path}")
            taken.add(number)
        else:
            taken.add(number)  # so a dry run of several shows the numbers they'd really get
    if not yes:
        print("\nDry run: nothing written. Add --yes --who NAME --reason TEXT to accept.")
    return 1 if refused and refused == len(ids) else 0
