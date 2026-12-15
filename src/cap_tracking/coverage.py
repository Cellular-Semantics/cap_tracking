"""The coverage sweep: how many HCA cell sets on CAP have an exact CL term.

Repeats, as a command, the sweep first done by hand in
reports/coverage/hca_exact_cl_coverage_2026-11-30.md (PR #27):

1. List the HCA datasets on CAP (`cap datasets --consortium "Human Cell
   Atlas"`) and match each project to an atlas in data/atlases/.
2. Read every dataset's labels and CL terms through the CAP client the
   cap-current-dataset skill uses (the same read sync-cap makes). This also
   works for PBMC, which offers no CAS JSON export.
3. Merge labels with the same labelset and label name across an atlas's
   datasets into one cell set, and apply the scope rules (SCOPE_RULES).
4. Keep each saved judgement while CAP's term is the one it was made
   against; otherwise clear it. A label whose name is its CL term's name is
   judged exact by rule. Everything else is left for the coverage-judge
   skill, listed in reports/coverage/raw/<date>_to_judge.tsv.
5. Write data/coverage/<atlas>.yaml and a snapshot of the counts,
   data/coverage_snapshots/<date>.yaml, for the dashboard.

Judgements come back through `coverage-judge` (judge()), which checks every
better_cl_id in OLS4 before anything is written.
"""

from __future__ import annotations

import csv
import json
import re
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from collections.abc import Callable
from datetime import date
from pathlib import Path

from cap_tracking import records

CONSORTIUM = "Human Cell Atlas"
RAW = Path("reports/coverage/raw")
DELAY = 0.5  # seconds between CAP reads

# Scope rules, from the 2026-11-30 report's "Left out" list. Each is
# (reason, test on (atlas_id, labelset, label name, CAP term name)).
SCOPE_RULES: list[tuple[str, Callable[[str, str, str, str], bool]]] = [
    ("CELLxGENE cell_type labelset: its labels are CL term names, so exact by construction",
     lambda atlas, ls, name, term: ls == "cell_type"),
    ("PBMC Level_4, the finest level, left out as requested",
     lambda atlas, ls, name, term: atlas == "pbmc" and ls == "Level_4"),
    ("amacrine cells in the optic nerve atlas are out of scope for the coming work",
     lambda atlas, ls, name, term: atlas == "optic-nerve" and "amacrine" in f"{name} {term}".lower()),
]

TO_JUDGE_COLUMNS = [
    "atlas_id", "labelset", "label", "full_name", "dataset_ids", "cells", "cap_cl_id", "cap_cl_term",
    "other_cap_cl_ids", "name_match_id", "name_match_term", "name_match_relation", "curator_term_exists",
    "ontology_assessment", "markers", "synonyms", "was",
    # filled in by the judge:
    "category", "better_cl_id", "better_cl_term", "new_term_kind", "judgement_note",
]
JUDGEMENT_FIELDS = ("category", "better_cl_id", "better_cl_term", "new_term_kind", "judgement_note",
                    "judged_cap_cl_id", "judged_by", "judged_on")


# ---- reading CAP -------------------------------------------------------------

def hca_datasets(runner=None) -> list[dict]:
    from cap_tracking import triage

    return triage.cap(["datasets", "--consortium", CONSORTIUM], runner or triage.run_tool)["datasets"]


def read_dataset(dataset_id: str, client=None, cache_dir: Path | None = None, refresh: bool = False) -> dict:
    """{name, labelsets: [{name, mode, labels: [...]}]} from CAP's dataset snapshot.

    Cached for the day under reports/coverage/raw/snapshots/<date>/, so a
    rerun the same day reads nothing again unless refresh is set.
    """
    cache_dir = cache_dir or RAW / "snapshots" / date.today().isoformat()
    dest = cache_dir / f"{dataset_id}.json"
    if dest.exists() and not refresh:
        return json.loads(dest.read_text())
    client = client or _client()
    time.sleep(DELAY)
    md = client.md_session(str(dataset_id))
    md.create_session()
    s = md.dataset_snapshot.model_dump()
    out = {"id": str(s["id"]), "name": s["name"], "labelsets": [
        {"name": ls["name"], "mode": ls.get("mode"), "labels": [
            {k: lab.get(k) for k in ("id", "name", "full_name", "count", "ontology_term_id", "ontology_term",
                                      "ontology_term_exists", "marker_genes", "synonyms", "ontology_assessment")}
            for lab in ls["labels"]]}
        for ls in s["labelsets"] if ls.get("mode") == "cell-labels"]}
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out))
    return out


