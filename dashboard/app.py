"""Streamlit prototype of the CAP findings work queue -- reads the real
cap_tracking store directly (no snapshot file, no writes). One network call:
`git ls-remote` against this checkout's upstream, to warn if it's stale."""

import subprocess
import sys
from datetime import date
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent))

from queue_data import build, coverage_table, waiting_on_cl  # noqa: E402
from cap_tracking.schema import CAP_ROUTES, GITHUB_ROUTES  # noqa: E402
from cap_tracking.generated import vocab  # noqa: E402
from cap_tracking import findings_store  # noqa: E402

REPO = Path(__file__).resolve().parent.parent

st.set_page_config(page_title="CAP Findings Tracker", layout="wide")

QUAD_META = {
    "needs_you": {"label": "Needs you", "sub": "decide, post or check",
                  "desc": "Things only a person can do. Start here.", "color": "#dc3c3d"},
    "waiting": {"label": "Waiting on others", "sub": "authors or blockers",
                "desc": "Filed or raised. Nothing to do until someone else acts, beyond an occasional check.", "color": "#b5790a"},
    "agent_next": {"label": "Agent can do next", "sub": "you review the result",
                   "desc": "An agent can prepare the draft or note; a person reviews the result before it goes out.", "color": "#257de0"},
    "done": {"label": "Done", "sub": "applied or closed",
             "desc": "Applied, closed, or marked skip.", "color": "#0aac23"},
}
ROUTE_LABEL = {"cap_comment": "CAP comment", "github_issue": "GitHub issue", "both": "Both",
               "blocked": "Blocked", "awaiting_release": "Waiting for CL release", "skip": "Skip",
               "(none)": "Unset"}

# Colour-blind safe: blue = addressed (dark = furthest along), orange = not
# yet (dark = furthest from done). The same six colours, in the same order, as
# COVERAGE_PARTS below; checked with the dataviz skill's validator.
BLUE = ("#0e3d7e", "#2370cd", "#6aabf1")     # dark -> light
ORANGE = ("#f6a36a", "#d45a14", "#8a3209")   # light -> dark
STAGE_COLOR = {
    "fix_landed": BLUE[0], "fix_filed": BLUE[1], "no_change_needed": BLUE[2],
    "investigated": ORANGE[0], "found": ORANGE[1], "blocked": ORANGE[2],
}
STAGE_LABEL = {
    "fix_landed": "Fix landed", "fix_filed": "Fix filed", "no_change_needed": "No change needed",
    "investigated": "Investigated", "found": "Found", "blocked": "Blocked",
}


# (count key, label, colour). The first three are progress: one blue ramp,
# darkest = best, and the % on the right of each bar is their sum. The next
# three are cell sets no existing CL term fits: one orange ramp, darker =
# further from a term. Blue against orange stays apart for every common kind
# of colour blindness (deutan, protan, tritan); each ramp and the bar's
# neighbouring pairs pass the dataviz skill's validator. The counts are also
# in the table below, for the light steps' low contrast.
COVERAGE_PARTS = [
    ("exact", "Exact CL term on CAP", BLUE[0]),
    ("proposed", "Proposed by us, not yet on CAP", BLUE[1]),
    ("better_term_exists", "Better term already in CL", BLUE[2]),
    ("need_new_term", "Needs a new CL term", ORANGE[0]),
    ("need_new_term_state", "Subcluster or state, no term", ORANGE[1]),
    ("not_a_single_type", "Mixed or unknown cell type", ORANGE[2]),
    ("unjudged", "Not checked yet", "#e4e4e4"),
]
PROGRESS_KEYS = ("exact", "proposed", "better_term_exists")


def _progress(c: dict) -> int:
    """Cell sets with an exact CL term: on CAP, proposed by us, or already in CL."""
    return sum(c.get(k, 0) for k in PROGRESS_KEYS)


# An atlas not on CAP (queue_data.not_on_cap): its flagged labels by
# new-term-request stage. Blue = the term is in CL; orange, darker = further
# from it. The same validated colours as COVERAGE_PARTS.
NOT_ON_CAP_PARTS = [
    ("ntr_in_cl", "New CL term added", BLUE[0]),
    ("ntr_filed", "Request filed, waiting on CL", ORANGE[0]),
    ("ntr_drafted", "Request drafted", ORANGE[1]),
    ("ntr_not_started", "Not started", ORANGE[2]),
]


def _bar_row(name: str, total: int, counts: dict, parts, pct: int, note: str) -> str:
    """One atlas's stacked bar: name and count, segments, % and a note."""
    segs = "".join(
        f'<div style="width:{100 * counts[k] / total:.2f}%;background:{col};" title="{label}: {counts[k]}"></div>'
        for k, label, col in parts if total and counts.get(k))
    return ('<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">'
            f'<div style="width:230px;font-size:0.82rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;" '
            f'title="{name}">{name} <span style="color:gray;">({total})</span></div>'
            f'<div style="flex:1;display:flex;height:18px;border-radius:4px;overflow:hidden;'
            f'background:rgba(128,128,128,0.2);gap:2px;min-width:0;">{segs}</div>'
            f'<div style="width:46px;text-align:right;font-family:monospace;font-weight:700;font-size:0.82rem;">'
            f'{pct}%</div>'
            f'<div style="width:150px;font-size:0.78rem;color:gray;white-space:nowrap;">{note}</div></div>')


