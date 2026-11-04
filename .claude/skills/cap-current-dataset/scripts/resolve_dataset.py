"""Check whether a CAP (celltype.info) dataset link points at the current
published version, and if not, find the version that replaced it.

CAP republishes a project as a new copy with new project, dataset and label
IDs. The old IDs keep working, so nothing errors; they are just out of date.
CAP's dataset search only lists current copies, which is what this relies on.

Usage (from the repo root):
    uv run python .claude/skills/cap-current-dataset/scripts/resolve_dataset.py \
        https://celltype.info/project/1030/dataset/3400/label/895707 [more ...]
    ... resolve_dataset.py 3400 3401          # bare dataset ids also work
    ... resolve_dataset.py --json URL         # machine-readable output

Read-only. Requests are serial; be gentle with the public endpoint.
"""

from __future__ import annotations

import argparse
import json
import re
import sys

from cap_sc_client import CapClient

BASE = "https://celltype.info"
MAX_CANDIDATES = 15          # sessions to open while checking candidates
CONFIRM_OVERLAP = 0.8        # label-name overlap that counts as "same atlas"


def parse_ref(ref: str) -> dict:
    """Accept a celltype.info URL or a bare dataset id."""
    ref = ref.strip()
    if ref.isdigit():
        return {"project": None, "dataset": ref, "label": None}
    m = re.search(r"dataset/(\d+)", ref)
    if not m:
        raise ValueError(f"no dataset id in {ref!r}")
    p = re.search(r"project/(\d+)", ref)
    lab = re.search(r"label/(\d+)", ref)
    return {"project": p and p.group(1), "dataset": m.group(1), "label": lab and lab.group(1)}


def snapshot(cap: CapClient, dataset_id: str) -> dict:
    md = cap.md_session(str(dataset_id))
    md.create_session()
    s = md.dataset_snapshot.model_dump()
    labels = {}  # (labelset name, label name) -> label dict
    for ls in s["labelsets"]:
        for lab in ls["labels"]:
            labels[(ls["name"], lab["name"])] = lab
    return {
        "id": str(s["id"]), "name": s["name"], "description": (s.get("description") or "").strip(),
        "cell_count": s.get("cell_count"), "version": s["project"]["version"], "labels": labels,
    }


def search(cap: CapClient, text: str):
    df = cap.search_datasets(search=text, limit=100)
    return df if len(df) else None


def overlap(a: dict, b: dict) -> float:
    ka, kb = set(a["labels"]), set(b["labels"])
    return round(len(ka & kb) / len(ka | kb), 3) if ka | kb else 0.0


def url(project, dataset, label=None) -> str:
    u = f"{BASE}/project/{project}/dataset/{dataset}" if project else f"{BASE}/dataset/{dataset}"
    return u + (f"/label/{label}" if label else "")