_CLIENT = []


def _client():
    """One CAP client per run, from the cap-current-dataset skill's resolver."""
    if not _CLIENT:
        from cap_tracking import cap_sync

        _CLIENT.append(cap_sync.load_resolver().CapClient())
    return _CLIENT[0]


# ---- building cell sets ------------------------------------------------------

def _ascii(text: str) -> str | None:
    """`text` in plain ASCII, or None if it holds a character that can't be.

    Greek letters are spelled out as CL writes them (γδ -> " gamma  delta "),
    accents dropped (é -> e), superscripts flattened (⁺ -> +), and dashes,
    minus signs and spaces of any kind made plain. Anything else non-ASCII
    gives None, so the name rule is not applied and the label is judged.
    """
    out = []
    for ch in unicodedata.normalize("NFKD", text or ""):
        cat = unicodedata.category(ch)
        if ch.isascii():
            out.append(ch)
        elif unicodedata.name(ch, "").startswith("GREEK"):
            out.append(f" {unicodedata.name(ch).split()[-1].lower()} ")
        elif cat == "Mn":                        # an accent split off by NFKD
            continue
        elif cat == "Pd" or ch == "−":      # en dash, minus sign, ...
            out.append("-")
        elif cat.startswith(("P", "Z")):         # other punctuation, spaces
            out.append(" ")
        else:
            return None
    return "".join(out)


def _norm(text: str) -> str:
    """Lower case, plain words, plurals dropped, a marker's trailing + or -
    spelled out the way CL names markers (CD14+ -> cd14 positive)."""
    text = re.sub(r"(?<=[a-z0-9])\+(?![a-z0-9])", " positive ", (text or "").lower())
    text = re.sub(r"(?<=[a-z0-9])-(?![a-z0-9])", " negative ", text)
    words = re.sub(r"[^a-z0-9+]+", " ", text).split()
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in words)


def name_is_term(name: str, term: str) -> bool:
    """The label's own name is its CL term's name, plural or case aside.

    Only the label name: CAP fills a label's full_name with its CL term's
    name when the authors gave none, so comparing that proves nothing.
    A name or term with a character `_ascii` can't read never matches:
    dropping it could hide a qualifier (γδ T cells is not T cell).
    """
    name, term = _ascii(name), _ascii(term)
    if not name or not term:
        return False
    return bool(_norm(name)) and _norm(name) == _norm(term)


def excluded_reason(atlas_id: str, labelset: str, label: str, term: str) -> str:
    return next((reason for reason, test in SCOPE_RULES if test(atlas_id, labelset, label, term or "")), "")


def cell_sets(atlas_id: str, datasets: dict[str, dict]) -> list[dict]:
    """One cell set per (labelset, label name) across the atlas's datasets, in CAP's order.

    Where datasets give different CL terms, the term most cells carry is
    cap_cl_id and the rest go in other_cap_cl_ids.
    """
    grouped: dict[tuple[str, str], list[tuple[str, dict]]] = {}
    for did, ds in datasets.items():
        for ls in ds["labelsets"]:
            for lab in ls["labels"]:
                grouped.setdefault((ls["name"], lab["name"]), []).append((did, lab))
    out = []
    for (ls, name), hits in grouped.items():
        weight: Counter = Counter()
        terms: dict[str, str] = {}
        for _, lab in hits:
            cid = lab.get("ontology_term_id") or ""
            if cid.startswith("CL:"):
                weight[cid] += lab.get("count") or 0
                terms[cid] = lab.get("ontology_term") or ""
        ranked = [c for c, _ in weight.most_common()] or sorted(terms)
        cs = {"labelset": ls, "label": name,
              "dataset_ids": sorted({d for d, _ in hits}, key=int),
              "cells": sum(lab.get("count") or 0 for _, lab in hits)}
        if ranked:
            cs["cap_cl_id"], cs["cap_cl_term"] = ranked[0], terms[ranked[0]]
            if ranked[1:]:
                cs["other_cap_cl_ids"] = ranked[1:]
        reason = excluded_reason(atlas_id, ls, name, cs.get("cap_cl_term", ""))
        if reason:
            cs["excluded_reason"] = reason
        cs["_label"] = hits[0][1]  # for the to-judge list; dropped before writing
        out.append(cs)
    return out