def _change(a: dict, base: dict) -> str:
    """'▲ +6 pts since 8 Dec' for one atlas's bar, against the last sweep's
    snapshot; empty when there's no change or nothing to compare with."""
    was = (base.get("counts") or {}).get(a["atlas_id"])
    if not was or not was.get("cell_sets_counted"):
        return ""
    pts = _pct(_progress(a), a["cell_sets_counted"]) - _pct(_progress(was), was["cell_sets_counted"])
    if not pts:
        return ""
    d = date.fromisoformat(base["date"])
    return f'{"▲" if pts > 0 else "▼"} {pts:+d} pts since {d.day} {d:%b}'


def _pct(part, whole):
    return round(100 * part / whole) if whole else 0


def render_coverage(cov: dict):
    """CL coverage of the HCA atlases on CAP: data/coverage/ and data/coverage_snapshots/."""
    st.subheader("CL coverage of every label on CAP")
    st.caption("Every cell set in the HCA atlases on CAP, from the latest coverage sweep: how many have an exact "
               "CL term. A cell set is one cell-type label, counted once per atlas however many datasets carry it. "
               "Counts every cell set, whether or not we have a work item on it.")
    if not cov:
        st.caption("No coverage sweep yet. Run `just coverage-sweep`, then the coverage-judge skill.")
        return
    no_organoids = st.toggle("Leave out organoid atlases", value=True, key="cov_no_organoids",
                             help="The 7-month plan counts primary-tissue atlases only.")
    rows = [a for a in cov["per_atlas"] if not (no_organoids and a["organoid"])]
    tot = {k: sum(a[k] for a in rows) for k, *_ in COVERAGE_PARTS}
    n = sum(a["cell_sets_counted"] for a in rows)
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Exact CL term found", f"{_pct(_progress(tot), n)}%")
        st.caption(f"{_progress(tot)} of {n} cell sets: on CAP, proposed by us, or already in CL")
    with c2:
        st.metric("Exact CL term on CAP", f"{_pct(tot['exact'], n)}%")
        st.caption(f"{tot['exact']} of {n} cell sets")
    with c3:
        st.metric("Proposed by us", tot["proposed"])
        st.caption(f"plus {tot['better_term_exists']} with a better term already in CL")
    with c4:
        st.metric("Need a new CL term", tot["need_new_term"])
        st.caption(f"plus {tot['need_new_term_state']} subclusters or states")

    legend = " &nbsp; ".join(
        f'<span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:{col};'
        f'margin-right:4px;vertical-align:-1px;"></span>{label}' for _, label, col in COVERAGE_PARTS)
    st.markdown(f'<div style="font-size:0.78rem;color:gray;margin-bottom:10px;">{legend}</div>', unsafe_allow_html=True)
    bars = [_bar_row(a["name"], a["cell_sets_counted"], a, COVERAGE_PARTS, _pct(_progress(a), a["cell_sets_counted"]),
                     _change(a, cov.get("baseline") or {}))
            for a in sorted(rows, key=lambda a: (-_pct(_progress(a), a["cell_sets_counted"]), a["name"]))]
    st.markdown("".join(bars), unsafe_allow_html=True)
    who = ", ".join(f"{k} {v}" for k, v in sorted(cov["judged_by"].items(), key=lambda kv: -kv[1]))
    st.caption(f"% on the right = the blue part: exact CL term on CAP + proposed by us + better term already in "
               f"CL. ▲/▼ = change in that % since the last sweep (blank: no change). Last sweep {cov['swept_on']}. "
               f"Judged by: {who}. "
               "Judgements are step 2 (labels taken at face value); Claude's are not yet reviewed by a curator.")

    for a in cov.get("not_on_cap") or []:
        n = a["cell_sets_counted"]
        legend = " &nbsp; ".join(
            f'<span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:{col};'
            f'margin-right:4px;vertical-align:-1px;"></span>{label}' for _, label, col in NOT_ON_CAP_PARTS)
        st.markdown(f'<div style="font-size:0.82rem;margin-top:6px;"><b>{a["name"]}</b> '
                    f'<span style="color:gray;">is not on CAP, so it has no sweep. These are the {n} labels its '
                    f'curators flagged for a new CL term, at the stage of their request.</span></div>'
                    f'<div style="font-size:0.78rem;color:gray;margin:4px 0 10px;">{legend}</div>'
                    + _bar_row(a["name"], n, a, NOT_ON_CAP_PARTS, _pct(a["ntr_in_cl"], n), ""),
                    unsafe_allow_html=True)
    if cov.get("not_on_cap"):
        st.caption("% on the right = flagged labels whose new CL term is now in CL. Not in the totals or the trend "
                   "above, which count every label on CAP.")

    st.markdown("**Coverage by atlas**")
    st.caption("Each row is an atlas; each number is a count of its cell sets. The columns from 'Exact term on "
               "CAP' to 'Not checked yet' add up to 'Cell sets'. Hover over a column title for more.")
    num = st.column_config.NumberColumn
    pct = st.column_config.ProgressColumn
    st.dataframe(
        coverage_table(rows), hide_index=True, width="stretch",
        column_config={
            "Cell sets": num(help="Cell-type labels in the atlas on CAP, each counted once per atlas however many "
                                  "datasets carry it; out-of-scope ones left out"),
            "Exact term on CAP": num(help="CAP maps the label to a CL term that means exactly that cell type"),
            "Exact term proposed": num(help="Not exact on CAP yet, but one of our work items proposes an exact CL term"),
            "% with exact term": pct(format="%d%%", min_value=0, max_value=100,
                                     help="(Exact term on CAP + Exact term proposed) ÷ Labels"),
            "Fix: better term in CL": num(help="CL already has an exact term, but CAP uses a broader or wrong one: "
                                                "a quick mapping fix nobody has proposed yet"),
            "% after fixes": pct(format="%d%%", min_value=0, max_value=100,
                                 help="The % with an exact term if every 'Fix: better term in CL' were made"),
            "Need new term": num(help="CL has no term for this cell type, and should"),
            "Subcluster or state": num(help="No CL term, but it's a subcluster (e.g. 'Fibroblasts APOD+') or a state "
                                            "(e.g. activated, cycling) that CL may never model"),
            "Mixed or unknown cell type": num(help="Not one cell type: mixed ('NK/T cells'), unknown or low quality"),
            "Not checked yet": num(help="Waiting for the coverage-judge skill"),
            "Out of scope e.g. CxG labels": num(help="Left out of every count, e.g. CELLxGENE cell_type labels, which are CL names already"),
            "Working item in this tracker": num(
                help="Cell sets with at least one work item in this tracker (matched by labelset and label name). "
                     "Counts cell sets, not work items: one cell set can have two (a CAP edit and a new-term request)."),
        },
    )

    scope = "no_organoids" if no_organoids else "all"
    trend = [t for t in cov["trend"] if t["scope"] == scope]
    if len(trend) > 1:
        st.markdown("**Coverage over time**")
        st.line_chart({
            "Exact": {t["date"]: _pct(t["exact"], t["cell_sets_counted"]) for t in trend},
            "Exact + proposed": {t["date"]: _pct(t["exact"] + t["proposed"], t["cell_sets_counted"]) for t in trend},
            "Exact CL term found": {t["date"]: _pct(_progress(t), t["cell_sets_counted"]) for t in trend},
        })


