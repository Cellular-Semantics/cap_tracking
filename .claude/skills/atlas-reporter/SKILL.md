---
name: atlas-reporter
description: Gather the evidence for a Human Reproductive System Cell Atlas (HRCA) work item from the Atlas-reporter project (Cellular-Semantics/Atlas-reporter, branch HCA_reproductive_atlas_v1), the stand-in for CAP data while that atlas is not on CAP. Pulls, at one pinned commit, the atlas labels behind the tracker's label, the authors' positive and negative markers, what the source atlases called the same cells, organ and stage, subatlas concordance, Atlas-reporter's own triage, candidate and priority notes, matching preprint paragraphs, and which source papers have text or supplements; then writes a partial annotation-check section into the evidence dossier. Use before drafting or finishing any HRCA new-term request or CL-change ticket, when reviewing an HRCA term or a CL PR on one, or when asked to check the Atlas-reporter branch, files or papers for a reproductive atlas label.
---

# atlas-reporter

The reproductive atlas has no CAP project, so `cap-degs`,
`cap-gene-expression` and `cap-feedback` can't be used on it. Atlas-reporter
built the next best thing from the atlas h5ad, its preprint and its
supplements. This skill reads it for one work item, the same files curators
were reading by hand (dossiers 078-095 show the result).

It is **evidence gathering, not a verdict on the term.** It writes a
*partial* annotation-check: label context, markers and cross-atlas
agreement, but no expression data. Anything that will leave this repo still
needs the literature-check.

## Run parameters

```
ROW_IDS   # one or more HRCA work items, e.g. 078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial
```

## Rules

- **Read only.** Never writes the tracker, never posts to GitHub. The
  dossier section is the output.
- **Never state a CL id from memory.** Atlas-reporter's files carry CL ids;
  check every one you repeat with OLS4 (`mcp__ols4__*`): exists, not
  obsolete, current label. Its CAS is a first-pass mapping and has had
  outright errors (its own `cl_mapping_triage.md` §1).
- **Atlas-reporter is a secondary source.** Its summaries, rationales and
  "subatlas verdicts" are someone's reading, not evidence. Quote the
  underlying table (with its counts) or the paper, not the summary. A claim
  from a source paper is cited only after you have read it in that paper
  (`paper-access`, or ASTA snippets for the passage), as the
  literature-check requires.
- **Cite the commit.** Every section names the Atlas-reporter commit it
  read. The branch moves; a dossier must say what it saw. Put it in the
  verdict's `versions` as `Atlas-reporter commit {sha7}`: the tracker's
  checks look for exactly that, and warn on an unfiled request draft for
  this atlas whose dossier has no such annotation-check.

## Step 0: Read the dossier

`reports/human-reproductive-system-cell-atlas/evidence/{ROW_ID}.md`. If there
is none, start one with `just gen-evidence {ROW_ID}`.

If it already has an Atlas-reporter section, note its commit. Step 1 tells
you whether the branch has moved since; if it hasn't, say so and stop
unless the user wants a fresh read.

## Step 1: Pull

```sh
just atlas-reporter {ROW_ID}                     # the branch's latest commit
just atlas-reporter {ROW_ID} --commit 52cb43d    # repeat an earlier pull
```

In the sandbox, `just` isn't installed: run
`.githooks/py -m cap_tracking atlas-reporter {ROW_ID}` instead.

It writes, under
`reports/human-reproductive-system-cell-atlas/raw/{ROW_ID}/atlas_reporter_{sha7}/`
(gitignored):

| File | What |
|---|---|
| `digest.md` | Everything below, as tables, for reading |
| `extracts.json` | The same rows in full, for counts the digest leaves out |
| `preprint.txt` | The atlas preprint as numbered paragraphs (¶n), for searching |

How it finds the atlas's labels: the tracker's `label_name` is
`proposed_label` in Atlas-reporter's `reports/cl_new_term_candidates.tsv`,
whose `atlas_labels` lists them (e.g. `L4:Epi_EndoGlandFun_Prof`). If the
digest says there is no row, the names have drifted: find the row by hand,
tell the user, and stop.

