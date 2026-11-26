---
name: triage
description: Step 1 of the investigation ladder. Sweep every cell label in one or more CAP (celltype.info) atlases for Cell Ontology (CL) mapping problems using only cheap evidence — CAP's own export, one batched exact-name search against CL, and community feedback — and write a prioritised candidates file of what to fix, with no expression data and no literature. Finds mappings that are vague or on the wrong branch, labels whose requested new CL term now exists, curator new-term requests, and corrections already filed as feedback. Use when asked to triage, sweep, survey or look for low-hanging fruit in an atlas, project or consortium, or to check whether tracked new-term requests have since been added to CL.
---

# triage

The broad, shallow step. It looks at **every label in an atlas** and decides
which ones are worth anyone's time, and in what order. The aim is
low-hanging fruit: fixes that need no expression data and no literature.

It never decides a fix on its own. Each candidate gets a provisional class and
a suggested next step; `mapping-check` and the steps after it confirm or
overturn it.

## Run parameters

```
ATLAS   # a project name, or one or more CAP dataset URLs
```

## Rules

- **Never write the tracker.** Output is a candidates file. Which candidates
  become tracker rows, and how, is being agreed with the team.
- **No expression data, no literature, no `map-to-ontology` deep dives.** If a
  label needs them, that is its next step, not this one. Budget about a minute
  of thought per flagged label.
- **Every CL id comes from a query in this session** (the label table, or an
  `oq` call), never from memory.

## Step 0: Find the current datasets

1. Resolve the atlas to dataset URLs with `cap-datasets`
   (`cap datasets --name …` or `--project-name …`).
2. Run `cap-current-dataset` on each. Use only current versions; if a link is
   superseded, report it and use the current one only with the user's
   agreement.
3. Many projects publish an "All Cells" dataset plus lineage datasets carrying
   the same labels. Prefer the All Cells dataset; add lineage datasets only for
   labels it lacks.

## Step 1: Build the label table

```sh
just triage-labels <dataset URL> [<dataset URL> ...]
```

This writes `reports/triage/raw/<date>_<ids>.labels.tsv` (gitignored): one row
per label with its current mapping, CAP's markers, rationale and
`ontologyAssessment`, the result of an exact-name search against CL, and
**signals**. It reads the tracker only to fill `tracker_rows` (a name match:
a hint, not a fact).

CAP's export is cached under `reports/triage/raw/cas/`, one file per dataset.
A re-run uses the cached copy and prints its date. If CAP may have changed
since then (for example, after a CAP edit), add `--refresh` to download it
again.

Read the printed warnings. The usual one is that OLS4 holds a newer CL
release than Ubergraph; the tool then checks new terms against OLS4's
hierarchy, but treat `unknown` relations as unchecked.

| Signal | Means | Look at |
|---|---|---|
| `name-matches-other-term:under-current` | CL has a term named like the label, under the current mapping | Probably `under-specific`; often a new term CL has added since |
| `name-matches-other-term:other-branch` | A term named like the label sits elsewhere | Possible `mis-mapping`, or a synonym false match |
| `name-matches-other-term:above-current` / `:unknown` | Odd or unchecked | Read both terms |
| `mapped-to-category` | Mapped only to its broad category although the label is more specific | `under-specific` or `new-term-needed` |
| `curator-says-no-term` | CAP's curators said no suitable term exists | A new-term request; check whether one now exists |
| `has-assessment` | Curators wrote to the ontology in `ontologyAssessment` | Read it: often a ready-made new-term request or a question for CL |
| `current-not-found` | The mapped term isn't in CL (obsolete or a typo) | `mis-mapping`, high priority |
| `current-newer-than-ubergraph` | The mapped term is in OLS4 but not yet in Ubergraph: only in the newest CL release | Fine; note only |
| `no-mapping` | No CL term at all | Candidate unless deliberately unmapped |
| `no-markers`, `no-rationale` | Weak evidence behind the label | Lowers confidence; not a candidate on its own |

## Step 2: Check community feedback

```sh
cap feedback <dataset URL> --format text
```

(`cap-feedback` skill.) A `refine` entry proposing a specific term is a
correction already filed and not applied: a candidate with the work done.
Record feedback in the `feedback` column so nobody rediscovers it. If the
team's automated feedback review has already recorded this dataset, use that
instead of repeating it.

## Step 3: Judge each flagged label

For every label with a signal other than `no-markers` / `no-rationale` /
`current-newer-than-ubergraph`, decide:

1. **Is it a candidate?** Dismiss false matches with a reason. For example, an
   exact hit through a synonym that names a different cell (a fetal cell type
   for an adult label) is dismissed, not a mis-mapping.
2. **Provisional class**, using `mapping-check`'s vocabulary:
   `under-specific`, `mis-mapping`, `new-term-needed`, `unresolved`.
3. **Status** against the tracker:

   | Status | When |
   |---|---|
   | `new` | Not in the tracker |
   | `tracked-needs-update` | In the tracker, but what the tracker says is now out of date (e.g. its new-term request has become a CL term, so the row now needs a CAP edit) |
   | `tracked` | In the tracker and still accurate |
   | `dismissed` | Not a real problem; give the reason |

4. **Priority**:

   | Priority | When |
   |---|---|
   | `high` | Wrong branch or obsolete term; a tracked new-term request that CL has now added (the fix is a CAP edit, and the loop closes); a correction already filed as feedback |
   | `med` | A specific CL term exists under the current one (`under-specific`, exact name match) |
   | `low` | Needs a new term or more work before anything can be filed |

   Within a priority, more cells (`n_cells`) first.

5. **Next step**: `mapping-check` for almost every candidate; `stop` for
   `dismissed` and `tracked`.

## Step 4: Write the candidates file

`reports/triage/<date>_<atlas-slug>.candidates.tsv`, committed. Tab-separated,
one row per label judged (dismissed ones included, so the record shows they
were looked at):

| Column | Content |
|---|---|
| `id` | `T001`, `T002`, … within the file |
| `atlas`, `project_id`, `dataset_ids`, `labelset`, `label`, `n_cells` | From the label table |
| `current_id`, `current_term` | The current mapping |
| `proposed_id`, `proposed_term` | Your provisional best term, or empty |
| `class` | Provisional class (above) |
| `status` | `new` / `tracked-needs-update` / `tracked` / `dismissed` |
| `priority` | `high` / `med` / `low`, empty if dismissed |
| `signals` | Copied from the label table |
| `tracker_rows` | Confirmed tracker row ids (check the name hint) |
| `feedback` | Feedback already filed, if any |
| `next` | `mapping-check` or `stop` |
| `notes` | One or two sentences: why |

Then give the user a short summary: counts by status and priority, and the
`high` candidates by name. Point out every `tracked-needs-update`: those are
changes the team should make to the tracker.
