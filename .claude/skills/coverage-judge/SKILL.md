---
name: coverage-judge
description: Judge the cell sets a coverage sweep left unjudged. For each label on an HCA atlas on CAP, decide whether CAP's CL term is exact, whether a better existing term exists, whether CL needs a new term (a real type or a state), or whether the label is not a single cell type. Works from reports/coverage/raw/<date>_to_judge.tsv, ontology lookups only, and records the result with `coverage-judge`. Use when asked to run, finish or update the CL coverage sweep, to judge coverage, or after `coverage-sweep` lists cell sets to judge.
---

# coverage-judge

The judgement half of the coverage sweep (`src/cap_tracking/coverage.py`).
`coverage-sweep` does everything mechanical: it reads every HCA dataset on
CAP, merges labels into cell sets, keeps every saved judgement whose CAP
term hasn't changed, judges a label exact by rule when its name is its CL
term's name, and lists the rest. This skill judges the rest.

It is step 2 of the ladder (a mapping check), done in bulk: **each label is
taken at face value**. No expression data, no literature, no CAP pulls
beyond what the sweep already read.

## Run parameters

```
TO_JUDGE   # reports/coverage/raw/<date>_to_judge.tsv, from the latest sweep
ATLASES    # optional: only these atlas ids
```

## Rules

- **Never state a CL id from memory.** A `better_cl_id` must come back from
  an OLS4 query in this session, with its current name written beside it in
  `better_cl_term`. `coverage-judge` checks every one in OLS4 and writes
  nothing if any is wrong.
- **Write only through the CLI.** Fill in the TSV's judgement columns and
  run `coverage-judge`. Never edit `data/coverage/` by hand.
- **Judge what CAP says now.** Each row carries CAP's term (`cap_cl_id`). The
  judgement is about that term. If a work item proposes a better one, still
  judge CAP's term: the dashboard counts the proposal on its own.
- **Ignore species.** A human label on a term with no species is fine.
  Stage is not ignored: "RPE_Fetal" on the adult RPE term is
  `need_new_term`.
- **Context counts.** "Artery" in an endothelial dataset means endothelial
  cell of artery.
- **Be consistent within an atlas.** Judge a labelset's siblings together,
  so the same kind of label gets the same answer.

## Step 1: Read the list

Open `TO_JUDGE`. Useful columns, beside the label and CAP's term:

- `name_match_id`, `name_match_term`, `name_match_relation`: a CL term whose
  name or synonym matches the label exactly, and where it sits relative to
  CAP's term (`under-current`: more specific, so often `better_term_exists`;
  `other-branch`: CAP's term may be wrong).
- `curator_term_exists = false`: the authors said CL has no term.
- `ontology_assessment`, `markers`, `synonyms`: what the authors wrote.
- `other_cap_cl_ids`: datasets disagree; judge `cap_cl_id` and say so in
  the note.
- `was`: the old judgement, when CAP changed its term since.

## Step 2: Judge each cell set

Give one category:

<!-- BEGIN GENERATED subset=coverage_categories header="Category|When" -->
| Category | When |
|---|---|
| `exact` | CAP's CL term means the same cell type as the label, ignoring species. The label's tissue or dataset context counts (e.g. "Artery" in an endothelial dataset is endothelial cell of artery). |
| `better_term_exists` | CL already has an exact term, but CAP uses a wrong or broader one (copy errors on CAP included). Give it in better_cl_id. |
| `need_new_term` | CL has no exact term. Includes marker-named and numbered clusters, cell states, and labels that differ from their term only by stage (e.g. fetal). Say which kind in new_term_kind. |
| `not_a_single_type` | Unknown, low quality, a mix of types ("NK/T Cells"), several types in one label ("ML_Cone"), or a state only ("Cycling"). |
<!-- END GENERATED -->

For `need_new_term`, also give `new_term_kind`:

<!-- BEGIN GENERATED subset=new_term_kinds header="Kind|When" -->
| Kind | When |
|---|---|
| `type` | A real cell type CL lacks and should have. |
| `state` | A state, or a cluster below the level CL models (marker-named subclusters of a type CL has, activated or cycling states, numbered subclusters). |
| `unsure` | Can't tell at step 2. |
<!-- END GENERATED -->

How to decide, cheapest first:

1. **Is CAP's term already exact?** Read its name and, if unsure, its
   definition (`mcp__ols4__fetch`). Most labels stop here.
2. **If not, is there an exact term?** Search OLS4 for the label's meaning
   (`mcp__ols4__searchClasses`, ontology `cl`), and look under CAP's term
   (`mcp__ols4__getChildren` / `getDescendants`). A hit must mean the same
   cell type, not just share words. Found one: `better_term_exists`, with its
   id and current name.
3. **Nothing exact:** `need_new_term` with its kind, or
   `not_a_single_type`.

Write a short `judgement_note` wherever the answer isn't obvious from the
label and the term: what the better term is for, why it is a state, which
datasets disagree.

## Step 3: Record it

```sh
just coverage-judge reports/coverage/raw/<date>_to_judge.tsv --who Claude
```

Only rows with a `category` are recorded; leave a row blank to skip it.
If it reports problems, nothing was written: fix the rows and run it again.
It prints the coverage table when it's done, and the dashboard's Progress
tab shows the new counts.

## Step 4: Hand over

Say how many cell sets were judged, list every `better_term_exists` (these
are cheap mapping fixes: candidates for `just accept` after a triage), and
say that the judgements are Claude's at step 2, not a curator's.