def current_name(curie: str, ols=None) -> str:
    """A CL term's current name in OLS4 (CAP stores the name it had when mapped),
    or "" if it can't be had."""
    try:
        t = (ols or _ols()).term(curie)
    except Exception:
        return ""
    return t.label if t.exists and not t.obsolete else ""


_OLS = []


def _ols():
    if not _OLS:
        from cap_tracking import verify

        _OLS.append(verify.Ols())
    return _OLS[0]


def carry_forward(new: list[dict], old: list[dict], today: str, name_of=None) -> list[str]:
    """Copy each saved judgement onto the new cell sets in place, where CAP's
    term hasn't changed; judge exact by rule where the label's name is the
    term's current name (both CAP's stored name and OLS4's must match, so a
    term CL has since renamed or narrowed goes to the judge).
    Returns messages about judgements cleared because CAP changed its term."""
    name_of = name_of or current_name
    saved = {(c["labelset"], c["label"]): c for c in old}
    cleared = []
    for cs in new:
        if cs.get("excluded_reason"):
            continue
        prev = saved.get((cs["labelset"], cs["label"]))
        if prev and prev.get("judged_by") == "rule":
            prev = None  # the rule is applied afresh every sweep
        if prev and prev.get("category"):
            if prev.get("judged_cap_cl_id", "") == cs.get("cap_cl_id", ""):
                cs.update({k: prev[k] for k in JUDGEMENT_FIELDS if prev.get(k)})
                continue
            cs["_was"] = f"{prev['category']} against {prev.get('judged_cap_cl_id') or 'no term'}"
            cleared.append(f"{cs['labelset']} / {cs['label']}: CAP's term changed "
                           f"({prev.get('judged_cap_cl_id') or 'none'} -> {cs.get('cap_cl_id') or 'none'}); judge it again")
        if name_is_term(cs["label"], cs.get("cap_cl_term", "")) and name_is_term(cs["label"], name_of(cs["cap_cl_id"])):
            cs.update({"category": "exact", "judged_cap_cl_id": cs["cap_cl_id"], "judged_by": "rule",
                       "judged_on": today, "judgement_note": "label name is the CL term's name"})
    return cleared


# ---- the tracker's proposals -------------------------------------------------

def proposals(data_dir: Path = records.DATA) -> dict[tuple[str, str, str], set[str]]:
    """(atlas_id, labelset, label name) -> CL ids our work items propose, or
    "new-term-in-cl" for a new-term request whose CL issue closed with a term.

    A cell set counts as proposed when it has one of these that isn't CAP's
    own term (see count()).
    """
    from cap_tracking import findings_store

    pops = records.load_all("population", data_dir)
    out: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    for wid, item in records.load_all("work_item", data_dir).items():
        if item.get("status") == "new-term-rejected":
            continue
        pop = pops.get(item.get("population_id"), {})
        row = findings_store.get_row(wid, data_dir)
        marks = set()
        if row.get("proposed_cl_id", "").startswith("CL:"):
            marks.add(row["proposed_cl_id"])
        ntr = item.get("new_term_request") or {}
        # A closed request counts only if CL added the term (not closed as not planned or duplicate).
        if item.get("kind") == "new_term" and (ntr.get("new_cl_id") or row.get("github_issue_status") == "done"):
            marks.add(ntr.get("new_cl_id") or "new-term-in-cl")
        for lb in pop.get("labels", []):
            if marks:
                out[(pop.get("atlas_id", ""), lb.get("labelset_name", ""), lb.get("label_name", ""))] |= marks
    return out


def tracked(data_dir: Path = records.DATA) -> set[tuple[str, str, str]]:
    """(atlas_id, labelset, label name) of every label a work item is about."""
    pops = records.load_all("population", data_dir)
    out = set()
    for item in records.load_all("work_item", data_dir).values():
        pop = pops.get(item.get("population_id"), {})
        out |= {(pop.get("atlas_id", ""), lb.get("labelset_name", ""), lb.get("label_name", ""))
                for lb in pop.get("labels", [])}
    return out


def with_work_item(cov: dict, keys: set) -> int:
    """In-scope cell sets of one atlas that the tracker has a work item on."""
    return sum(1 for cs in cov.get("cell_sets", []) if not cs.get("excluded_reason")
               and (cov["atlas_id"], cs["labelset"], cs["label"]) in keys)


