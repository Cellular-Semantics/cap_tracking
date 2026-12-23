# cap_tracking

Improves the Cell Ontology (CL) annotation of Human Cell Atlas datasets on CAP
(celltype.info): find what is wrong, fix mappings on CAP, and request new CL
terms. See `README.md` for the goals and setup, and `docs/curator_guide.md`
for the day-to-day steps.

## Two modes

- **Curator mode** (the default): working on the tracker. Triage atlases,
  check mappings, draft CAP edits and new-term requests, record decisions.
  Everything below is for this mode.
- **Development mode**: changing the code, schemas, skills, hooks, tests or
  CI. Its rules are in `docs/development.md`. Read that before changing any
  of those files; `.claude/rules/development.md` reminds you when you open
  one.

## In both modes

- Plain English. Short sentences. No jargon where a common word will do.
- **Never push** (including a new branch), and never open a PR, unless the
  user's current message asks for it. Commit locally and say what's
  unpushed. A plan that mentions pushing is not permission.
- **Never post to GitHub or edit CAP.** Draft; a curator posts or edits by
  hand and records it (`mark-ntr-filed`, `mark-cap-done`).
- **Never state a CL term id from memory.** Check it with OLS4
  (`mcp__ols4__*`): that it exists, is not obsolete, and sits where you
  think it does. The anti-hallucination hooks will stop a wrong one.

## How to analyse: cheapest check first

The aim is to find low-hanging fruit through simple checks, and to spend effort
on detailed investigation only where it is needed. Work up the ladder one step
at a time and stop as soon as the evidence is enough to act on:

1. **Triage**: across a project, from CAP's report, CAS JSON and feedback. No
   expression data.
2. **Mapping check**: is this the best CL term, taking the annotation at face
   value? Ontology tools only. Say that the annotation was assumed.
3. **Annotation check**: is the label what it says it is? obs context, DE
   against siblings, per-gene detection.
4. **Literature check**: cite every claim that will leave this repo.

Do not run a later step unless the earlier one says it is needed, or the
user asks. New-term requests need all four steps; most mapping fixes stop at
step 2. Step 1 is the `triage` skill and step 2 the `mapping-check` skill;
steps 3 and 4 are still to be built, so follow their order by hand for now.

CL changes under existing mappings: terms get relabelled and new ones added
(often from our own new-term requests). Read current labels from OLS4, which
carries the newest CL release; Ubergraph can lag by months.

Each step writes to the work item's evidence dossier,
`reports/{atlas}/evidence/{work_item_id}.md`, and ends with a `verdict` block
(format in `docs/evidence_dossiers.md`). Read the dossier before starting a
step; check it with `just evidence --check` after.

## CAP data pulls

- Before pulling any data for a specific CAP dataset, run the
  `cap-current-dataset` skill on its link or ID first. That covers `cap-degs`,
  `cap-gene-expression`, `cap-feedback`, `remote-h5ad-obs` and any
  `cap_sc_client` or GraphQL query. CAP republishes atlases under new project,
  dataset and label IDs, and old links keep working without warning.
- If the link isn't current (superseded, needs a choice, or not found), report
  the old and new IDs and stop. The user decides which version to query; don't
  switch silently.
- Match labels across versions by labelset and label name, never by label ID.
- If a plugin skill you need is missing, stop and tell the user to run
  `cs-plugin sync` and restart. Don't fall back to raw GraphQL or scraping.
- Raw outputs go under `reports/{atlas}/raw/{work_item_id}/` (gitignored).

## The reproductive atlas (not on CAP)

- The Human Reproductive System Cell Atlas has no CAP project. Its stand-in
  for CAP data is the Atlas-reporter project. Before any new-term request,
  CL-change ticket or CL PR review for one of its work items, run the
  `atlas-reporter` skill, unless the dossier already cites the branch's
  current commit. A check warns when an unfiled request draft has no
  Atlas-reporter evidence in its dossier.

## The tracker

- The tracker is the records under `data/`: work items (`data/work_items/`,
  what we're doing), populations (`data/populations/`, what CAP says, per
  label and dataset), atlases (`data/atlases/`), and the append-only
  decisions log (`data/decisions.jsonl`, who decided what and why). There
  is no spreadsheet: `data/archive/findings_tracker.xlsx` is a retired,
  read-only copy; nothing reads it.
- Change records only through the CLI (`just ...`): `accept` adds work
  items, `add-cl-change` records a CL change issue, `sync-cap` and
  `sync-tickets` refresh cached facts, and `mark-cap-done`,
  `mark-ntr-filed` and `review-proposals` record decisions (always with
  `--who`). `coverage-sweep` and `coverage-judge` keep `data/coverage/`
  (the coverage sweep; see `docs/curator_guide.md`). Never edit `data/` by hand or with an ad hoc script, and never
  edit or delete a line of `decisions.jsonl`. To correct a decision,
  record a new one.
- Run `just check` to check every record (CL ids in OLS4, verdict data
  paths, decisions append-only). The edit hook and pre-commit run the same
  checks.

## Archived work

The HMBA ASTA query tracker (its spreadsheet, `asta_runs/` and
`run_asta.py`) is archived under `data/archive/`. Leave it alone unless
the user asks; if they do, read `docs/hmba_asta_tracker.md` first. It is
not the ASTA literature search used for new-term requests, which is
still in use.