@st.cache_data(ttl=60)
def load_data():
    return build()


@st.cache_data(ttl=60)
def pull_status():
    """Is this checkout behind its upstream right now, as distinct from
    ahead of it (unpushed local commits -- normal mid-session, not a
    reason to warn) or both (diverged). Needs a real `git fetch` to tell
    those apart by commit count, not just a SHA match/mismatch from
    `ls-remote` -- a bare mismatch can't say which side moved. Cached the
    same 60s as the data itself: a real check, not a live one on every click."""
    try:
        subprocess.run(["git", "fetch", "--quiet"], capture_output=True, text=True, timeout=20, check=True)
        upstream = subprocess.run(["git", "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"],
                                   capture_output=True, text=True, timeout=5, check=True).stdout.strip()
        counts = subprocess.run(["git", "rev-list", "--left-right", "--count", f"HEAD...{upstream}"],
                                 capture_output=True, text=True, timeout=5, check=True).stdout.split()
        ahead, behind = int(counts[0]), int(counts[1])
        return {"ok": True, "ahead": ahead, "behind": behind, "upstream": upstream}
    except Exception as e:
        return {"ok": False, "error": str(e)}


data = load_data()
status = pull_status()
if status["ok"] and status["behind"]:
    n = status["behind"]
    st.error(
        f"This checkout is {n} commit{'s' if n != 1 else ''} behind `{status['upstream']}` -- "
        "run `git pull` before trusting this view. Someone else's edit, or the "
        "scheduled sync-cap job, may already be ahead of what's shown here."
    )
elif not status["ok"]:
    st.caption(f":gray[Couldn't check whether this checkout is up to date ({status['error']}) -- `git pull` to be sure.]")
TO_DO_ROW_IDS = {it["row_id"] for key in ("needs_you", "agent_next") for g in data["queue"][key] for it in g["items"]}

if "selected_quad" not in st.session_state:
    st.session_state.selected_quad = "needs_you"
