"""Builds the same 'whose turn is it' work queue as the Artifact dashboard,
straight from the real cap_tracking store. No network calls, no writes."""

import re
from collections import Counter, defaultdict
from pathlib import Path

from cap_tracking import decisions as dec_mod
from cap_tracking import evidence
from cap_tracking import findings_store
from cap_tracking import coverage, ranking, records, verify
from cap_tracking.generated import vocab
from cap_tracking.schema import CAP_ROUTES, GITHUB_ROUTES, ntr_rejected

REPO = Path(__file__).resolve().parent.parent
LAST_SYNC_DATE = "2026-11-27"
# From the schemas (generated/vocab.py), never retyped here.
ACTIONABLE_FB = set(vocab.ACTIONABLE_FEEDBACK)
COMPARABLE = set(vocab.MAPPING_CHECK_CLASS)

# Feedback from someone we can't identify as one of these needs a team
# curator's own review before it's trusted -- it never silently lets a
# finding stay marked Done.
TEAM_NAMES = tuple(name.lower() for name in vocab.TEAM_MEMBER)  # from decision.yaml


def ntr_stage(r: dict) -> str:
    """Which bar of the NTR funnel a row sits in. get_row folds the issue's
    state into the status: "filed" is an open issue, "done" one closed as
    completed. One CL closed without adding the term is its own bar."""
    if ntr_rejected(r):
        return "filed_rejected"
    if r["github_issue_status"] == "done":
        return "filed_closed"
    if r["github_issue_status"] == "filed":
        return "filed_open"
    if r["github_issue_status"] == "drafted":
        return "drafted"
    return "not_started"


def waiting_on_cl(r: dict) -> bool:
    """A filed CL request that isn't closed yet: nothing to do until the CL
    maintainers act. The issue's GitHub state is cached by the daily sync, so
    a request filed since the last sync has no state yet; that is still
    waiting, not a request to draft."""
    return (r["action_route"] in GITHUB_ROUTES and r["github_issue_status"] == "filed"
            and r.get("github_issue_state", "") in ("open", ""))


def needs_feedback_confirmation(r: dict, has_feedback: bool) -> bool:
    """CAP feedback found by the sync that the tracker doesn't record yet,
    on a work item that has a CAP step. Feedback is cached on the population,
    so a new-term item sharing a label with a mapping fix sees the same
    feedback; it has no CAP step to confirm, so it isn't asked."""
    return has_feedback and r["action_route"] in CAP_ROUTES and r["feedback_filed"] != "yes"


def decisions_by_row(decisions_all: list, continued: dict[str, list[str]]) -> dict[str, list[dict]]:
    """Each work item's decisions, its own and those of the old rows it
    continues, in the log's order. "Latest" has to mean latest in the log:
    grouping by row id first put a migration backfill on the old row after
    a person's later decision on the new one."""
    out = {}
    for rid, ids in continued.items():
        wanted = set(ids)
        out[rid] = [d.fields for d in decisions_all if d.row_id in wanted]
    return out


def is_team_member(author):
    if not author:
        return False
    a = author.strip().lower()
    return any(a == name or a.startswith(name + " ") for name in TEAM_NAMES)


def verdict_summary(text: str) -> dict | None:
    """The dossier's latest verdict (dossiers grow; the last one is current)."""
    parsed = evidence.parse_dossier(text).verdicts
    if not parsed:
        return None
    v = parsed[-1]
    return {"class": v.get("class").strip(), "headline": v.get("verdict").split(";")[0].strip(),
            "confidence": v.get("confidence").strip()}


def _dossier_verdicts():
    out = {}
    for p in (REPO / "reports").glob("*/evidence/*.md"):
        summary = verdict_summary(p.read_text())
        if summary:
            out[p.stem] = {**summary, "path": str(p.relative_to(REPO))}
    return out