def resolve(cap: CapClient, ref: str) -> dict:
    r = parse_ref(ref)
    src = snapshot(cap, r["dataset"])
    out = {"input": ref, "input_dataset": src["id"], "input_project": r["project"],
           "input_version": src["version"], "name": src["name"], "cell_count": src["cell_count"]}

    # The label in the link, if any.
    src_label = None
    if r["label"]:
        for (ls, name), lab in src["labels"].items():
            if str(lab["id"]) == r["label"]:
                src_label = (ls, name, lab)
                break
        out["input_label"] = ({"id": r["label"], "labelset": src_label[0], "name": src_label[1],
                               "ontology_term_id": src_label[2].get("ontology_term_id")}
                              if src_label else {"id": r["label"], "note": "label id not found in dataset"})

    # Search by title; fall back to the part before " - " or "(".
    hits = search(cap, src["name"])
    if hits is None:
        hits = search(cap, re.split(r" - |\(", src["name"])[0].strip())
    if hits is None:
        return {**out, "status": "not_found",
                "note": "not in CAP search: unpublished, private, renamed beyond recognition, or withdrawn"}

    listed = set(hits["id"].astype(str))
    # Exact-title hits first, then the rest, capped.
    hits = hits.assign(_exact=hits["name"] == src["name"]).sort_values("_exact", ascending=False)
    cands = []
    for _, h in hits.head(MAX_CANDIDATES).iterrows():
        cid = str(h["id"])
        c = src if cid == src["id"] else snapshot(cap, cid)
        cands.append({
            "dataset": cid, "project": h["project"]["id"], "name": h["name"], "version": c["version"],
            "cell_count": c["cell_count"], "same_title": h["name"] == src["name"],
            "same_description": bool(src["description"]) and c["description"] == src["description"],
            "label_overlap": overlap(src, c), "_snap": c,
        })

    confirmed = [c for c in cands if c["same_title"] and
                 (c["same_description"] or c["label_overlap"] >= CONFIRM_OVERLAP)]
    if confirmed:
        best = max(confirmed, key=lambda c: c["version"])
        status = "current" if best["dataset"] == src["id"] else "superseded"
    elif src["id"] in listed:
        best, status = next(c for c in cands if c["dataset"] == src["id"]), "current"
    else:
        likely = sorted((c for c in cands if c["same_description"] or c["label_overlap"] >= CONFIRM_OVERLAP),
                        key=lambda c: (-c["label_overlap"], -c["version"]))
        return {**out, "status": "needs_choice",
                "note": "not listed in search and no candidate has the same title; a human must pick",
                "candidates": [{k: v for k, v in c.items() if k != "_snap"} for c in (likely or cands)]}

    res = {**out, "status": status, "current_project": best["project"], "current_dataset": best["dataset"],
           "current_version": best["version"], "current_name": best["name"],
           "current_cell_count": best["cell_count"], "current_url": url(best["project"], best["dataset"])}

    if src_label:
        ls, name, lab = src_label
        new = best["_snap"]["labels"].get((ls, name))
        if new is None:
            res["current_label"] = {"note": f"no label named {name!r} in labelset {ls!r} of the current dataset"}
        else:
            res["current_label"] = {
                "id": str(new["id"]), "labelset": ls, "name": name,
                "ontology_term_id": new.get("ontology_term_id"), "count": new.get("count"),
                "ontology_changed": new.get("ontology_term_id") != lab.get("ontology_term_id"),
                "count_changed": new.get("count") != lab.get("count"),
            }
            res["current_url"] = url(best["project"], best["dataset"], new["id"])
    return res


def summary(r: dict) -> str:
    lines = [f"{r['input']}", f"  {r['name']}  (CAP project version {r['input_version']})"]
    st = r["status"]
    if st == "current":
        lines.append(f"  CURRENT: dataset {r['input_dataset']} is the latest published copy.")
    elif st == "superseded":
        lines.append(f"  SUPERSEDED: replaced by project {r['current_project']} / dataset "
                     f"{r['current_dataset']} (version {r['current_version']}).")
    elif st == "needs_choice":
        lines.append(f"  NEEDS A CHOICE: {r['note']}. Candidates:")
        for c in r["candidates"]:
            lines.append(f"    - dataset {c['dataset']} (project {c['project']}, v{c['version']}): {c['name']}"
                         f"  | label overlap {c['label_overlap']}, same description {c['same_description']}")
    else:
        lines.append(f"  NOT FOUND: {r['note']}.")
    if "current_label" in r:
        cl, il = r["current_label"], r.get("input_label", {})
        if "id" in cl:
            flags = [f for f, on in (("ontology term changed", cl["ontology_changed"]),
                                     ("cell count changed", cl["count_changed"])) if on]
            lines.append(f"  label {il.get('id')} '{cl['name']}' ({cl['labelset']}) -> label {cl['id']}"
                         f"; {cl['ontology_term_id']}; {cl['count']} cells"
                         + (f"  [{', '.join(flags)}]" if flags else ""))
        else:
            lines.append(f"  label: {cl['note']}")
    if r.get("current_url"):
        lines.append(f"  current link: {r['current_url']}")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("refs", nargs="+", help="celltype.info dataset/label URLs or bare dataset ids")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a summary")
    a = ap.parse_args(argv)
    cap = CapClient()
    results = []
    for ref in a.refs:
        try:
            results.append(resolve(cap, ref))
        except Exception as e:  # report and carry on with the other refs
            results.append({"input": ref, "status": "error", "note": f"{type(e).__name__}: {e}"})
    if a.json:
        print(json.dumps(results, indent=2, default=str))
    else:
        print("\n\n".join(summary(r) if r["status"] != "error" else f"{r['input']}\n  ERROR: {r['note']}"
                          for r in results))
    return 0 if all(r["status"] == "current" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