if "detail_row" not in st.session_state:
    st.session_state.detail_row = None


def _multi_label_warning(label_field):
    import re
    m = re.search(r"(\d+)\s*labels?", label_field, re.IGNORECASE)
    if m:
        return (f"This single row covers approximately **{m.group(1)} underlying CAP "
                 "labels** -- make sure every one is edited, not just the first.")
    if "," in label_field or " / " in label_field:
        return (f"This row's label lists **multiple CAP labels** (`{label_field}`) -- "
                "make sure every one is edited, not just the first.")
    return None


def _grouped_by_value(cap_links, field):
    """{text: [label_names]} so identical rationale/markers across links
    (common when one row covers several labels) show once, not repeated."""
    groups = {}
    for cl in cap_links:
        val = cl.get(field)
        if val:
            groups.setdefault(val, []).append(cl["label_name"])
    return groups


def render_cap_action(row_id, r, cap_links, label_field):
    st.markdown("#### Post a CAP comment")
    if not r["proposed_cl_id"]:
        st.warning("No proposed mapping recorded yet -- this needs a mapping-check "
                    "before anyone can post an edit.")
        return

    warn = _multi_label_warning(label_field)
    if warn:
        st.warning(warn)

    current = f"{r['current_cl_term']} (`{r['current_cl_id']}`)" if r["current_cl_id"] else "*(not currently mapped)*"
    proposed = f"{r['proposed_cl_term']} (`{r['proposed_cl_id']}`)"
    st.markdown(f"**Change:** {current} &rarr; **{proposed}**")

    st.markdown("**Where to make the edit:**")
    if cap_links:
        for cl in cap_links:
            pid, did, lid = cl["project_id"], cl["dataset_id"], cl["label_id"]
            if pid and did and lid:
                url = f"https://celltype.info/project/{pid}/dataset/{did}/label/{lid}"
                st.markdown(f"- **{cl['label_name']}**: [{url}]({url})")
            else:
                st.markdown(f"- **{cl['label_name']}**: :gray[not yet looked up on CAP -- find it manually]")
    else:
        st.markdown(":gray[No CAP links resolved yet for this row -- you'll need to find the label on CAP yourself.]")

    evidence_lines = []
    if r.get("evidence"):
        evidence_lines.append(r["evidence"])
    for field, heading in (("rationale", "Rationale"), ("ontology_assessment", "CAP's own ontology assessment"), ("markers", "Markers")):
        for val, names in _grouped_by_value(cap_links, field).items():
            who = ", ".join(names) if len(names) < len(cap_links) or len(cap_links) > 1 else ""
            prefix = f"**{heading}** ({who}): " if who else f"**{heading}:** "
            evidence_lines.append(prefix + val)
    if evidence_lines:
        st.markdown("**Why:**")
        for line in evidence_lines:
            st.markdown(f"- {line}")

    st.markdown(
        "**Steps:**\n"
        "1. Open each CAP link above.\n"
        f"2. Change the mapping from {current} to {proposed}.\n"
        "3. Optionally add the evidence above as a curator comment on CAP.\n"
        "4. Record it:"
    )
    st.code(f"just mark-cap-done {row_id} --who \"<your name>\"", language="bash")


def render_ntr_action(row_id, r):
    st.markdown("#### File a CL new-term request")
    status = r["github_issue_status"]
    st.markdown("A draft already exists -- review and post it." if status == "drafted"
                else "No draft exists yet.")
    if r["proposed_cl_id"]:
        st.markdown(f"**Proposed term:** {r['proposed_cl_term']} (`{r['proposed_cl_id']}`)")
    elif r["proposed_cl_term"]:
        st.markdown(f"**Proposed term (not yet a real CL id):** {r['proposed_cl_term']}")
    else:
        st.warning("No proposed term recorded yet -- this needs investigation before an NTR can be drafted.")
    if r.get("evidence"):
        st.markdown(f"**Why:** {r['evidence']}")
    st.markdown(
        "**Steps:**\n"
        f"1. Draft it (if not already): `just gen-ntr {row_id}`\n"
        "2. Polish it with the `draft-github-issue` skill (resolves the parent term, "
        "searches ASTA for real supporting literature, writes the definition).\n"
        "3. Preview paste-ready text: `just preview-ntr <path to the draft>`\n"
        "4. Post it by hand at the CL repo's new-issue page "
        "(label: \"new term request\"): "
        "[github.com/obophenotype/cell-ontology/issues/new]"
        "(https://github.com/obophenotype/cell-ontology/issues/new)\n"
        "5. Record it:"
    )
    st.code(f"just mark-ntr-filed {row_id} <issue_url> --who \"<your name>\"", language="bash")


