# Findings and decisions

> **Superseded on 2026-12-03.** The spreadsheet and `data/findings/` described here are retired;
> the tracker is now work items, populations and atlases under `data/`. See
> [`docs/development.md`](development.md) and the README. Kept as design history.

**Status: draft for review.** This describes two new kinds of file that, once
built, hold the data `data/findings_tracker.xlsx` holds today: a **finding**
per CAP label under investigation, and a shared, append-only log of
**decisions**. See `docs/tracking_spec.md` for why (Excel damages values,
can't be merged, and records no history) and `docs/reconciliation_plan.md`
for where this sits in the plan.

This document is the design. The files it describes, and the commands to
read and write them, are built in the PRs that follow it. Nothing here
changes the xlsx, which stays exactly as hand-editable as it is today until
a separate, later, agreed change switches it over to being generated from
these files instead.

## Why two kinds of file, not one

A **finding** is what we currently know about one CAP label: its CAP links,
its current mapping, its markers. It gets refreshed in place — the next
value replaces the last, the way a tracker cell does today.

A **decision** is a dated, attributed record of a choice someone (or an
agent, reviewed by someone) made: setting a route, accepting a proposed
term, overriding a verdict. It is never edited once written, only added to.

Splitting them this way is what makes both diffable and mergeable: two
people working on different findings touch different files; two people
adding decisions both just add a line, which Git combines without a
conflict in the ordinary case (`.gitattributes`: union). GitHub doesn't
follow that rule and shows a conflict on the pull request; `just
update-branch` clears it.

## Findings

```
data/findings/{row_id}.yaml
```

One file per CAP label under investigation, same `row_id` as its evidence
dossier at `reports/{atlas}/evidence/{row_id}.md`. Example (the kidney row
in `reports/kidney/evidence/055_kidney_vsmc-ren-vsmc-ren.md`):

The real kidney row turns out to bundle **two CAP labels** into one tracker
row (`VSMC_REN` and `VSMC_REN+`), so each one's own markers and rationale
live on its own `cap_links` entry, not joined into one string on the
finding:

```yaml
row_id: 055_kidney_vsmc-ren-vsmc-ren
atlas: Kidney
cap_links:
  - project_id: "1006"
    dataset_id: "3329"
    labelset_name: coarse_annotation
    label_id: "881842"
    label_name: VSMC_REN
    markers: REN
    n_cells: 184
    rationale: Cell annotations based on collapsing sc-fine-annotation to broader cell categories.
  - project_id: "1006"
    dataset_id: "3329"
    labelset_name: fine_annotation
    label_id: "881988"
    label_name: VSMC_REN+
    markers: REN
    n_cells: 184
    rationale: Annotation with ACTA2, MYH11, TAGLN, CNN1, PDGFRB. Differential expression showed REN.
current_cl_id: CL:0000359
current_cl_term: vascular associated smooth muscle cell
class:
  - mis-mapping
evidence_level: mapping-check
dataset_name: Single cell human kidney cell atlas
project_name: Human kidney cell atlas
project_version: "2.0"
publication_date: "2026-07-09"
source_tags:
  - OLS
created: "2026-11-05"
last_synced: "2026-11-05"
```

A row with only one CAP label — most rows — looks exactly the same, just
with a one-item `cap_links` list.

| Field | Required | Content |
|---|---|---|
| `row_id` | yes | Same id as the dossier, e.g. `055_kidney_vsmc-ren-vsmc-ren` |
| `atlas` | yes | Display name, e.g. `Kidney` |
| `cap_links` | yes, at least one | List of `{project_id, dataset_id, labelset_name, label_id, label_name, markers, canonical_markers, rationale, synonyms, ontology_assessment, n_cells, feedback}` — one entry per CAP label the finding covers. `feedback` is a list of `{fb_type, fb_date, fb_author, fb_to_term_ids, fb_comment}`, written by `cap_sync` — this is what `feedback_filed`/`feedback_scope` (below) are superseded by, once it exists for a finding. Each label's own markers and rationale stay with it, never joined across labels into one string. `n_cells` varies per *dataset occurrence* rather than per label (a label's cell count differs between dataset versions), so it lives here too, not shared across links the way the other fields can be. Only `label_name` is required: a curator's new-term request may name just a label, with the rest filled in once someone looks it up on CAP — the entire Human Reproductive System Cell Atlas (35 rows) is like this today. |
| `current_cl_id` / `current_cl_term` | no | The mapping CAP shows now |
| `class` | no | List of problem classes (see below), from the latest accepted verdict or carried over at import |
| `evidence_level` | no | How far up the investigation ladder this finding has gone: `triage`, `mapping-check`, `annotation-check` or `literature-check` |
| `dataset_name` / `project_name` / `project_version` / `publication_date` | no | Copied from CAP |
| `source_tags` | no | List — where this finding came from, e.g. `curator-request` |
| `evidence` | no | Legacy free-text support for the mapping, carried over from the xlsx on import. Once this row has a real evidence dossier, prefer its latest verdict over this field. |
| `feedback_filed` / `feedback_scope` | no | Legacy carryover from the xlsx (whether CAP feedback was found, and which datasets it covers). Superseded once `cap_sync` records real, structured per-label feedback on `cap_links` instead of this one summary. |
| `github_issue_state` | no | GitHub's own state (`open`/`closed`) for this row's CL issue, cached from `gh_sync` |
| `closing_pr` | no | The PR that closed the CL issue, cached from `gh_sync` |
| `created` | yes | `YYYY-MM-DD`, the day the finding was first recorded |
| `last_synced` | no | `YYYY-MM-DD`, the day its cached facts were last refreshed from CAP |

