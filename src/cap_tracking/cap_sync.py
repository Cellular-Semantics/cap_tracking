"""Compare data/findings/*.yaml against what CAP and GitHub show right now.

For every finding with at least one resolved cap_link (project_id and
dataset_id present), checks:
  1. whether the linked dataset is still the current published version
     (cap-current-dataset's resolver);
  2. what CL term CAP has on the label now;
  3. what community feedback is on the label (cap-client `cap feedback --full`).

Adapted from the read-only scan prototype on the 9-automated-review branch
(kept there, untouched; this reuses its logic, not its code, per the stashed
scan.py read via `git show`), now built on cap_links being already
structured -- no more regex-parsing cap_url/dataset_ids strings.

Splits what it finds into three things:
  - refresh: facts unambiguous enough to write straight to a finding's cache
    (refresh_finding()) -- a label's fresh feedback, a superseded link's
    current dataset/label id, current_cl_id/term when every cap_link agrees.
    No human needed.
  - proposals: candidate decisions, written to
    reports/cap_sync/{date}_proposals.jsonl, *not* appended to
    decisions.jsonl -- a person accepts them with `review-proposals`.
  - flags: plain strings for a human to read; nothing is done with these
    automatically.

Read-only otherwise: never writes decisions.jsonl directly, never edits CAP.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import time
from datetime import date
from pathlib import Path

from cap_tracking import decisions, findings, findings_store, gh_sync
from cap_tracking.schema import CAP_ROUTES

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


def check_link(cap: Cap, link: dict) -> dict:
    """A cap_links entry, enriched with what CAP currently shows. Never
    mutates the input; 'link' key holds the original for comparison."""
    res = {"link": link, "link_status": "unresolved"}
    if not link.get("project_id") or not link.get("dataset_id"):
        res["note"] = "no project/dataset id recorded -- needs a CAP lookup first"
        return res

    r = cap.resolve(link["project_id"], link["dataset_id"])
    res["link_status"] = r["status"]
    if r["status"] == "error":
        res["note"] = r["note"]
        return res

    project = link["project_id"] or r.get("input_project")
    snap = cap.snapshot(link["dataset_id"])
    hit = find_label(snap, link.get("label_id"), link.get("label_name"), link.get("labelset_name") or None)
    if not hit:
        res["note"] = (f"label {link['label_id']} not in dataset" if link.get("label_id")
                        else f"no single cell-label named {link.get('label_name')!r} in dataset")
        return res

    ls, name, lab = hit
    fb_entries, fb_error = feedback_for(cap, project, link["dataset_id"], lab["id"])
    res.update(label_id=str(lab["id"]), label_name=name, labelset_name=ls,
                cap_term=lab.get("ontology_term_id"), feedback=fb_entries, feedback_error=fb_error)

    if r["status"] == "superseded":
        cur = cap.snapshot(r["current_dataset"])
        chit = find_label(cur, name=name, labelset=ls)
        res["current"] = {"project_id": r["current_project"], "dataset_id": r["current_dataset"]}
        if chit:
            _, _, clab = chit
            res["current"]["label_id"] = str(clab["id"])
        else:
            res["current"]["note"] = f"no label named {name!r} in labelset {ls!r} of the current dataset"
    elif r["status"] == "needs_choice":
        res["note"] = "dataset not listed and no same-title copy; see cap-current-dataset"
    return res


def sync_finding(cap: Cap, row_id: str, findings_dir: Path = Path("data/findings"),
                  decisions_path: Path = Path("data/decisions.jsonl")) -> dict:
    """Check one finding against CAP. Returns {"refresh": {...}, "proposals": [...], "flags": [...]}."""
    f = findings.parse(findings.finding_path(row_id, findings_dir).read_text())
    row = findings_store.get_row(row_id, findings_dir, decisions_path)
    links = f.fields.get("cap_links", [])
    proposed = row.get("proposed_cl_id", "")

    checked = [check_link(cap, link) for link in links if link.get("project_id") and link.get("dataset_id")]
    flags: list[str] = []
    proposals: list[dict] = []
    new_links = list(links)  # rebuilt below where a link's cap_link index is known

    for i, link in enumerate(links):
        if not (link.get("project_id") and link.get("dataset_id")):
            continue
        c = next(x for x in checked if x["link"] is link)
        if c["link_status"] == "error":
            flags.append(f"{link.get('label_name')}: {c['note']}")
            continue
        if c["link_status"] in ("needs_choice", "not_found"):
            flags.append(f"{link.get('label_name')} (dataset {link['dataset_id']}): {c['link_status']} -- {c.get('note', '')}".strip())
            continue
        if c.get("note"):
            flags.append(f"{link.get('label_name')}: {c['note']}")
            continue

        updated = dict(link)
        if c.get("feedback_error"):
            flags.append(f"{link.get('label_name')}: feedback read failed: {c['feedback_error']}")
        elif c.get("feedback") != link.get("feedback", []):
            updated["feedback"] = c["feedback"]

        if c["link_status"] == "superseded":
            cur = c["current"]
            if cur.get("label_id"):
                flags.append(f"{link.get('label_name')}: dataset {link['dataset_id']} is out of date -> "
                            f"dataset {cur['dataset_id']} (auto-updating the link)")
                updated.update(project_id=cur["project_id"], dataset_id=cur["dataset_id"], label_id=cur["label_id"])
            else:
                flags.append(f"{link.get('label_name')}: dataset {link['dataset_id']} is out of date, but the "
                            f"current dataset ({cur['dataset_id']}) has {cur.get('note', 'no matching label')}")
        new_links[i] = updated

    refresh: dict = {}
    if new_links != links:
        refresh["cap_links"] = new_links

    # current_cl_id/current_cl_term: refresh only when every resolved link agrees.
    terms = {c["cap_term"] for c in checked if c.get("cap_term") and not c.get("note")}
    if len(terms) == 1:
        (term,) = terms
        if term != row.get("current_cl_id", ""):
            refresh["current_cl_id"] = term
    elif len(terms) > 1:
        flags.append(f"cap_links disagree on the current CL term ({', '.join(sorted(terms))}); "
                     "current_cl_id left as is")

    # Has the proposed term landed, on every resolved link?
    if proposed and checked:
        resolved = [c for c in checked if c.get("cap_term") and not c.get("note")]
        applied = [c for c in resolved if c["cap_term"] == proposed]
        if resolved and len(applied) == len(resolved):
            if row["action_route"] in CAP_ROUTES and row["comment_status"] != "done":
                proposals.append({"row_id": row_id, "date": date.today().isoformat(), "who": "agent:cap_sync",
                                  "action": "mark_cap_done",
                                  "reason": f"CAP now maps every linked label to {proposed}"})
        elif applied:
            flags.append(f"{proposed} applied on {len(applied)} of {len(resolved)} linked label(s)")

    # Feedback proposing something else entirely, worth a look.
    for link in new_links:
        for e in link.get("feedback", []):
            if e.get("fb_to_term_ids") and proposed and proposed not in e["fb_to_term_ids"]:
                flags.append(f"{link.get('label_name')}: feedback from {e.get('fb_author') or 'someone'} "
                            f"proposes {', '.join(e['fb_to_term_ids'])}, not the current proposal ({proposed})")

    return {"refresh": refresh, "proposals": proposals, "flags": flags}


def sync_github_issue(row_id: str, findings_dir: Path = Path("data/findings"),
                       decisions_path: Path = Path("data/decisions.jsonl")) -> dict:
    """Check one finding's filed CL issue against GitHub's real state. Read-only
    (gh api graphql) -- never posts or edits anything on GitHub.

    github_issue_state/closing_pr are cache facts, same as a cap_link's
    current_cl_id -- refreshed straight away, no decision needed.
    """
    row = findings_store.get_row(row_id, findings_dir, decisions_path)
    ticket = row.get("github_ticket", "")
    if not ticket:
        return {"refresh": {}, "proposals": [], "flags": []}

    time.sleep(GH_DELAY)
    result = gh_sync.fetch_issue_state(ticket)
    if not result:
        return {"refresh": {}, "proposals": [], "flags": [f"GitHub check failed for {ticket}"]}

    refresh: dict = {}
    if result.get("github_issue_state") and result["github_issue_state"] != row.get("github_issue_state", ""):
        refresh["github_issue_state"] = result["github_issue_state"]
    if result.get("closing_pr") and result["closing_pr"] != row.get("closing_pr", ""):
        refresh["closing_pr"] = result["closing_pr"]

    flags: list[str] = []
    if refresh:
        was = row.get("github_issue_state") or "(unset)"
        now = result.get("github_issue_state")
        pr_note = f", closing PR {result['closing_pr']}" if refresh.get("closing_pr") else ""
        flags.append(f"GitHub issue state was out of date: {ticket} was cached as {was!r}, is actually {now!r}{pr_note}")

    return {"refresh": refresh, "proposals": [], "flags": flags}


def run(row_ids: list[str] | None = None, findings_dir: Path = Path("data/findings"),
        decisions_path: Path = Path("data/decisions.jsonl")) -> dict[str, dict]:
    """Sync every resolvable finding (or just row_ids), applying refreshes as it goes.

    Checks CAP (for findings with a resolved cap_link) and, separately,
    GitHub's real issue state (for findings with a github_ticket) -- a
    finding can need either, both, or neither.
    """
    cap = Cap(load_resolver())
    all_ids = row_ids or sorted(findings.find_findings(findings_dir))
    results = {}
    for row_id in all_ids:
        f = findings.parse(findings.finding_path(row_id, findings_dir).read_text())
        has_cap_links = any(l.get("project_id") and l.get("dataset_id") for l in f.fields.get("cap_links", []))
        # Cheap check via the decision log directly (not get_row(), which
        # validates the whole finding and would raise on a malformed one
        # we'd otherwise just skip).
        decs = decisions.for_row(row_id, decisions_path)
        has_ticket = any(d.action == "file_ntr" and d.get("issue_url") for d in decs)
        if not has_cap_links and not has_ticket:
            continue
        print(row_id, file=sys.stderr)

        result = {"refresh": {}, "proposals": [], "flags": []}
        if has_cap_links:
            cap_result = sync_finding(cap, row_id, findings_dir, decisions_path)
            result["refresh"].update(cap_result["refresh"])
            result["proposals"] += cap_result["proposals"]
            result["flags"] += cap_result["flags"]
        if has_ticket:
            gh_result = sync_github_issue(row_id, findings_dir, decisions_path)
            result["refresh"].update(gh_result["refresh"])
            result["proposals"] += gh_result["proposals"]
            result["flags"] += gh_result["flags"]

        # Recorded on every check, not just one that changed something --
        # it answers "when was this last looked at", which silence can't.
        result["refresh"]["last_synced"] = date.today().isoformat()
        problems = findings_store.refresh_finding(row_id, findings_dir, **result["refresh"])
        if problems:
            result["flags"].append(f"refresh rejected by validation: {'; '.join(problems)}")
        results[row_id] = result
    return results


def write_proposals(results: dict[str, dict], out_dir: Path = Path("reports/cap_sync")) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{date.today().isoformat()}_proposals.jsonl"
    all_proposals = [p for r in results.values() for p in r["proposals"]]
    with path.open("w") as fh:
        for p in all_proposals:
            fh.write(json.dumps(p) + "\n")
    return path


def render_report(results: dict[str, dict]) -> str:
    # last_synced is written on every check, so it alone doesn't count as a
    # refresh -- this is "did we learn something new", not "did we look".
    refreshed = [rid for rid, r in results.items() if r["refresh"].keys() - {"last_synced"}]
    proposed = [rid for rid, r in results.items() if r["proposals"]]
    flagged = [rid for rid, r in results.items() if r["flags"]]
    lines = [
        f"# CAP sync, {date.today().isoformat()}", "",
        f"- {len(results)} findings checked",
        f"- {len(refreshed)} refreshed (cached facts updated automatically)",
        f"- {len(proposed)} with a proposed decision -- see the day's proposals file, `just review-proposals`",
        f"- {len(flagged)} flagged for a human", "",
    ]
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