def render_action_plan(row_id, r, cap_links):
    st.markdown("### What needs actioning")
    route = r["action_route"]
    label_field = r["label"]

    if route == "skip":
        st.info("Route is **skip** -- no action needed.")
        return
    if route == "blocked":
        st.warning("Route is **blocked** -- see \"Decide: route is blocked\" on the "
                    "To do tab for why, and what would unblock it.")
        return
    if route == "awaiting_release":
        st.info(f"Waiting for a CL release: **{r['waiting_for'] or '?'}**. Nothing to do until the term "
                "is in a CL release and OLS4; the weekly CL scan lists it when it is. Then set the route "
                "back (`just set-route`) and file the CAP edit.")
        return

    cap_done = r["comment_status"] == "done"
    ntr_done = r["github_issue_status"] not in ("not_started", "drafted")
    needs_cap = route in CAP_ROUTES and not cap_done
    needs_ntr = route in GITHUB_ROUTES and not ntr_done

    if not needs_cap and not needs_ntr:
        if waiting_on_cl(r):
            st.info(f"Filed, waiting on CL: {r['github_ticket']}. Nothing to do until the CL "
                    "maintainers act; the daily sync picks up the PR when one appears.")
        else:
            st.success("Already done.")
        return

    if needs_cap:
        render_cap_action(row_id, r, cap_links, label_field)
    if needs_ntr:
        if needs_cap:
            st.markdown("---")
        render_ntr_action(row_id, r)


def render_assignment(row_id, r):
    """Who is working on this, with buttons to take it, hand it on or let
    it go. The one thing this page writes: an assign/unassign decision,
    through the same checked code as `just assign`."""
    current = r.get("assigned_to") or ""
    if current:
        st.markdown(f":orange-badge[:material/person: {current}] :gray[working on this since {r['assigned_since']}]")
    else:
        st.caption("Nobody has taken this yet.")
    team = list(vocab.ASSIGNABLE)
    c1, c2, c3 = st.columns([2, 2, 2])
    with c1:
        # Remembered for the session, so you pick your name once.
        me = st.selectbox("You are", team, index=None, placeholder="Pick your name", key="me")
    with c2:
        other = st.selectbox("Hand to", [t for t in team if t != current], index=None,
                             placeholder="Pick someone", key=f"hand_{row_id}")

    def record(to, label):
        problems = findings_store.record_assignment(row_id, me, to, data_dir=REPO / "data")
        if problems:
            st.error("Not recorded: " + "; ".join(problems))
            return
        load_data.clear()
        st.session_state["assign_msg"] = f"{row_id}: {label}"
        st.rerun()

    with c3:
        st.write("")
        if me and current != me and st.button("Assign to me", key=f"take_{row_id}", type="primary"):
            record(me, f"assigned to {me}")
        if me and other and st.button(f"Hand to {other}", key=f"give_{row_id}"):
            record(other, f"handed to {other} by {me}")
        if me and current and st.button("Unassign", key=f"drop_{row_id}"):
            record(None, f"unassigned by {me}")
    if not me:
        st.caption("Pick your name to take this, hand it on or let it go.")