`class` is a closed list of values (a label can carry more than one):
`new-term-requested-by-curators`, `under-specific`, `mis-mapping`,
`annotation-defect`, `new-term-found-here`, `needs-resolution-before-mapping`,
`unresolved`, `interim-mapping-available`, `needs-disambiguation`,
`new-term-needed`, `new-term-proposal-needs-work`, `internal-inconsistency`,
`correct-mapping-but-annotation-defect`, `new-term-rejected`.

**A `cap_links` entry doesn't have to be a resolved link.** Every finding is
still *about* a specific CAP label — that's the whole point of this tracker
— but for a curator's new-term request, often nobody has looked that label
up on CAP yet, so there's no project, dataset or label id to record, only
its name. `label_name` is the one thing every finding always has; the rest
gets filled in once a sync run resolves it against CAP.

**Not stored on a finding**: `action_route`, `proposed_cl_id`/
`proposed_cl_term`, `priority`, `notes`. These are what someone decided, so
they live in `decisions.jsonl` instead — see below for how a finding's
current route or proposed term is worked out from them.

**Not stored anywhere — computed instead**: today's `github_issue_status`
and `comment_status` columns (`not_started`/`drafted`/`filed`/`done`) aren't
stored on a finding or a decision. They're worked out when needed, from
three things that already separately exist:

1. whether a draft file exists on disk (`reports/{atlas}/cl_term_requests/{row_id}_ntr.md`
   or `reports/{atlas}/cap_edit_notes/{row_id}_cap_note.md`) — gives `drafted`;
2. whether a `file_ntr` or `mark_cap_done` decision has been recorded (below) — gives `filed`/`done`;
3. what GitHub currently shows via `github_issue_state` — gives `done` once that's `closed`.

No value is ever typed for these; they are read straight off things that are
already real.

Validated against `src/cap_tracking/schemas/finding.yaml`.

## Decisions

```
data/decisions.jsonl
```

One shared file, one JSON object per line, oldest first, never edited once
written. Example lines for the row above:

