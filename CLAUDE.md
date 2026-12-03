# cap_tracking

Improves the Cell Ontology (CL) annotation of Human Cell Atlas datasets on CAP
(celltype.info): find what is wrong, fix mappings on CAP, and request new CL
terms. See `README.md` for the goals and setup, and
`docs/reconciliation_plan.md` for work in progress.

## Language

Plain English. Short sentences. No jargon where a common word will do.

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

Each step writes to the row's evidence dossier,
`reports/{atlas}/evidence/{row_id}.md`, and ends with a `verdict` block (format
in `docs/evidence_dossiers.md`). Read the dossier before starting a step;
check it with `just evidence --check` after.

Never state a CL term id from memory. Check it with OLS4 (`mcp__ols4__*`):
that it exists, is not obsolete, and sits where you think it does.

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
- Raw outputs go under `reports/{atlas}/raw/{row_id}/` (gitignored).

## The tracker

- The tracker is the records under `data/`: work items (`data/work_items/`,
  what we're doing), populations (`data/populations/`, what CAP says, per
  label and dataset), atlases (`data/atlases/`), and the append-only
  decisions log (`data/decisions.jsonl`, who decided what and why). There
  is no spreadsheet: `data/archive/findings_tracker.xlsx` is a retired,
  read-only copy; nothing reads it.
- Change records only through the CLI (`just ...`): `accept` adds work
  items, `sync-cap` and `sync-tickets` refresh cached facts, and
  `mark-cap-done`, `mark-ntr-filed` and `review-proposals` record decisions.
  Never edit `data/` by hand or with an ad hoc script, and never edit or
  delete a line of `decisions.jsonl`.
- Never post to GitHub or edit CAP. Draft; a curator posts or edits by hand and
  records it (`mark-ntr-filed`, `mark-cap-done`).

## Schemas come first

- The LinkML schemas in `src/cap_tracking/schemas/` are the only place a
  field, an allowed value or a rule is defined.
- Everything in `src/cap_tracking/generated/`, and every
  `<!-- BEGIN GENERATED -->` block in a skill or doc, is built from them by
  `just generate`. Never edit those by hand, and never retype a list of
  allowed values in code or a skill: import it from
  `cap_tracking.generated.vocab`, or add a subset to the schema and a
  generated block to the skill.
- After changing a schema, run `just generate`. The pre-commit hook
  (`just install-hooks`, once per clone), the tests and CI all fail on drift.
- `just check` runs every format and fact check (CL ids in OLS4, verdict
  data paths, decisions append-only). The edit hook, pre-commit and CI run
  the same checks (`cap_tracking.checks`), so a pass here means a pass there.

## Developing this repo

How the schemas, generated code, checks, hooks and CI fit together, and
the rules for changing them:

@docs/development.md

## Other work in this repo

The HMBA ASTA query tracker (`data/HMBA_ASTA_query_tracker.xlsx`,
`asta_runs/`, `run_asta.py`) has its own rules. Read
`docs/hmba_asta_tracker.md` before touching any of it.