def _issue_tags(route):
    """One tag per real thing this route involves -- never the same kind
    twice, and CAP/CL are always exactly "CAP"/"CL" so they read as one
    consistent, colour-coded pair rather than route-specific phrasing."""
    return {
        "cap_comment": [("CAP", "cap")],
        "github_issue": [("CL", "cl")],
        "both": [("CAP", "cap"), ("CL", "cl")],
        "blocked": [("Blocked", "blocked")],
        "awaiting_release": [("CL release", "release")],
        "skip": [("Skip", "skip")],
    }.get(route, [])


# Slowest first: the stage a cell set shows when its work items differ.
CELLSET_STAGE_RANK = {"blocked": 0, "found": 1, "investigated": 2, "fix_filed": 3, "fix_landed": 4,
                      "no_change_needed": 5}


def cellset_stages(row_ids, rows, stage_by_row, data_dir: Path = records.DATA) -> dict:
    """(atlas name, labelset, label name) -> the stage of its slowest work item.

    A work item covers every label of its population (a bundle covers
    several). One with no labels on record counts as one cell set of its own.
    """
    pops = records.load_all("population", data_dir)
    items = records.load_all("work_item", data_dir)
    out: dict[tuple, str] = {}
    for rid in row_ids:
        pop = pops.get(items.get(rid, {}).get("population_id"), {})
        atlas = rows[rid]["atlas"]
        keys = {(atlas, lb.get("labelset_name", ""), lb.get("label_name", "")) for lb in pop.get("labels", [])}
        for key in keys or {(atlas, "", rid)}:
            stage = stage_by_row[rid]
            if key not in out or CELLSET_STAGE_RANK[stage] < CELLSET_STAGE_RANK[out[key]]:
                out[key] = stage
    return out


