"""Compare the tracker's populations and work items against CAP and GitHub now.

For every population with at least one label carrying CAP ids, and every
label of it:
  1. is its dataset still the current published version (cap-current-dataset's
     resolver)? A superseded one is re-linked to the same label (labelset and
     name) in the current copy, and flagged; an unclear one is only flagged;
  2. does the label id still name the same label? If CAP now calls it
     something else, nothing is changed and it's flagged;
  3. CAP's facts on the label now: current term, cell count (a change means
     the dataset was updated), evidence and canonical markers, rationale,
     synonyms, assessment, and community feedback with author names.
For every work item: has its proposed term landed on every label (propose
mark_cap_done)? Does feedback propose something else (flag)? Has its filed
CL issue changed state on GitHub (refresh)?

Splits what it finds into three things:
  - refresh: facts written straight to the population or work item, no
    person needed (records.write / records.update, validated first);
  - proposals: candidate decisions, written to
    reports/cap_sync/{date}_proposals.jsonl, *not* to decisions.jsonl -- a
    person accepts them with `review-proposals`;
  - flags: plain strings for a person to read.

Never writes decisions.jsonl directly, never edits CAP, never posts to GitHub.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from datetime import date
from pathlib import Path

from cap_tracking import decisions, findings_store, gh_sync, records
from cap_tracking.schema import CAP_ROUTES, GITHUB_ROUTES

REPO = Path(__file__).resolve().parents[2]
RESOLVER = REPO / ".claude" / "skills" / "cap-current-dataset" / "scripts" / "resolve_dataset.py"
DELAY = 0.5
GH_DELAY = 0.3


def load_resolver():
    spec = importlib.util.spec_from_file_location("resolve_dataset", RESOLVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Cap:
    """One resolve, snapshot and feedback read per dataset per run."""

    def __init__(self, rd):
        self.rd = rd
        self.client = rd.CapClient()
        self._snap, self._res, self._fb = {}, {}, {}
        orig = rd.snapshot

        def cached(cap, dataset_id):
            k = str(dataset_id)
            if k not in self._snap:
                time.sleep(DELAY)
                self._snap[k] = orig(cap, k)
            return self._snap[k]

        rd.snapshot = cached  # resolve() looks the name up at call time

    def resolve(self, project: str, dataset: str) -> dict:
        if dataset not in self._res:
            ref = self.rd.url(project, dataset)
            print(f"  resolving {ref}", file=sys.stderr)
            try:
                self._res[dataset] = self.rd.resolve(self.client, ref)
            except Exception as e:
                self._res[dataset] = {"status": "error", "note": f"{type(e).__name__}: {e}"}
        return self._res[dataset]

    def snapshot(self, dataset: str) -> dict:
        return self.rd.snapshot(self.client, dataset)

    def feedback(self, project: str, dataset: str) -> dict:
        """label_id -> [feedback entries], or {"_error": msg}.

        Reads the same safelisted DatasetInitialStateQuery operation
        snapshot() uses, straight off the raw response -- not through
        CapClient's generated pydantic models, which declare only `uid`
        on CapUser and silently drop `displayName` even though the
        server returns it. That gap is also why cap-client's own
        page-scraping feedback reader loses attribution (it hits a
        second, un-safelisted operation and additionally loses names to
        Next.js payload deduplication -- github.com/Cellular-Semantics/
        cap_skills#14); reading this response directly avoids both.
        """
        if dataset not in self._fb:
            ref = self.rd.url(project, dataset)
            print(f"  feedback  {ref}", file=sys.stderr)
            time.sleep(DELAY)
            try:
                raw_client = self.client._CapClient__client
                response = raw_client.execute(query="", operation_name="DatasetInitialStateQuery",
                                               variables={"datasetId": str(dataset)})
                ds = raw_client.get_data(response)["dataset"]
            except Exception as e:
                self._fb[dataset] = {"_error": f"{type(e).__name__}: {e}"}
                return self._fb[dataset]

            out: dict[str, list[dict]] = {}
            for ls in ds.get("labelsets", []):
                for label in ls.get("labels", []):
                    entries = []
                    for fb in label.get("feedbacks") or []:
                        expl = fb.get("explanation") or {}
                        data = expl.get("data") or {}
                        changes = [{"attribute": c.get("attribute"), "from": c.get("originalValue"),
                                    "to": c.get("newValue")}
                                   for c in (data.get("changes") or []) if isinstance(c, dict)]
                        user = fb.get("user") or {}
                        entries.append({
                            "type": expl.get("type"),
                            "created_at": fb.get("createdAt"),
                            "user": {"displayName": user["displayName"]} if user.get("displayName") else None,
                            "comment": data.get("comment"),
                            "changes": changes,
                        })
                    out[str(label["id"])] = entries
            self._fb[dataset] = out
        return self._fb[dataset]


def find_label(snap: dict, label_id: str | None = None, name: str | None = None, labelset: str | None = None):
    """(labelset, name, label) from a snapshot, by id, or by name (optionally within a labelset)."""
    for (ls, nm), lab in snap["labels"].items():
        if label_id and str(lab["id"]) == str(label_id):
            return ls, nm, lab
    if name:
        hits = [(ls, nm, lab) for (ls, nm), lab in snap["labels"].items()
                if nm == name and (labelset is None or ls == labelset)]
        cell = [h for h in hits if h[0] not in ("assay", "organism", "disease", "tissue", "sex")]
        if len(cell) == 1:
            return cell[0]
    return None


def feedback_for(cap: Cap, project: str, dataset: str, label_id: str) -> tuple[list[dict], str]:
    """(entries in the new Feedback shape, error message or '')."""
    fb = cap.feedback(project, dataset)
    if "_error" in fb:
        return [], fb["_error"]
    out = []
    for e in fb.get(str(label_id), []):
        to_ids = [c["to"] for c in e.get("changes") or [] if c.get("attribute") == "ontologyTermId"]
        author = (e.get("user") or {}).get("displayName") or ""
        out.append({"fb_type": e.get("type"), "fb_date": (e.get("created_at") or "")[:10],
                    "fb_author": author, "fb_to_term_ids": to_ids, "fb_comment": (e.get("comment") or "").strip()})
    return out, ""


def refresh_label(cap: Cap, label: dict) -> tuple[dict, list[str]]:
    """One label with CAP's current facts, and flags for a person.
    A label with no CAP ids, or one that can't be resolved safely, comes
    back unchanged (with a flag)."""
    from cap_tracking.accept import label_from_cap  # one mapping from CAP's fields, shared with `accept`

    name = label.get("label_name")
    if not (label.get("project_id") and label.get("dataset_id") and label.get("label_id")):
        return label, []
    r = cap.resolve(label["project_id"], label["dataset_id"])
    status = r.get("status")
    if status == "error":
        return label, [f"{name}: {r.get('note', 'error')}"]
    if status in ("needs_choice", "not_found"):
        return label, [f"{name} (dataset {label['dataset_id']}): {status} -- {r.get('note', '')}".strip()]

    flags = []
    project, dataset = label["project_id"], label["dataset_id"]
    hit = find_label(cap.snapshot(dataset), label["label_id"])
    if not hit:
        return label, [f"{name}: label {label['label_id']} not in dataset {dataset}"]
    ls, cap_name, lab = hit
    if cap_name != name or (label.get("labelset_name") and ls != label["labelset_name"]):
        return label, [f"{name}: CAP now calls label {label['label_id']} {ls}/{cap_name!r}; nothing changed -- "
                       "check which label this population means"]

    if status == "superseded":
        cur = cap.snapshot(r["current_dataset"])
        chit = find_label(cur, name=name, labelset=ls)
        if not chit:
            return label, [f"{name}: dataset {dataset} is out of date, but the current dataset "
                           f"({r['current_dataset']}) has no label named {name!r} in {ls!r}"]
        flags.append(f"{name}: dataset {dataset} is out of date -> dataset {r['current_dataset']} (auto-updating the link)")
        project, dataset = r["current_project"], r["current_dataset"]
        ls, _, lab = chit

    fb, fb_error = feedback_for(cap, project, dataset, lab["id"])
    fresh = label_from_cap(project, dataset, ls, lab, fb)
    if fb_error:
        flags.append(f"{name}: feedback read failed: {fb_error}")
        fresh.pop("feedback", None)
        if label.get("feedback"):
            fresh["feedback"] = label["feedback"]
    return fresh, flags


def sync_population(cap: Cap, pop: dict) -> dict:
    """{"population": updated record, "changes": ["slot: old -> new", ...], "flags": [...]}"""
    labels, changes, flags = [], [], []
    for label in pop.get("labels", []):
        fresh, f = refresh_label(cap, label)
        flags += f
        for key in sorted(set(label) | set(fresh)):
            if label.get(key) != fresh.get(key):
                old, new = label.get(key), fresh.get(key)
                shown = (lambda v: f"{len(v)} entries" if key == "feedback" and isinstance(v, list) else repr(v))
                changes.append(f"{label.get('label_name')} [{fresh.get('dataset_id', '')}] {key}: {shown(old)} -> {shown(new)}")
        labels.append(fresh)
    return {"population": {**pop, "labels": labels}, "changes": changes, "flags": flags}


def check_work_item(row: dict, labels: list[dict]) -> dict:
    """Proposals and flags for one work item, given its population's labels now."""
    proposals, flags = [], []
    proposed = row.get("proposed_cl_id", "")
    resolved = [lb for lb in labels if lb.get("label_id") and lb.get("current_cl_id")]
    if proposed and resolved:
        applied = [lb for lb in resolved if lb["current_cl_id"] == proposed]
        if len(applied) == len(resolved):
            if row["action_route"] in CAP_ROUTES and row["comment_status"] != "done":
                proposals.append({"row_id": row["row_id"], "date": date.today().isoformat(), "who": "agent:cap_sync",
                                  "action": "mark_cap_done",
                                  "reason": f"CAP now maps every linked label to {proposed}"})
        elif applied:
            flags.append(f"{proposed} applied on {len(applied)} of {len(resolved)} linked label(s)")
    for lb in labels:
        for e in lb.get("feedback", []):
            if e.get("fb_to_term_ids") and proposed and proposed not in e["fb_to_term_ids"]:
                flags.append(f"{lb.get('label_name')}: feedback from {e.get('fb_author') or 'someone'} "
                             f"proposes {', '.join(e['fb_to_term_ids'])}, not the current proposal ({proposed})")
    return {"proposals": proposals, "flags": flags}


def sync_github_issue(row: dict) -> dict:
    """A work item's filed CL issue against GitHub's real state. Read-only
    (gh api graphql). Returns {"output": new_term_request fields to refresh, "flags": [...]}."""
    ticket = row.get("github_ticket", "")
    # A split pair shares one ticket through `continues`; only the NTR half owns it.
    if not ticket or row.get("action_route") not in GITHUB_ROUTES:
        return {"output": {}, "flags": []}
    time.sleep(GH_DELAY)
    result = gh_sync.fetch_issue_state(ticket)
    if not result:
        return {"output": {}, "flags": [f"GitHub check failed for {ticket}"]}
    output = {}
    if result.get("github_issue_state") and result["github_issue_state"] != row.get("github_issue_state", ""):
        output["github_issue_state"] = result["github_issue_state"]
    if result.get("closing_pr") and result["closing_pr"] != row.get("closing_pr", ""):
        output["closing_pr"] = result["closing_pr"]
    reason = result.get("github_issue_close_reason", "")
    if reason and reason != row.get("github_issue_close_reason", ""):
        output["github_issue_close_reason"] = reason
    flags = []
    if output:
        was = row.get("github_issue_state") or "(unset)"
        pr_note = f", closing PR {result['closing_pr']}" if output.get("closing_pr") else ""
        why = f" ({reason})" if reason else ""
        flags.append(f"GitHub issue state was out of date: {ticket} was {was!r}, is {result.get('github_issue_state')!r}{why}{pr_note}")
    return {"output": output, "flags": flags}


def run(ids: list[str] | None = None, data_dir: Path = Path("data"),
        decisions_path: Path | None = None, cap: Cap | None = None) -> dict[str, dict]:
    """Sync every population with CAP ids and every work item (or only the
    populations / work items named in ids), writing refreshes as it goes.
    Results are keyed by population id."""
    decisions_path = decisions_path or data_dir / "decisions.jsonl"
    today = date.today().isoformat()
    pops = records.load_all("population", data_dir)
    items = records.load_all("work_item", data_dir)
    by_pop: dict[str, list[str]] = {}
    for wid, item in items.items():
        by_pop.setdefault(item["population_id"], []).append(wid)
    wanted = set(ids or [])
    targets = [pid for pid in sorted(pops)
               if not wanted or pid in wanted or wanted & set(by_pop.get(pid, []))]

    cap = cap or Cap(load_resolver())
    results = {}
    for pid in targets:
        pop = pops[pid]
        has_ids = any(lb.get("label_id") and lb.get("dataset_id") for lb in pop.get("labels", []))
        item_ids = [w for w in by_pop.get(pid, []) if not wanted or w in wanted or pid in wanted]
        if not has_ids and not item_ids:
            continue
        print(pid, file=sys.stderr)
        result = {"refresh": [], "proposals": [], "flags": []}
        labels = pop.get("labels", [])
        if has_ids:
            synced = sync_population(cap, pop)
            result["refresh"] += [f"{pid}: {c}" for c in synced["changes"]]
            result["flags"] += synced["flags"]
            # Recorded on every check, not just one that changed something --
            # it answers "when was this last looked at", which silence can't.
            new_pop = {**synced["population"], "last_synced": today}
            problems = records.validate("population", new_pop)
            if problems:
                result["flags"].append(f"{pid}: refresh rejected by validation: {'; '.join(problems)}")
            else:
                records.write("population", new_pop, data_dir, overwrite=True)
                labels = new_pop["labels"]
        for wid in item_ids:
            row = findings_store.get_row(wid, data_dir, decisions_path)
            checked = check_work_item(row, labels)
            result["proposals"] += checked["proposals"]
            result["flags"] += [f"{wid}: {f}" for f in checked["flags"]]
            gh = sync_github_issue(row)
            result["flags"] += [f"{wid}: {f}" for f in gh["flags"]]
            update = {"last_synced": today}
            if gh["output"]:
                update["new_term_request"] = gh["output"]
                result["refresh"].append(f"{wid}: new_term_request {gh['output']}")
            problems = records.update("work_item", wid, data_dir, **update)
            if problems:
                result["flags"].append(f"{wid}: refresh rejected by validation: {'; '.join(problems)}")
        results[pid] = result
    return results


def write_proposals(results: dict[str, dict], out_dir: Path = Path("reports/cap_sync")) -> Path:
    """Add this run's proposals to the day's file. A second sync the same day
    (say of one row) must not wipe the earlier ones before anyone reviews
    them: a proposal for the same row and action replaces the older one."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{date.today().isoformat()}_proposals.jsonl"
    merged: dict[tuple[str, str], dict] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            if line.strip():
                p = json.loads(line)
                merged[(p["row_id"], p["action"])] = p
    for r in results.values():
        for p in r["proposals"]:
            merged[(p["row_id"], p["action"])] = p
    path.write_text("".join(json.dumps(p) + "\n" for p in merged.values()))
    return path


def render_report(results: dict[str, dict]) -> str:
    # last_synced is written on every check, so it alone doesn't count as a
    # refresh -- this is "did we learn something new", not "did we look".
    refreshed = [rid for rid, r in results.items() if r["refresh"]]
    proposed = [rid for rid, r in results.items() if r["proposals"]]
    flagged = [rid for rid, r in results.items() if r["flags"]]
    lines = [
        f"# CAP sync, {date.today().isoformat()}", "",
        f"- {len(results)} populations checked",
        f"- {len(refreshed)} refreshed (cached facts updated automatically)",
        f"- {len(proposed)} with a proposed decision -- see the day's proposals file, `just review-proposals`",
        f"- {len(flagged)} flagged for a human", "",
    ]
    if refreshed:
        lines.append("## Refreshed from CAP and GitHub")
        lines += [f"- {c}" for rid in refreshed for c in results[rid]["refresh"]]
        lines.append("")
    if proposed:
        lines.append("## Proposed decisions")
        for rid in proposed:
            for p in results[rid]["proposals"]:
                lines.append(f"- `{rid}`: {p['action']} -- {p['reason']}")
        lines.append("")
    if flagged:
        lines.append("## Flagged")
        for rid in flagged:
            lines.append(f"**{rid}**")
            lines += [f"- {f}" for f in results[rid]["flags"]]
        lines.append("")
    return "\n".join(lines)