@st.dialog("Finding detail")
def show_detail(row_id):
    r = data["rows"][row_id]
    cap_links = data["cap_links_by_row"].get(row_id, [])
    st.markdown(f"**`{row_id}`**")
    st.caption(f"{r['atlas']} -- {r['label']}")
    render_assignment(row_id, r)

    render_action_plan(row_id, r, cap_links)
    st.markdown("---")
    st.markdown(
        f"- **Route:** {ROUTE_LABEL.get(r['action_route'], r['action_route'] or 'unset')}\n"
        f"- **Class:** {r['class'] or '(none)'}\n"
        f"- **Current CL:** {(r['current_cl_term'] + ' (' + r['current_cl_id'] + ')') if r['current_cl_id'] else '(none)'}\n"
        f"- **Proposed CL:** {(r['proposed_cl_term'] + ' (' + r['proposed_cl_id'] + ')') if r['proposed_cl_id'] else '(none)'}"
    )
    if r.get("github_ticket"):
        st.markdown(f"- **GitHub:** [{r['github_ticket']}]({r['github_ticket']}) ({r['github_issue_state'] or '?'})")

    # Feedback carries its own project/dataset, so it's shown with the CAP
    # link that produced it (underneath each entry) rather than as a second,
    # parallel section -- two links to the same dataset page used to show up
    # disconnected from the near-identical feedback filed on each.
    fb_entries = data["feedback_by_row"].get(row_id, [])
    fed_datasets = {(fb.get("project_id"), fb.get("dataset_id")) for fb in fb_entries}

    if fb_entries:
        st.markdown(f"**CAP feedback ({len(fb_entries)})**")
        for fb in fb_entries:
            author = fb.get("fb_author") or "*Unknown*"
            pid, did = fb.get("project_id"), fb.get("dataset_id")
            st.markdown(
                f"- **{fb.get('fb_type', '?')}** by {author}, {fb.get('fb_date', '?')}"
                + (f" -- _{fb['fb_comment']}_" if fb.get("fb_comment") else "")
            )
            if pid and did:
                url = f"https://celltype.info/project/{pid}/dataset/{did}/feedback"
                st.markdown(f"  &nbsp;&nbsp;&nbsp;&nbsp;[{url}]({url})")

        # Agreement is about the term reviewers actually point at, not the
        # feedback type -- a "disagree" that names the same term a "refine"
        # proposes is agreement, not conflict. Entries naming no term at all
        # (plain agree/idk) carry no signal either way.
        term_ids = {tid for fb in fb_entries for tid in (fb.get("fb_to_term_ids") or [])}
        conclusion = "Inconsistent feedback suggestions." if len(term_ids) > 1 else "All comments in agreement."
        st.markdown(f"**CAP feedback conclusion:** {conclusion}")

    # Links that have no feedback at all still get listed, just not mixed in
    # with feedback that belongs to a different dataset.
    other_links = [cl for cl in cap_links if (cl["project_id"], cl["dataset_id"]) not in fed_datasets]
    if other_links:
        st.markdown(f"**Other CAP links, no feedback yet ({len(other_links)})**")
        for cl in other_links:
            pid, did, lid = cl["project_id"], cl["dataset_id"], cl["label_id"]
            if pid and did and lid:
                url = f"https://celltype.info/project/{pid}/dataset/{did}/label/{lid}"
                st.markdown(f"- **{cl['label_name']}** &mdash; project `{pid}`, dataset `{did}`, label `{lid}`  \n  [{url}]({url})")
            else:
                st.markdown(f"- **{cl['label_name']}** &mdash; :gray[not yet looked up on CAP (no project/dataset/label id recorded)]")

    decs = data["decisions"].get(row_id, [])
    if row_id in TO_DO_ROW_IDS:
        # Still to do -- a migration backfill line is noise, not information;
        # it'll be replaced once someone actually starts this.
        decs = [d for d in decs if d.get("who") != "migration"]
    st.markdown(f"**Decision history ({len(decs)})**")
    if not decs:
        st.caption("No decisions recorded yet.")
    for d in reversed(decs):
        who = d.get("who", "") or "unattributed"
        line = f"- **{d['action']}** -- {d.get('reason', '')}  \n  :gray[{d.get('date', '')} · {who}]"
        if who == "migration":
            line += "  :orange-badge[backfilled, no real name]"
        st.markdown(line)


STATUS_META = {
    "to_do": {"label": "To do", "desc": "Everything that needs a person or an agent to act."},
    "waiting": {"label": "Waiting", "desc": QUAD_META["waiting"]["desc"]},
    "done": {"label": "Done", "desc": QUAD_META["done"]["desc"]},
}
ISSUE_TYPE_ROUTES = {"CAP issue": CAP_ROUTES, "CL issue": GITHUB_ROUTES}

tab_todo, tab_progress = st.tabs(["To do", "Progress"])