# ---- counting ----------------------------------------------------------------

COUNT_KEYS = ("exact", "proposed", "better_term_exists", "need_new_term", "need_new_term_state",
              "not_a_single_type", "unjudged", "excluded")


def count(cov: dict, props: dict | None = None) -> dict:
    """One AtlasCount for an atlas's coverage record."""
    props = props or {}
    n = dict.fromkeys(COUNT_KEYS, 0)
    for cs in cov.get("cell_sets", []):
        cat = cs.get("category")
        if cs.get("excluded_reason"):
            n["excluded"] += 1
        elif not cat:
            n["unjudged"] += 1
        elif cat in ("exact", "not_a_single_type"):
            n[cat] += 1
        elif props.get((cov["atlas_id"], cs["labelset"], cs["label"]), set()) - {cs.get("cap_cl_id")}:
            n["proposed"] += 1
        elif cat == "need_new_term" and cs.get("new_term_kind") == "state":
            n["need_new_term_state"] += 1
        else:
            n[cat] += 1
    total = len(cov.get("cell_sets", [])) - n["excluded"]
    return {"atlas_id": cov["atlas_id"], "cell_sets_counted": total, **n}


def snapshot(today: str, data_dir: Path = records.DATA) -> dict:
    props = proposals(data_dir)
    covs = records.load_all("coverage", data_dir)
    return {"snapshot_id": today, "taken_on": today,
            "atlas_counts": [count(c, props) for c in covs.values()]}


def write_snapshot(today: str, data_dir: Path = records.DATA) -> Path:
    return records.write("coverage_snapshot", snapshot(today, data_dir), data_dir, overwrite=True)


# ---- the sweep ---------------------------------------------------------------

def atlas_for_projects(data_dir: Path = records.DATA) -> dict[str, str]:
    return {v["project_id"]: aid for aid, a in records.load_all("atlas", data_dir).items()
            for v in a.get("cap_versions", [])}


def _to_judge_row(atlas_id: str, cs: dict, hints: dict) -> dict:
    lab = cs["_label"]
    h = hints.get(id(cs), {})
    return {
        "atlas_id": atlas_id, "labelset": cs["labelset"], "label": cs["label"],
        "full_name": lab.get("full_name") or "", "dataset_ids": " ".join(cs["dataset_ids"]),
        "cells": cs["cells"], "cap_cl_id": cs.get("cap_cl_id", ""), "cap_cl_term": cs.get("cap_cl_term", ""),
        "other_cap_cl_ids": " ".join(cs.get("other_cap_cl_ids", [])),
        "name_match_id": h.get("exact_hit_id", ""), "name_match_term": h.get("exact_hit_term", ""),
        "name_match_relation": h.get("exact_hit_relation", ""),
        "curator_term_exists": "" if lab.get("ontology_term_exists") is None else str(lab["ontology_term_exists"]).lower(),
        "ontology_assessment": (lab.get("ontology_assessment") or "").replace("\n", " ").replace("\t", " "),
        "markers": " ".join(lab.get("marker_genes") or [])[:200],
        "synonyms": " | ".join(lab.get("synonyms") or []),
        "was": cs.get("_was", ""),
    }


def name_hints(sets: list[dict]) -> dict[int, dict]:
    """Search CL for each unjudged label's name (triage's batched exact search),
    to tell the judge where a term named like the label sits."""
    from cap_tracking import triage

    rows = []
    for cs in sets:
        lab = cs["_label"]
        rows.append({"current_id": cs.get("cap_cl_id", ""), "full_name": lab.get("full_name") or "",
                     "label": cs["label"], "current_found": "", "current_label_now": "",
                     "current_in_ubergraph": "", "exact_hit_id": "", "exact_hit_term": "",
                     "exact_hit_relation": "", "_cs": cs})
    if rows:
        try:
            for w in triage.ontology_pass(rows):
                print(f"  oq warning: {w}", file=sys.stderr)
        except Exception as e:  # hints help the judge; their absence mustn't stop the sweep
            print(f"Couldn't search CL for label names ({type(e).__name__}); the to-judge list has no "
                  "name_match columns. The judge searches OLS4 itself.", file=sys.stderr)
            return {}
    return {id(r["_cs"]): r for r in rows}


