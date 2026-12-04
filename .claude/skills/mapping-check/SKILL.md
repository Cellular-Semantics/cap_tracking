---
name: mapping-check
description: Step 2 of the investigation ladder. For one or more cap_tracking rows, decide whether the CAP label is mapped to the best Cell Ontology (CL) term, taking the annotation at face value, using ontology queries only (no CAP data pulls, no literature). Classifies the mapping as correct-mapping, under-specific, mis-mapping, new-term-needed or unresolved, compares that with the tracker's own class and proposal, writes the result to the row's evidence dossier, and says whether to stop or escalate. Use when asked to check, triage or confirm a row's CL mapping or proposed term, to work through tracker rows cheaply, or before drafting a CAP edit for an under-specific or mis-mapped row.
---

# mapping-check

The cheap, ontology-only step. Most mapping fixes should end here. It answers
one question: **taking the label, markers and rationale at face value, what is
the best CL term, and how does the current mapping relate to it?**

It does **not** decide whether the annotation is right. That is
`annotation-check`. Every verdict from this skill therefore carries the
assumption "annotation taken at face value", unless an earlier step in the
dossier has already settled the annotation.

## Run parameters

```
ROW_IDS   # one or more tracker row_ids
```

Working several rows in one session is cheaper than one at a time (the
ontology skill's setup is paid once), but judge each row independently.

## Rules

- **Read only.** Never write the tracker, never change `action_route` or
  `class`, never post anything. If you disagree with the tracker, say so in
  the dossier. How tracker updates happen is still being agreed with the team.
- **No CAP data pulls and no literature.** If you need them, that is the
  signal to escalate, not to do them here.
- **Never state a CL id from memory.** Every CURIE in the dossier came back
  from a query in this session, with its label read back beside it.
- **Search before you look at the tracker's proposal.** Run your own search
  first, then add the tracker's proposed term and the current term to the
  final comparison. Starting from the proposal can only confirm it.

## Step 0: Preconditions

1. The `map-to-ontology` skill (plugin `onto-mapping`) must be available. If it
   is not, stop and tell the user to run `uv run cs-plugin sync` and restart
   Claude Code. Do not fall back to another method.
2. Check whether the OLS4 MCP is loaded (`mcp__ols4__*` tools). It is optional:
   it adds semantic search. If it is missing, carry on, and say in the dossier
   that semantic search was not run.

## Step 1: Open the dossier

```sh
just gen-evidence ROW_ID     # creates it from the tracker row, or leaves it as is
just evidence ROW_ID         # earlier verdicts, if any
```

Read the header (the row as the tracker records it) and every earlier
section. If an earlier `annotation-check` found the label is something else,
map **what the cells are**, not what the label says, and record
`assumptions: annotation per annotation-check of <date>`.

Rows that describe a group of CAP labels (e.g. `5 RPE labels`,
`VSMC_REN / VSMC_REN+`) need a judgement for each label in the group, or a
clear statement that one term fits all of them.

## Step 2: Find the best term

Load the `map-to-ontology` skill and follow it, from Prepare to Judge, with
ontology `cl`. Build the record from the dossier header:

| Record part | From | `map-to-ontology` tag |
|---|---|---|
| What the label means | label (expand abbreviations; say how), synonyms | the string to search |
| Tissue / organ | atlas, dataset name, labelset | discriminates |
| Markers | markers, canonical markers | discriminates: read against term definitions and logical axioms |
| Rationale, CAP `ontologyAssessment` | free text | discriminates or unexplained |
| Species (human), stage | atlas | validates |

**Semantic search, if the OLS4 MCP is loaded.** Run
`searchClassesWithEmbeddingModel` with `ontologyId: "cl"` and a small
`pageSize` (5–8). Describe the **biology**, not the label: location, tissue
layer, function, key markers. Use a model with `can_embed=true`; check with
`listEmbeddingModels` (as of 2026-09 only `llama-embed-nemotron-8b_pca512`
can embed). Add anything plausible to the shortlist. This is the search that
finds terms named differently from the label, so a `new-term-needed` verdict
without it can be at most `low` confidence.

**Confirm in one call** with the whole shortlist, plus the current term and
the tracker's proposed term:

```sh
$OQ term <current> <best> <tracker-proposed> <runners-up...> -o cl
```

Read `subsumed_by` to see which candidates sit under the current term, and
check none is obsolete.

## Step 3: Classify against the current mapping

<!-- BEGIN GENERATED subset=mapping_check_class header="Class|When" -->
| Class | When |
|---|---|
| `under-specific` | The best term sits under the current term (`subsumed_by` includes it) |
| `mis-mapping` | The best term is on a different branch from the current term; or the current term is obsolete; or it is more specific in the wrong direction (e.g. a lymph-node *medulla ceiling* term for a medullary sinus label) |
| `new-term-needed` | No existing term fits better than the current one, and the semantic search was run |
| `correct-mapping` | The best term is the current term, or the current term is as specific as the row's evidence justifies |
| `unresolved` | Two passes found nothing new and two candidates can't be separated; name them |
<!-- END GENERATED -->

Tell a mis-mapping from a granularity gap explicitly. A mature peripheral
T cell mapped to `thymocyte` is a mis-mapping. A gut fibroblast mapped to
`fibroblast` is a granularity gap (`under-specific`). The first is urgent; the
second is housekeeping.

Then compare with the tracker: does your class and term **agree** with the
row's `class` and `proposed_cl_id`? If not, say exactly where you differ and
why. A disagreement is a useful result, not a failure.

## Step 4: Decide the next step

| Result | `next` |
|---|---|
| `correct-mapping` | `stop` |
| `under-specific`, and the term's definition fits the row's markers and tissue as recorded | `stop` (a CAP edit) |
| `under-specific`, but the term asserts something (location, marker, lineage) the row doesn't show | `annotation-check` |
| `mis-mapping` | `annotation-check` (is it the mapping that is wrong, or the label?) |
| `new-term-needed` | `annotation-check` (a new-term request needs every step); `literature-check` if an annotation-check is already in the dossier |
| `unresolved` | `annotation-check` if the label itself is ambiguous; otherwise `stop` and say a person must decide |

Give the reason in `next_reason`.

## Step 5: Write the section

Append to the dossier (never edit earlier sections):

````markdown
## mapping-check — YYYY-MM-DD

**Read as:** what the label was taken to mean, and from which fields.

**Searches:** the `map-to-ontology` moves used and which answered; the
semantic search query and model, or "not run (OLS4 MCP not loaded)".

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:… | … | under current / other branch / is current | chosen / rejected: reason |

**Why this and not the nearest rival:** one line.

**Against the tracker:** agree / disagree with class `…` and proposal `…`, and why.

```verdict
step: mapping-check
date: YYYY-MM-DD
verdict: <class>; <CURIE label> <relation to the current mapping>
confidence: <low|med|high>
confidence_reason: <why>
assumptions: annotation taken at face value
next: <stop | annotation-check | literature-check>
next_reason: <reason>
term: <CURIE label, or none>
class: <class>
data: none (ontology queries only)
versions: <onto-mapping and onto-query versions; OLS4 embedding model, or not run>
```
````

The verdict block format is in `docs/evidence_dossiers.md`. Finish with:

```sh
just evidence --check
```

and fix any problem it reports. Then give the user a short table: row, class,
term, agrees with tracker (yes/no), next.