def build():
    # One row per work item (data/work_items/), joined by findings_store.
    data_dir = REPO / "data"
    row_ids = findings_store.known_ids(data_dir)
    rows = {r: findings_store.get_row(r, data_dir, data_dir / "decisions.jsonl", REPO / "reports") for r in row_ids}
    raw = {r: {"cap_links": findings_store.cap_links(r, data_dir)} for r in row_ids}
    # A work item's decisions and dossier include those of any old rows it continues.
    continued = {r: findings_store.continued_ids(r, data_dir) for r in row_ids}
    decisions_all = dec_mod.read_all(data_dir / "decisions.jsonl")
    by_row = decisions_by_row(decisions_all, continued)
    dossiers = _dossier_verdicts()
    # The work item's own dossier first, then those of the rows it continues.
    dossier_verdict = {r: next(dossiers[i] for i in continued[r] if i in dossiers)
                       for r in row_ids if any(i in dossiers for i in continued[r])}

    # The to-do ranking (ranking.py): focus areas, organoid atlases, and the
    # is_a ancestors of each CL term (only needed when a CL term is in focus;
    # cached by verify.Ols, so only the first load waits on OLS4).
    focus = ranking.Focus.load(data_dir)
    organoids = ranking.organoid_atlases(data_dir)
    ancestors = verify.Ols().ancestors(ranking.terms_to_look_up(list(rows.values()))) if focus.terms else {}
    ranks = {rid: ranking.rank(rows[rid], focus, ancestors, organoids) for rid in row_ids}

    needs_you, waiting, done, agent_next = [], [], [], []
    seen = set()

    def add(bucket, rid, group, desc, reason, source):
        seen.add(rid)
        r = rows[rid]
        # Ranking (tier, priority, focus, effort, age) is ranking.rank's, above.
        bucket.append({
            "row_id": rid, "label": r["label"], "atlas": r["atlas"], "route": r["action_route"],
            "group": group, "group_desc": desc, "reason": reason, "source": source,
            "issue_tags": _issue_tags(r["action_route"]),
            "dossier": rid in dossier_verdict,
            "has_proposed": bool(r["proposed_cl_id"]),
            "ranked": ranks[rid].ranked,
            "rank_key": ranks[rid].key,
            "rank_reason": ranks[rid].reason,
            "assignee": r.get("assigned_to", ""),
            "assigned_since": r.get("assigned_since", ""),
        })

    def latest_mapping_who(rid):
        """Who most recently decided this row's mapping (accept_proposal/
        override/reject_proposal), or None if nobody real has yet --
        "migration" is a backfilled guess, not a decision anyone made."""
        mapping_decs = [d for d in by_row.get(rid, []) if d.get("action") in ("accept_proposal", "override", "reject_proposal")]
        return mapping_decs[-1].get("who") if mapping_decs else None

    for rid, dv in dossier_verdict.items():
        if rid not in rows:
            continue
        tracker_classes = rows[rid]["class"].split("; ") if rows[rid]["class"] else []
        comparable_tracker = [c for c in tracker_classes if c in COMPARABLE]
        disagrees = dv["class"] in COMPARABLE and comparable_tracker and dv["class"] not in comparable_tracker
        # A decision someone actually made (not a migration backfill) IS the
        # resolution -- it doesn't matter whether it agrees with the dossier
        # or keeps the tracker's own answer, either way a person has decided.
        if disagrees and latest_mapping_who(rid) in (None, "migration"):
            add(needs_you, rid, "Decide: check disagrees with tracker",
                "The mapping check reached a different answer from the sheet. Read the dossier, then accept or override it, with a reason.",
                f"Mapping check says {dv['class']} ({dv['confidence']} confidence); tracker says {rows[rid]['class']}",
                "from dossier")

    for rid in row_ids:
        if rid in seen:
            continue
        if rows[rid]["action_route"] == "blocked":
            r = rows[rid]
            why = r["evidence"].strip() if r["evidence"] else "no evidence recorded -- needs investigation first"
            add(needs_you, rid, "Decide: route is blocked",
                "This row is marked blocked. Decide what unblocks it, or confirm it should stay that way.",
                f"{r['class'] or 'unresolved'} -- {why}", "from tracker")

    # Not blocked: our part is done or ready, and the next step needs a CL
    # term that isn't in a CL release yet. The weekly CL scan says when it is.
    for rid in row_ids:
        if rid in seen or rows[rid]["action_route"] != "awaiting_release":
            continue
        routes = [d for d in by_row.get(rid, []) if d.get("action") == "set_route"]
        why = routes[-1].get("reason", "") if routes else ""
        add(waiting, rid, "Waiting: CL term not yet released",
            "Nothing to do until the term is in a CL release and OLS4. The weekly CL scan lists it "
            "when it is; then set the route back and file the CAP edit.",
            f"Waiting for {rows[rid]['waiting_for'] or '?'}" + (f" -- {why}" if why else ""), "from tracker")

    for rid in row_ids:
        r = rows[rid]
        if rid in seen or r["action_route"] not in GITHUB_ROUTES or not ntr_rejected(r):
            continue
        how = "as not planned" if r["github_issue_close_reason"] == "not_planned" else "as a duplicate"
        add(needs_you, rid, "Decide: CL closed the request without adding the term",
            "Read why on the CL issue, then decide: revise and refile, follow another issue, "
            "change the proposed term, or skip it, with a reason.",
            f"{r['github_ticket']} closed {how}", "from GitHub")

    def actionable_feedback(rid):
        return [fb for cl in raw[rid].get("cap_links", [])
                for fb in (cl.get("feedback") or [])
                if fb.get("fb_type") in ACTIONABLE_FB]

    def newest_actionable_feedback(rid):
        entries = actionable_feedback(rid)
        return max(entries, key=lambda fb: fb.get("fb_date", ""), default=None)

    # Feedback from outside the team (Courtney, Maria, David, Ugur) -- or
    # with no author at all -- always needs a team curator's own review
    # before it's trusted. This runs before the Done check specifically so
    # it can't be marked complete off the back of unreviewed outside
    # feedback; it isn't just a note on an already-Done card like team
    # feedback is.
    for rid in row_ids:
        if rid in seen:
            continue
        fb = newest_actionable_feedback(rid)
        if fb and rows[rid]["feedback_filed"] != "yes" and not is_team_member(fb.get("fb_author")):
            author = fb.get("fb_author") or "an unidentified CAP user"
            add(needs_you, rid, "Decide: feedback from outside the team",
                "This feedback isn't from a recognized team member (Courtney, Maria, David, Ugur). "
                "A team curator needs to review it directly before trusting it or marking this complete.",
                f"Feedback from {author} ({fb['fb_date']}); not yet reviewed by the team",
                "from CAP sync")

    # Done means our side of the work is actually finished: the CAP edit is
    # posted (comment_status == "done"), and/or the CL issue is actually
    # closed/merged (github_issue_status == "done" -- NOT "filed", which
    # just means open and awaiting the CL maintainers; status.classify()'s
    # own _github_complete() predates this "done" value and checks for
    # "filed", so it isn't reused here). Posting it is OUR job; nothing
    # downstream (CL merging it, CAP showing community feedback afterwards)
    # un-does that -- it stays Done, with any such follow-up noted, not
    # excluded.
    for rid in row_ids:
        if rid in seen:
            continue
        r = rows[rid]
        route = r["action_route"]
        cap_part_done = r["comment_status"] == "done"
        issue_part_done = r["github_issue_status"] == "done"
        is_done = (
            (route == "cap_comment" and cap_part_done)
            or (route == "github_issue" and issue_part_done)
            or (route == "both" and cap_part_done and issue_part_done)
            or (route == "skip")
        )
        if is_done:
            if route == "skip":
                reason = "Route is skip -- no action needed."
            else:
                parts = []
                if route in CAP_ROUTES and cap_part_done:
                    parts.append("Feedback sent on CAP.")
                if route in GITHUB_ROUTES and issue_part_done:
                    parts.append("CL NTR completed and merged.")
                reason = " ".join(parts)
            # Any feedback reaching here is necessarily from a team member --
            # outside-the-team feedback was already claimed above and never
            # gets this far, so it can't ride along as a mere footnote. Kept
            # short here (who/how-many only) since the detail dialog already
            # breaks every entry out, with its own agreement/conflict read.
            fb = newest_actionable_feedback(rid)
            team_authors = sorted({a for a in (fb.get("fb_author") for fb in actionable_feedback(rid))
                                    if is_team_member(a)})
            if len(team_authors) > 1:
                reason += " Feedback from multiple users, not yet reviewed, see details for further information."
            elif fb and r["feedback_filed"] != "yes":
                author = fb.get("fb_author") or "Unknown"
                reason += f" Feedback from {author}, not yet reviewed, see details for further information."
            add(done, rid, "Done", "Applied, closed, or marked skip.", reason, "from tracker")

    for rid in row_ids:
        if rid in seen:
            continue
        fb = newest_actionable_feedback(rid)
        if needs_feedback_confirmation(rows[rid], bool(fb)):
            author = fb.get("fb_author") or "Unknown"
            add(needs_you, rid, "Confirm: feedback found on CAP",
                "The CAP sync found feedback we filed that the sheet does not record. Accept the update as a batch.",
                f"Sync found feedback from {author} ({fb['fb_date']}); tracker still says not filed",
                "from CAP sync")

    for rid in row_ids:
        if rid in seen:
            continue
        r = rows[rid]
        if waiting_on_cl(r):
            state = (f"Issue open: {r['github_ticket']}" if r.get("github_issue_state") == "open"
                     else f"Issue filed: {r['github_ticket']} (state not synced yet)")
            add(waiting, rid, "Waiting: CL issue open, not yet merged",
                "Filed. Nothing to do until the CL maintainers act, beyond an occasional check.",
                state, "from GitHub")

    def mapping_note(r):
        if r["proposed_cl_id"]:
            return f" Change from {r['current_cl_term'] or '(unmapped)'} ({r['current_cl_id'] or '?'}) to {r['proposed_cl_term']} ({r['proposed_cl_id']})."
        return " No proposed mapping recorded yet -- needs a decision first."

    # Exactly two subheadings, by what kind of draft it is (CAP comment or
    # CL NTR) -- not by the fine-grained step (draft vs. review-a-draft),
    # which used to fragment one real task into near-duplicate headers. A
    # "both" row with neither half done genuinely needs both, so it can
    # appear once under each subheading rather than only the first checked.
    for rid in row_ids:
        if rid in seen:
            continue
        r = rows[rid]
        route = r["action_route"]
        cap_part_done = r["comment_status"] == "done"
        issue_part_done = r["github_issue_status"] == "done"
        needs_cap = route in CAP_ROUTES and not cap_part_done
        needs_ntr = route in GITHUB_ROUTES and r["github_issue_status"] in ("not_started", "drafted")

        if needs_cap:
            if route == "both" and issue_part_done:
                reason = (f"CL term already done ({r['proposed_cl_term']}, {r['proposed_cl_id']}) -- "
                          f"now post the matching CAP edit.{mapping_note(r)}")
            else:
                reason = f"Draft the CAP edit note.{mapping_note(r)}"
            add(agent_next, rid, "CAP comments",
                "An agent can prepare the CAP edit note; a person reviews it before posting.",
                reason, "from tracker")

        if needs_ntr:
            verb = "Draft the NTR" if r["github_issue_status"] == "not_started" else "Review the draft NTR"
            if route == "both" and cap_part_done:
                reason = (f"{verb}: CAP edit already done -- the CL new-term request for {r['label']} still needs filing."
                          + (f" Proposed: {r['proposed_cl_term']} ({r['proposed_cl_id']})." if r["proposed_cl_id"] else ""))
            else:
                reason = (f"{verb} for {r['label']}."
                          + (f" Proposed: {r['proposed_cl_term']} ({r['proposed_cl_id']})." if r["proposed_cl_id"] else " No proposed term yet."))
            add(agent_next, rid, "CL NTRs",
                "An agent can prepare the NTR; a person reviews it before filing.",
                reason, "from tracker")

        if not needs_cap and not needs_ntr:
            add(agent_next, rid, "Review next step",
                "An agent can prepare this; a person reviews the result before it goes out.",
                f"Route: {route}, class: {r['class'] or '(none)'}", "from tracker")

    def group_order(bucket):
        seen_g, by_group = [], defaultdict(list)
        for item in bucket:
            if item["group"] not in by_group:
                seen_g.append((item["group"], item["group_desc"]))
            by_group[item["group"]].append(item)
        return [{"title": g, "desc": desc, "items": by_group[g]} for g, desc in seen_g]

    queue = {
        "needs_you": group_order(needs_you),
        "waiting": group_order(waiting),
        "agent_next": group_order(agent_next),
        "done": group_order(done),
    }
    counts = {k: sum(len(g["items"]) for g in v) for k, v in queue.items()}

    # Per-atlas progress, by what's actually true of each finding right now --
    # not the queue categorisation above. Each finding is one CAP label that
    # needs a better CL mapping or a new CL term:
    #   blocked           -- route == blocked
    #   (route awaiting_release counts as fix_filed: our part is done, and
    #   the wait is on a CL release, not on us)
    #   no_change_needed  -- route == skip (decided no change was needed)
    #   fix_landed        -- the fix is actually live: CAP's current mapping
    #                        matches what we decided (cap_comment/both), or
    #                        the CL issue is merged (github_issue/both)
    #   fix_filed         -- submitted (comment marked done, or issue filed)
    #                        but not yet confirmed landed -- "we did our part"
    #                        is not the same claim as "CAP/CL actually shows it"
    #   investigated      -- a proposed mapping/term exists, nothing filed yet
    #   found             -- nothing beyond the finding existing
    STAGE_ORDER = ["fix_landed", "fix_filed", "no_change_needed", "investigated", "found", "blocked"]
    ADDRESSED_STAGES = {"fix_landed", "fix_filed", "no_change_needed"}
    STAGE_RANK = {"found": 0, "investigated": 1, "fix_filed": 2, "fix_landed": 3}

    def has_proposal(r):
        return bool(r["proposed_cl_id"] or r["proposed_cl_term"])

    def cap_sub_stage(r):
        if r["action_route"] not in CAP_ROUTES:
            return None
        if r["comment_status"] == "done":
            if r["proposed_cl_id"] and r["current_cl_id"] == r["proposed_cl_id"]:
                return "fix_landed"
            return "fix_filed"
        return "investigated" if has_proposal(r) else "found"

    def ntr_sub_stage(r):
        if r["action_route"] not in GITHUB_ROUTES:
            return None
        if r["github_issue_status"] == "done":
            return "fix_landed"
        if r["github_issue_status"] == "filed":
            return "fix_filed"
        return "investigated" if has_proposal(r) else "found"

    def overall_stage(rid):
        r = rows[rid]
        route = r["action_route"]
        if route == "blocked":
            return "blocked"
        if route == "awaiting_release":
            return "fix_filed"
        if route == "skip":
            return "no_change_needed"
        subs = [s for s in (cap_sub_stage(r), ntr_sub_stage(r)) if s]
        # A "both" row is only as far along as its slower half.
        return min(subs, key=lambda s: STAGE_RANK[s]) if subs else "found"

    stage_by_row = {rid: overall_stage(rid) for rid in row_ids}

    # Progress is counted per cell set (one CAP label per atlas, by labelset
    # and label name), like the coverage table above it, not per work item:
    # one cell set can have two work items (a CAP edit and a new-term
    # request). A cell set is only as far along as its slowest work item.
    stage_by_cellset = cellset_stages(row_ids, rows, stage_by_row)
    progress_by_atlas = {}
    for (atlas, *_), stage in stage_by_cellset.items():
        bucket = progress_by_atlas.setdefault(atlas, {s: 0 for s in STAGE_ORDER})
        bucket[stage] += 1

    addressed_count = sum(1 for s in stage_by_cellset.values() if s in ADDRESSED_STAGES)
    ntr_merged_count = sum(1 for rid in row_ids if rows[rid]["action_route"] in GITHUB_ROUTES
                            and rows[rid]["github_issue_status"] == "done")
    atlases_started = sum(1 for atlas, counts_ in progress_by_atlas.items()
                           if sum(counts_[s] for s in STAGE_ORDER if s != "found") > 0)

    progress_overview = {
        "total_findings": len(row_ids),
        "total_cell_sets": len(stage_by_cellset),
        "total_atlases": len(progress_by_atlas),
        "addressed_count": addressed_count,
        "addressed_pct": round(100 * addressed_count / len(stage_by_cellset)) if stage_by_cellset else 0,
        "ntr_merged_count": ntr_merged_count,
        "atlases_started": atlases_started,
    }

    route_counts = Counter(rows[r]["action_route"] or "(none)" for r in row_ids)
    atlas_counts = Counter(rows[r]["atlas"] for r in row_ids)
    class_counts = Counter()
    for r in row_ids:
        for c in (rows[r]["class"].split("; ") if rows[r]["class"] else []):
            if c:
                class_counts[c] += 1
    ntr_rows = [r for r in row_ids if rows[r]["action_route"] in GITHUB_ROUTES]

    ntr_funnel = Counter(ntr_stage(rows[r]) for r in ntr_rows)

    feedback_by_row = {}
    cap_links_by_row = {}
    for rid in row_ids:
        entries = []
        links = []
        for cl in raw[rid].get("cap_links", []):
            for fb in (cl.get("feedback") or []):
                entries.append({**fb, "project_id": cl.get("project_id", ""), "dataset_id": cl.get("dataset_id", "")})
            links.append({
                "label_name": cl.get("label_name", ""),
                "project_id": cl.get("project_id", ""),
                "dataset_id": cl.get("dataset_id", ""),
                "label_id": cl.get("label_id", ""),
                "markers": cl.get("markers", ""),
                "canonical_markers": cl.get("canonical_markers", ""),
                "rationale": cl.get("rationale", ""),
                "ontology_assessment": cl.get("ontology_assessment", ""),
            })
        if entries:
            entries.sort(key=lambda fb: fb.get("fb_date", ""), reverse=True)
            feedback_by_row[rid] = entries
        if links:
            cap_links_by_row[rid] = links

    return {
        "rows": rows,
        "decisions": by_row,
        "feedback_by_row": feedback_by_row,
        "cap_links_by_row": cap_links_by_row,
        "queue": queue,
        "counts": counts,
        "route_counts": dict(route_counts),
        "atlas_counts": dict(sorted(atlas_counts.items(), key=lambda kv: -kv[1])),
        "class_counts": dict(class_counts.most_common()),
        "ntr_funnel": dict(ntr_funnel),
        "ntr_total": len(ntr_rows),
        "total": len(row_ids),
        "last_sync_date": LAST_SYNC_DATE,
        "progress_by_atlas": progress_by_atlas,
        "progress_overview": progress_overview,
        "stage_order": STAGE_ORDER,
        "addressed_stages": ADDRESSED_STAGES,
        "coverage": coverage_view(),
    }