def sweep(atlas_ids: list[str] | None = None, new_atlas: dict[str, str] | None = None,
          refresh: bool = False, hints: bool = True, today: str | None = None,
          data_dir: Path = records.DATA, raw_dir: Path = RAW,
          list_datasets=hca_datasets, read=read_dataset) -> int:
    today = today or date.today().isoformat()
    new_atlas = new_atlas or {}
    datasets = list_datasets()
    by_project: dict[str, list[dict]] = defaultdict(list)
    for d in datasets:
        by_project[d["project_id"]].append(d)
    known = atlas_for_projects(data_dir)

    unknown = sorted(p for p in by_project if p not in known and p not in new_atlas)
    if unknown:
        print("These HCA projects are in no atlas yet. Name each once with --new-atlas PROJECT=ATLAS_ID:",
              file=sys.stderr)
        for p in unknown:
            print(f"  {p}: {by_project[p][0]['project_name']}", file=sys.stderr)
        return 1
    for p, aid in new_atlas.items():
        if p in by_project and p not in known:
            records.write("atlas", {"atlas_id": aid, "atlas_name": by_project[p][0]["project_name"],
                                    "cap_versions": [{"project_id": p, "dataset_ids": sorted(
                                        (d["dataset_id"] for d in by_project[p]), key=int)}]}, data_dir)
            known[p] = aid
            print(f"New atlas {aid} for project {p}")

    # An atlas whose project isn't tagged HCA any more may have lost its tag on republishing.
    tagged = {known[p] for p in by_project}
    for aid in sorted(set(known.values()) - tagged):
        print(f"Note: atlas {aid} has no dataset tagged {CONSORTIUM!r} on CAP; not swept. "
              "If CAP republished it, its tag may have been lost.", file=sys.stderr)

    to_judge: list[dict] = []
    pending: list[tuple[str, dict]] = []
    for project, dsets in sorted(by_project.items(), key=lambda kv: known[kv[0]]):
        aid = known[project]
        if atlas_ids and aid not in atlas_ids:
            continue
        print(f"{aid} (project {project}): reading {len(dsets)} datasets", file=sys.stderr)
        read_ok = {}
        for d in sorted(dsets, key=lambda d: int(d["dataset_id"])):
            try:
                read_ok[d["dataset_id"]] = read(d["dataset_id"], refresh=refresh)
            except Exception as e:  # one unreadable dataset shouldn't stop the sweep
                print(f"  dataset {d['dataset_id']}: couldn't read ({type(e).__name__}: {e})", file=sys.stderr)
        if len(read_ok) < len(dsets):
            print(f"  {aid}: left as it was, since not every dataset could be read", file=sys.stderr)
            continue
        old = records.load_all("coverage", data_dir).get(aid, {}).get("cell_sets", [])
        sets = cell_sets(aid, read_ok)
        for msg in carry_forward(sets, old, today):
            print(f"  {msg}", file=sys.stderr)
        pending.append((aid, {"atlas_id": aid, "project_id": project, "swept_on": today, "cell_sets": sets}))

    unjudged = [cs for _, cov in pending for cs in cov["cell_sets"]
                if not cs.get("category") and not cs.get("excluded_reason")]
    found = name_hints(unjudged) if hints else {}
    for aid, cov in pending:
        for cs in cov["cell_sets"]:
            if not cs.get("category") and not cs.get("excluded_reason"):
                to_judge.append(_to_judge_row(aid, cs, found))
            cs.pop("_label", None)
            cs.pop("_was", None)
        records.write("coverage", cov, data_dir, overwrite=True)

    snap = write_snapshot(today, data_dir)
    out = raw_dir / f"{today}_to_judge.tsv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=TO_JUDGE_COLUMNS, delimiter="\t")
        w.writeheader()
        w.writerows(to_judge)
    print(f"Swept {len(pending)} atlases. Snapshot: {snap}")
    print(f"{len(to_judge)} cell sets to judge -> {out}")
    print(render_table(snapshot(today, data_dir)))
    return 0


# ---- judging -----------------------------------------------------------------