## Step 2: Read it, in this order

1. **Atlas labels and their CL mapping in the CAS.** Which labels, how many
   cells, what CAS maps them to and with what match type.
2. **Candidate row.** The proposed parent, rationale, notes, and
   `location_evidence` / `location_note` (Organ_part shares). Treat the
   rationale as a hypothesis to test, not a finding.
3. **Author markers** (Supplementary Table 2B), positive *and negative*.
   Compare them with the term's definition (or the draft's). Look for
   symbols that are not HGNC symbols (dossier 078 found `C2CDA2`).
4. **What the source atlases called the same cells.** The share column
   ("6,132/6,570 (93%)") is the strongest thing here: it says which
   published cell type these cells are. A study marked `tentative` in the
   paper table is a weaker match; say so.
5. **Subatlas concordance** (purity and coverage), **organ** and
   **developmental stage.** Does the location or stage in the term's name
   match where the cells came from?
6. **Mapping revisions, research priorities, triage notes.** Anything
   Atlas-reporter flagged about these labels, including errors in its own
   build (report those for its maintainers, not as atlas facts).
7. **Preprint.** The digest lists paragraphs that name a label, synonym or
   two of the term's words. That list is a shortlist, often noisy: read
   each and keep only those about these cells. Then search `preprint.txt`
   for the markers and the cell type's own words; the preprint names cell
   types in prose ("the functionalis layer of the endometrium"). Cite as
   "Cohen et al. 2026, doi:10.64898/2026.06.10.731198, ¶n" (or the figure
   or Extended Data number the paragraph gives).
8. **Source papers that annotated these cells.** Which papers' cell types
   overlap, how many cells each, whether Atlas-reporter has the paper's text
   indexed or its supplements. These are the papers to read first in the
   literature-check; fetch them with `paper-access`
   (`retrieve-supplements` for tables).

## Step 3: Write the dossier section

Append, newest last (format: `docs/evidence_dossiers.md`):

````markdown
## annotation-check — {today}

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `{sha7}`, folder
`projects/HCA_reproductive_atlas_v1`).

**What the source atlases called the same cells** — a table: atlas label,
then each source study's label with "n/total (%)".

What this adds: location, lineage or state claims it supports or
contradicts; anything mixed in (other cell types' labels at > 5%).

**Atlas markers** — positive and negative, and how they sit with the
definition.

**Nothing else in the Atlas-reporter files bears on this term.** Checked:
list what was read and found empty, so the next person needn't.

```verdict
step: annotation-check
date: {today}
verdict: supported | supported in part | not supported | mixed; one sentence on why
confidence: low | med | high
confidence_reason: the shares behind it, and that no expression data was read
assumptions: Atlas-reporter's label-match tables taken as correct; <source> labels taken at face value
next: literature-check   (or annotation-check, to finish with expression data once on CAP)
next_reason: what is left to check, and where
term: as the dossier's last verdict had it, or the CL id checked in OLS4 this session
class: new-term-needed (or as settled)
data: reports/human-reproductive-system-cell-atlas/raw/{ROW_ID}/atlas_reporter_{sha7}/
versions: Atlas-reporter commit {sha7}; OLS4 MCP
```
````

Then run `just evidence --check` (sandbox:
`.githooks/py -m cap_tracking evidence --check`).

## Step 4: Hand off

Say in a few lines what the section means for the ticket:

- **Drafting a new-term request** (`draft-github-issue`): the markers and
  the source-atlas match go into the definition and "Additional notes"; the
  location basis feeds its Step 4b (Organ_part shares are rank 4, annotation
  only, unless a paper places the cells).
- **Reviewing a CL PR or CLARA review**: which uncertain items the files
  answer, and with what.
- **Disagreement**: if the files contradict the tracker's proposal or an
  earlier verdict, say so plainly in the section; don't edit earlier
  sections.