def coverage_view(data_dir: Path = records.DATA) -> dict:
    """CL coverage of the HCA atlases on CAP (data/coverage/), for the Progress tab.

    Counts are worked out live, so a work item proposing a term counts as
    proposed straight away; the trend comes from the saved snapshots.
    """
    covs = records.load_all("coverage", data_dir)
    if not covs:
        return {}
    atlases = records.load_all("atlas", data_dir)
    props = coverage.proposals(data_dir)
    keys = coverage.tracked(data_dir)
    per_atlas = []
    judged_by = Counter()
    for aid, cov in covs.items():
        a = atlases.get(aid, {})
        per_atlas.append({**coverage.count(cov, props), "with_work_item": coverage.with_work_item(cov, keys),
                          "name": records.ATLAS_SHORT_NAMES.get(aid, a.get("atlas_name", aid)),
                          "organoid": bool(a.get("organoid")), "swept_on": str(cov.get("swept_on", ""))})
        for cs in cov.get("cell_sets", []):
            if cs.get("category") and not cs.get("excluded_reason"):
                who = cs.get("judged_by", "")
                judged_by["rule" if who == "rule" else "a curator" if who.lower() in TEAM_NAMES else who or "?"] += 1
    snaps = records.load_all("coverage_snapshot", data_dir)
    trend = []
    for sid, snap in sorted(snaps.items()):
        organoid = {c["atlas_id"] for c in snap.get("atlas_counts", []) if atlases.get(c["atlas_id"], {}).get("organoid")}
        for scope, keep in (("all", lambda c: True), ("no_organoids", lambda c: c["atlas_id"] not in organoid)):
            tot = Counter()
            for c in snap.get("atlas_counts", []):
                if keep(c):
                    tot.update({k: c.get(k, 0) for k in ("cell_sets_counted", *coverage.COUNT_KEYS)})
            trend.append({"date": sid, "scope": scope, **tot})
    swept_on = max(str(c.get("swept_on", "")) for c in covs.values())
    return {"per_atlas": per_atlas, "trend": trend, "judged_by": dict(judged_by), "swept_on": swept_on,
            "baseline": baseline(snaps, swept_on), "not_on_cap": not_on_cap(data_dir)}