def judge(path: Path, who: str, today: str | None = None, data_dir: Path = records.DATA, ols=None) -> int:
    """Record judgements from a to-judge TSV (rows with a category filled in).

    Every better_cl_id is checked in OLS4 first, as a claim: it must exist,
    not be obsolete, and better_cl_term must be its current name. Nothing is
    written if any row has a problem.
    """
    from cap_tracking import verify
    from cap_tracking.generated.vocab import COVERAGE_CATEGORY, NEW_TERM_KIND

    if not who:
        print("Say who judged them: --who (e.g. Claude, or a curator's name).", file=sys.stderr)
        return 1
    today = today or date.today().isoformat()
    ols = ols or verify.Ols()
    covs = records.load_all("coverage", data_dir)
    with path.open(newline="") as fh:
        rows = [r for r in csv.DictReader(fh, delimiter="\t") if (r.get("category") or "").strip()]
    problems, done = [], 0
    for i, r in enumerate(rows, start=2):
        r = {k: (v or "").strip() for k, v in r.items()}
        where = f"{path.name} row {i} ({r['atlas_id']} / {r['labelset']} / {r['label']})"
        cov = covs.get(r["atlas_id"])
        cs = next((c for c in (cov or {}).get("cell_sets", [])
                   if c["labelset"] == r["labelset"] and c["label"] == r["label"]), None)
        if cs is None:
            problems.append(f"{where}: no such cell set in data/coverage/ (run coverage-sweep first)")
            continue
        if cs.get("cap_cl_id", "") != r.get("cap_cl_id", ""):
            problems.append(f"{where}: judged against {r.get('cap_cl_id') or 'no term'}, but CAP now has "
                            f"{cs.get('cap_cl_id') or 'no term'}; sweep again and rejudge")
            continue
        if r["category"] not in COVERAGE_CATEGORY:
            problems.append(f"{where}: category {r['category']!r} is not one of {', '.join(COVERAGE_CATEGORY)}")
            continue
        if r["new_term_kind"] and r["new_term_kind"] not in NEW_TERM_KIND:
            problems.append(f"{where}: new_term_kind {r['new_term_kind']!r} is not one of {', '.join(NEW_TERM_KIND)}")
            continue
        if r["better_cl_id"]:
            res = verify.check_term(ols, r["better_cl_id"], "claim", r["better_cl_term"] or None, where)
            problems += res.problems
            for w in res.warnings:
                print(f"  warning: {w}", file=sys.stderr)
        for k in JUDGEMENT_FIELDS:
            cs.pop(k, None)
        cs.update({k: r[k] for k in ("category", "better_cl_id", "better_cl_term", "new_term_kind", "judgement_note")
                   if r[k]})
        cs.update({"judged_cap_cl_id": cs.get("cap_cl_id", ""), "judged_by": who, "judged_on": today})
        if not cs["judged_cap_cl_id"]:
            del cs["judged_cap_cl_id"]
        done += 1
    for aid, cov in covs.items():
        problems += [f"data/coverage/{aid}.yaml: {p}" for p in records.validate("coverage", cov)]
    if problems:
        print("Nothing written:", file=sys.stderr)
        print("\n".join(f"  {p}" for p in problems), file=sys.stderr)
        return 1
    for cov in covs.values():
        records.write("coverage", cov, data_dir, overwrite=True)
    write_snapshot(today, data_dir)
    print(f"Recorded {done} judgements by {who}.")
    print(render_table(snapshot(today, data_dir)))
    return 0


# ---- reporting ---------------------------------------------------------------

def pct(part: int, whole: int) -> str:
    return f"{round(100 * part / whole)}%" if whole else "—"


def render_table(snap: dict) -> str:
    """The report's section 3 table, from a snapshot."""
    head = ("| Atlas | Cell sets | Exact | Exact + proposed | + better term exists | Need new term "
            "(type / state) | Not a single type | Unjudged | Excluded |\n|---|---|---|---|---|---|---|---|---|")
    lines = [head]
    tot = Counter()
    for c in sorted(snap["atlas_counts"], key=lambda c: c["atlas_id"]):
        tot.update({k: c.get(k, 0) for k in ("cell_sets_counted", *COUNT_KEYS)})
        lines.append(_row(c["atlas_id"], c))
    lines.append(_row("**All**", tot))
    return "\n".join(lines)


def _row(name: str, c) -> str:
    n = c.get("cell_sets_counted", 0)
    e, p, f = c.get("exact", 0), c.get("proposed", 0), c.get("better_term_exists", 0)
    return (f"| {name} | {n} | {e} | {pct(e + p, n)} | {pct(e + p + f, n)} | "
            f"{c.get('need_new_term', 0)} / {c.get('need_new_term_state', 0)} | {c.get('not_a_single_type', 0)} | "
            f"{c.get('unjudged', 0)} | {c.get('excluded', 0)} |")