with tab_todo:
    st.title("CAP tracking dashboard")
    if msg := st.session_state.pop("assign_msg", None):
        st.success(f"Recorded: {msg}. It's saved in your copy only: commit and push "
                   "`data/decisions.jsonl` so the team sees it.", icon=":material/person:")
    st.caption(
        "Every work item in `data/work_items/`, sorted by what has to happen next and who has to do "
        "it. Nothing here was typed for this view: each row's next step is worked out live from the store."
    )
    st.caption(f"Tracker &middot; live read &nbsp;&middot;&nbsp; CAP sync &middot; scan of {data['last_sync_date']} "
               "&nbsp;&middot;&nbsp; Dossiers &middot; 4 rows, PR #13", unsafe_allow_html=True)

    with st.expander("Curator guide: how to use this, step by step", icon=":material/menu_book:"):
        # The same file the README links to, so the guide exists once.
        st.markdown((Path(__file__).resolve().parent.parent / "docs" / "curator_guide.md").read_text())

    with st.expander("How this tracker works and how it's updated", icon=":material/info:"):
        st.markdown(
            "This page reads the real tracker files live -- `data/work_items/` and `data/populations/` (cached facts: "
            "CAP mapping, markers, community feedback, GitHub issue state) and `data/decisions.jsonl` "
            "(an append-only log of who decided what, and why). It's not a snapshot: reload the page "
            "and it reflects whatever's currently on disk.\n"
            "\n"
            "**How the cached facts get updated** -- `just sync-cap` checks CAP and GitHub live and "
            "writes straight back to the populations and work items: a superseded dataset link, a "
            "new piece of community feedback, a changed cell count, an NTR that's since been merged. "
            "It runs every morning at 8am once the work is merged into `main`, and anyone can run it "
            "by hand. Anything that needs a person becomes a proposal (`review-proposals`), never a "
            "decision on its own.\n"
            "\n"
            "**How decisions get recorded** -- a curator runs a CLI command for the real action they "
            "took: `mark-cap-done` once a CAP edit is posted, `mark-ntr-filed` once an NTR is filed, "
            "`review-proposals` to accept something `sync-cap` flagged. Each one is recorded with a "
            "real name, a date, and a required reason -- never silently.\n"
            "\n"
            "**What `migration` means** -- the tracker was migrated from the old spreadsheet in one "
            "batch, and everything carried over that way is recorded with `who: migration` rather than "
            "a real person, because the spreadsheet never recorded who made the original call. These "
            "are placeholders, not real decisions -- they're hidden from a row's decision history while "
            "it's still **To do** (nothing real has happened yet to show), and only kept visible, "
            "flagged, on rows that are already **Done**.\n"
            "\n"
            "**Status (To do / Waiting / Done)** is computed fresh from the facts and decisions above "
            "every time the page loads -- nobody sets it by hand, and it can change the moment the "
            "underlying file does.\n"
            "\n"
            "**This page only reads, with one exception: who is working on what.** In a row's "
            "Details you can take it, hand it on or let it go; that records an assign decision "
            "through the same checks as `just assign`, in your copy of `data/decisions.jsonl`. "
            "Commit and push it so the team sees it. Every other change happens through the CLI, "
            "and this page just reflects it (cached up to 60 seconds)."
        )

    fcol1, fcol2, fcol5, fcol3, fcol4 = st.columns([1, 1, 1, 1, 2])
    with fcol1:
        atlas_filter = st.selectbox("Atlas", ["All atlases"] + list(data["atlas_counts"].keys()))
    with fcol2:
        issue_type = st.selectbox("Issue type", ["All", "CAP issue", "CL issue"])
    with fcol5:
        # Names from the schema (the assignable subset in decision.yaml).
        assignee_filter = st.selectbox("Assigned to", ["Anyone", *vocab.ASSIGNABLE, "Nobody"])
    with fcol3:
        # Priority: tiers and focus areas from cap_tracking/ranking.py.
        sort_mode = st.selectbox("Sort", ["Priority", "Default"])
    with fcol4:
        search = st.text_input("Search row id or label", "")

    def item_matches(item):
        if atlas_filter != "All atlases" and item["atlas"] != atlas_filter:
            return False
        if issue_type != "All" and item.get("route") not in ISSUE_TYPE_ROUTES[issue_type]:
            return False
        if search and search.lower() not in (item["row_id"] + " " + item["label"]).lower():
            return False
        if assignee_filter == "Nobody" and item.get("assignee"):
            return False
        if assignee_filter not in ("Anyone", "Nobody") and item.get("assignee") != assignee_filter:
            return False
        return True

    def status_count(status):
        keys = ("needs_you", "agent_next") if status == "to_do" else (status,)
        return sum(1 for k in keys for g in data["queue"][k] for it in g["items"] if item_matches(it))

    status = st.segmented_control(
        "Status",
        options=["to_do", "waiting", "done"],
        format_func=lambda k: f"{STATUS_META[k]['label']} ({status_count(k)})",
        default="to_do",
        label_visibility="collapsed",
    ) or "to_do"
    st.caption(STATUS_META[status]["desc"])
    st.divider()

    if status == "to_do":
        sections = [("Needs a decision by curator", data["queue"]["needs_you"]), ("Ready to draft", data["queue"]["agent_next"])]
    else:
        sections = [(None, data["queue"][status])]

    def render_card(item, step=None, show_rank=False):
        with st.container(border=True):
            c1, c2, c3 = st.columns([3, 2, 1])
            with c1:
                st.markdown(f"**{item['label']}**  \n:gray[{item['atlas']}]")
            with c2:
                tag_color = {"cap": "blue", "cl": "violet", "blocked": "red", "release": "orange", "skip": "gray"}
                tags_md = " ".join(f":{tag_color[kind]}-badge[{label}]" for label, kind in item["issue_tags"])
                if step:
                    tags_md += f" :gray-badge[{step}]"
                if item.get("dossier"):
                    tags_md += " :gray-badge[Dossier]"
                if item.get("has_proposed"):
                    tags_md += " :green-badge[Ready]"
                if item.get("assignee"):
                    tags_md += f" :orange-badge[:material/person: {item['assignee']}]"
                st.markdown(tags_md)
            with c3:
                if st.button("Details", key=f"detail_{status}_{item['row_id']}_{item['group']}"):
                    show_detail(item["row_id"])
            st.markdown(f"{item['reason']}  \n:gray[*{item['source']}*]")
            if show_rank:
                st.caption(f":material/sort: {item['rank_reason']}")

    any_shown = False
    if sort_mode == "Priority" and status == "to_do":
        # One ranked list across every group (ranking.py): Tier A CAP edits,
        # then Tier B requests to CL. Each card keeps its step as a tag.
        # Blocked, skipped and organoid-atlas items aren't ranked: last, folded.
        step_name = {"Needs a decision by curator": "Needs a decision", "Ready to draft": "Ready to draft"}
        everything = [(step_name.get(title, title), it) for title, groups in sections
                      for g in groups for it in g["items"] if item_matches(it)]
        ranked = sorted([(st_, it) for st_, it in everything if it["ranked"]], key=lambda x: x[1]["rank_key"])
        unranked = [(st_, it) for st_, it in everything if not it["ranked"]]
        for tier, title in (("A", "Tier A · CAP edits"), ("B", "Tier B · requests to CL")):
            tier_items = [(st_, it) for st_, it in ranked if it["rank_key"][0] == tier]
            if not tier_items:
                continue
            any_shown = True
            st.subheader(f"{title} ({len(tier_items)})")
            for st_, it in tier_items:
                render_card(it, step=st_, show_rank=True)
            st.write("")
        if unranked:
            any_shown = True
            with st.expander(f"Not ranked ({len(unranked)}): blocked, skipped, or in an organoid atlas"):
                for st_, it in unranked:
                    render_card(it, step=st_, show_rank=True)
    else:
        for section_title, groups in sections:
            section_items = sum(len([it for it in g["items"] if item_matches(it)]) for g in groups)
            if not section_items:
                continue
            if section_title:
                st.subheader(f"{section_title} ({section_items})")
            for g in groups:
                shown_items = [it for it in g["items"] if item_matches(it)]
                if not shown_items:
                    continue
                if sort_mode == "Priority":
                    shown_items = sorted(shown_items, key=lambda it: (not it["ranked"], it["rank_key"]))
                any_shown = True
                st.markdown(f"**{g['title']}** &nbsp;<span style='color:gray'>{len(shown_items)}</span>",
                            unsafe_allow_html=True)
                st.caption(g["desc"])
                for item in shown_items:
                    render_card(item)
                st.write("")

    if not any_shown:
        st.info("Nothing here matches these filters.")