```json
{"row_id": "055_kidney_vsmc-ren-vsmc-ren", "date": "2026-11-05", "who": "Courtney", "action": "set_route", "route": "cap_comment", "reason": "mis-mapping; closest CL term is specific enough to propose directly"}
{"row_id": "055_kidney_vsmc-ren-vsmc-ren", "date": "2026-11-05", "who": "Courtney", "action": "accept_proposal", "proposed_cl_id": "CL:0000648", "proposed_cl_term": "kidney granular cell", "reason": "best match found during triage"}
{"row_id": "055_kidney_vsmc-ren-vsmc-ren", "date": "2026-11-19", "who": "agent:mapping-check", "action": "accept_proposal", "proposed_cl_id": "CL:0019004", "proposed_cl_term": "renin secreting kidney vascular associated smooth muscle cell", "reason": "mapping-check verdict disagrees with the earlier proposal; see dossier", "dossier_ref": "reports/kidney/evidence/055_kidney_vsmc-ren-vsmc-ren.md#mapping-check — 2026-11-19"}
```

| Field | Required | Content |
|---|---|---|
| `row_id` | yes | Which finding this decision is about |
| `date` | yes | `YYYY-MM-DD` |
| `who` | yes | A person's name, or `agent:<skill>` for an agent-proposed decision a person accepted |
| `action` | yes | One of the `DecisionAction` values in `src/cap_tracking/schemas/decision.yaml`, which says what each means |
| `route` | only on `set_route` | `cap_comment`, `skip`, `github_issue`, `blocked`, `awaiting_release` or `both` |
| `waiting_for` | only with route `awaiting_release` | The CL id the work item waits for, or the CL issue or PR URL if the term has no id yet |
| `proposed_cl_id` / `proposed_cl_term` | only on `accept_proposal` / `override` | The mapping being accepted |
| `priority` | only on `set_priority` | `low`, `med` or `high` |
| `issue_url` | only on `file_ntr` | The GitHub issue URL, once a curator has posted the draft request — replaces today's `mark-ntr-filed` command |
| `reason` | **always** | Why — this is the one thing every decision must carry |
| `dossier_ref` | no | A path and section into the finding's dossier, when the decision follows from one |

`mark_cap_done` needs no extra field beyond the usual ones — it replaces
today's `mark-cap-done` command, and its `reason` is what used to go in the
`notes` column when a curator applied a CAP edit by hand.

No other keys are allowed. Validated against
`src/cap_tracking/schemas/decision.yaml`.

An agent (for example, the CAP-sync script) may propose a decision, but it
is written to a separate, clearly-marked proposals file first, never
appended straight to `decisions.jsonl`. Only a person accepting it — by
name, running a review command — turns a proposal into a real decision.

## Working out a finding's current state

A finding's `action_route` and current proposed mapping aren't stored —
they're read off the most recent matching line in `decisions.jsonl` for
that `row_id`:

- **current route** = the `route` on the latest `set_route` decision
- **current proposed mapping** = the `proposed_cl_id`/`proposed_cl_term` on
  the latest `accept_proposal` or `override` decision
- **current priority** = the `priority` on the latest `set_priority`
  decision

In the example above, the kidney row's current proposed mapping is
`CL:0019004 renin secreting kidney vascular associated smooth muscle cell`
— the later decision, which followed the mapping-check dossier, not the
first guess from triage. Both decisions stay in the log; nothing is
overwritten.

## What this does and doesn't change yet

- The dossier format and `evidence.py` (where this lives today) are
  unchanged — a finding points at its dossier by `row_id`, the same way it
  already does.
- `data/findings_tracker.xlsx` is unaffected. It stays the tool everyone
  uses today, exactly as hand-editable as now, until a later, separately
  agreed step switches it to being generated from these files.
- Nothing about how `cli.py`, `cap_note.py`, `ntr_render.py` or `status.py`
  work changes in this step.

## Still open

- Whether and when the xlsx moves from hand-edited to generated is for
  Courtney and Maria to agree, not decided by this document.

## Dropped, not carried forward

**`section_ref`** (today's values like `1;3;6a`) is not part of the `Finding`
schema. It has been in `schema.py` since the repo's first commit, and its
origin couldn't be traced to any document in this repo, its branches, or any
reachable sibling repo — the values look like they were written in by an
earlier agent session against a priority list that was never committed
anywhere, so there is nothing to migrate faithfully. Importing it would carry
forward numbers nobody can check the meaning of. If a real need for it
resurfaces, it can be reintroduced as a properly sourced field, not revived
from the xlsx as-is.