# An atlas not on CAP has no coverage sweep: all we know is the labels its
# curators flagged for a new CL term. Each is counted once, at the stage of
# its least advanced request. A request CL closed without adding the term
# needs work again, so it counts as not started.
NTR_PARTS = ("ntr_in_cl", "ntr_filed", "ntr_drafted", "ntr_not_started")
_NTR_PART = {"filed_closed": "ntr_in_cl", "filed_open": "ntr_filed", "drafted": "ntr_drafted",
             "not_started": "ntr_not_started", "filed_rejected": "ntr_not_started"}


def not_on_cap(data_dir: Path = records.DATA) -> list[dict]:
    """Per atlas with no CAP project: its flagged labels by new-term-request stage."""
    atlases = records.load_all("atlas", data_dir)
    off_cap = {aid for aid, a in atlases.items() if not a.get("cap_versions")}
    pops = records.load_all("population", data_dir)
    stage: dict[str, dict[str, int]] = {}   # atlas -> population -> least advanced part
    for wid, item in records.load_all("work_item", data_dir).items():
        aid = pops.get(item["population_id"], {}).get("atlas_id")
        if aid not in off_cap:
            continue
        row = findings_store.get_row(wid, data_dir, data_dir / "decisions.jsonl", REPO / "reports")
        if row["action_route"] not in GITHUB_ROUTES:
            continue
        part = NTR_PARTS.index(_NTR_PART[ntr_stage(row)])
        per = stage.setdefault(aid, {})
        per[item["population_id"]] = max(per.get(item["population_id"], 0), part)
    out = []
    for aid, per in sorted(stage.items()):
        n = Counter(NTR_PARTS[p] for p in per.values())
        out.append({"atlas_id": aid, "name": records.ATLAS_SHORT_NAMES.get(aid, atlases[aid].get("atlas_name", aid)),
                    "cell_sets_counted": len(per), **{k: n.get(k, 0) for k in NTR_PARTS}})
    return out