with tab_progress:
    st.title("Progress")
    st.caption("Everything here is counted in cell sets: one cell-type label on CAP, counted once per atlas "
               "however many datasets carry it.")

    ov = data["progress_overview"]
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Cell sets we're working on", ov["total_cell_sets"])
        st.caption(f"{ov['total_findings']} work items across {ov['total_atlases']} atlases")
    with c2:
        st.metric("Addressed", f"{ov['addressed_count']} ({ov['addressed_pct']}%)")
        st.caption("cell sets whose work is filed, landed, or not needed")
    with c3:
        st.metric("New CL terms", ov["ntr_merged_count"])
        st.caption("requested by us and now in CL")
    with c4:
        st.metric("Atlases started", f"{ov['atlases_started']} of {ov['total_atlases']}")
        st.caption("at least one cell set worked on")

    render_coverage(data.get("coverage") or {})

    st.subheader("Our work items by atlas")
    st.caption("Only the cell sets we have opened work on, and how far that work has got. The number beside each "
               "atlas counts cell sets, as 'Working item in this tracker' does above. A cell set with two work items "
               "(a CAP edit and a new-term request) shows the stage of the one less far along. For every cell set "
               "on CAP, see CL coverage above.")
    legend_html = " &nbsp; ".join(
        f'<span style="display:inline-block;width:10px;height:10px;border-radius:2px;background:{STAGE_COLOR[s]};margin-right:4px;vertical-align:-1px;"></span>{STAGE_LABEL[s]}'
        for s in data["stage_order"]
    )
    st.markdown(f'<div style="font-size:0.78rem;color:gray;margin-bottom:10px;">{legend_html}</div>', unsafe_allow_html=True)

    atlas_rows = sorted(data["progress_by_atlas"].items(), key=lambda kv: -sum(kv[1].values()))
    bar_html = []
    for atlas, stages in atlas_rows:
        total = sum(stages.values())
        addressed = sum(stages[s] for s in data["addressed_stages"])
        pct = round(100 * addressed / total) if total else 0
        segs = "".join(
            f'<div style="width:{100*stages[s]/total:.2f}%;background:{STAGE_COLOR[s]};" '
            f'title="{STAGE_LABEL[s]}: {stages[s]}"></div>'
            for s in data["stage_order"] if stages[s] > 0
        )
        bar_html.append(
            '<div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">'
            f'<div style="width:230px;font-size:0.82rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;" title="{atlas}">{atlas} <span style="color:gray;">({total})</span></div>'
            f'<div style="flex:1;display:flex;height:18px;border-radius:4px;overflow:hidden;background:rgba(128,128,128,0.2);gap:2px;min-width:0;">{segs}</div>'
            f'<div style="width:46px;text-align:right;font-family:monospace;font-weight:700;font-size:0.82rem;">{pct}%</div>'
            '</div>'
        )
    st.markdown("".join(bar_html), unsafe_allow_html=True)
    st.caption("% on the right = addressed (fix filed, landed, or decided no change was needed). A work item "
               "waiting for its CL term to be released counts as fix filed: our part is done.")

st.caption("Read-only, live read of `data/work_items/`, `data/populations/`, `data/atlases/` + `data/decisions.jsonl`. Nothing here writes back to the repo.")
