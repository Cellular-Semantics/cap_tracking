---
name: process-findings
description: Data-quality gate and status check for the cap_tracking tracker (data/work_items/, data/populations/, data/decisions.jsonl). Runs the format and fact checks, refreshes filed CL issues' state from GitHub, and prints the current status report. Run this first at the start of any curation session.
---

# process-findings

Run this before touching individual work items. It makes sure the tracker
is in a state the other skills (`draft-github-issue`, `draft-cap-comment`,
`mapping-check`) can trust, and gives the curator a current picture.

The tracker is the records under `data/` (see `CLAUDE.md`, "The tracker"):
one work item per piece of work (`data/work_items/`), the CAP facts about
its labels (`data/populations/`), and every decision (`data/decisions.jsonl`).
There is no spreadsheet.

## Steps

1. Run `just check`. Every work item, population, atlas, decision and
   dossier must be well formed, every CL id real in OLS4, and every
   decision must point at a work item. Report any problem; don't fix data
   by hand.
2. Run `just sync-tickets`. Refreshes each filed CL issue's state and
   closing PR from GitHub onto its work item (`new_term_request`), so
   `status` reflects whether the CL maintainers have actually resolved it.
3. Run `just status` and show the curator the report. Point out anything in
   the DATA INTEGRITY WARNINGS section that's new since last time.

## Do not

- Do not invent a work item id. New work items come only from
  `just accept` (a triage candidate) and are numbered for you.
- Do not edit files under `data/` by hand to "fix" a problem. Record a
  decision (`just mark-cap-done`, `just mark-ntr-filed`, `review-proposals`)
  or ask the curator.