def baseline(snaps: dict, swept_on: str) -> dict:
    """What each atlas's change is measured from: the snapshot taken on the
    last sweep's day (or the latest one before it). Later snapshots on the
    same sweep don't move the baseline, so a row shows everything done since
    the sweep. {"date": ..., "counts": {atlas_id: AtlasCount}}, or {} if no
    snapshot is that old."""
    dates = [d for d in sorted(snaps) if str(d) <= swept_on]
    if not dates:
        return {}
    return {"date": str(dates[-1]), "counts": {c["atlas_id"]: c for c in snaps[dates[-1]].get("atlas_counts", [])}}


# Plain-English titles. A cell set is one CAP label, counted once per atlas
# however many datasets carry it.
COVERAGE_TABLE_COLUMNS = [
    "Atlas", "Cell sets", "Exact term on CAP", "Exact term proposed", "% with exact term",
    "Fix: better term in CL", "% after fixes", "Need new term", "Subcluster or state",
    "Mixed or unknown cell type", "Not checked yet", "Out of scope e.g. CxG labels", "Working item in this tracker",
]


def coverage_table(per_atlas: list[dict]) -> list[dict]:
    """The report's "Coverage by atlas" table (section 3), one row per atlas
    and an "All" row, best covered first."""
    def row(name, c):
        n = c["cell_sets_counted"]
        ep = c["exact"] + c["proposed"]
        pct = lambda x: round(100 * x / n) if n else 0  # noqa: E731
        return dict(zip(COVERAGE_TABLE_COLUMNS, [
            name, n, c["exact"], c["proposed"], pct(ep), c["better_term_exists"],
            pct(ep + c["better_term_exists"]), c["need_new_term"], c["need_new_term_state"],
            c["not_a_single_type"], c["unjudged"], c["excluded"], c.get("with_work_item", 0)]))

    rows = sorted((row(a["name"], a) for a in per_atlas), key=lambda r: (-r["% with exact term"], r["Atlas"]))
    keys = ("cell_sets_counted", *coverage.COUNT_KEYS, "with_work_item")
    total = {k: sum(a.get(k, 0) for a in per_atlas) for k in keys}
    return rows + [row("All", total)] if per_atlas else []
