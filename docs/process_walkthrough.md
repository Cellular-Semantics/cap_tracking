# How a finding moves through cap_tracking: a walkthrough

> **Superseded on 2026-12-03.** The spreadsheet and `data/findings/` described here are retired;
> the tracker is now work items, populations and atlases under `data/`. See
> [`docs/development.md`](development.md) and the README. Kept as design history.

For anyone new to the repo. It follows four real tracker rows through the
whole process, from first spotting a problem to the fix on CAP or in the Cell
Ontology (CL).

> **The rows are real. Example A is a real run; the results in B–D are
> illustrative.** Some CL
> ids come from the tracker or from earlier analysis in `cap-report-hacking`,
> and none has been checked in a real run. Measurements from that earlier
> analysis are marked as such; anything in `<angle brackets>` is a
> placeholder. The verdict format is described in
> [`evidence_dossiers.md`](evidence_dossiers.md).

---

## The big picture

We look for CAP cell types mapped to the wrong Cell Ontology term, or to one
that is too vague, and fix them: by an edit on CAP, or by asking CL for a new
term.

Investigation goes up a **ladder**. Each step costs more than the one before,
so we stop as soon as we know enough:

| Step | Asks | Uses | Cost |
|---|---|---|---|
| 1. Triage | Across a whole atlas: what looks wrong? | CAP's exports, ontology hierarchy | Minutes per atlas |
| 2. Mapping check | Taking the label at face value, is this the best CL term? | Ontology queries only | Minutes per row |
| 3. Annotation check | Are these cells what the label says? | CAP expression data | Up to an hour per row |
| 4. Literature check | Can we cite every claim we'll make in public? | Papers | Hours per row |

Four places hold information:

| Where | What | Who writes it |
|---|---|---|
| `data/findings_tracker.xlsx` | One row per finding: what's wrong, what to do, how far along | People (Excel) and the CLI |
| `reports/{atlas}/evidence/{row_id}.md` | **The dossier**: why we think so, step by step | The step skills |
| `reports/{atlas}/raw/{row_id}/` | Raw data behind the dossier (DE tables etc.); not committed | The step skills |
| `reports/{atlas}/cap_edit_notes/`, `cl_term_requests/` | Drafts of the actual fix | The CLI and drafting skills |

The tracker says **what** to do. The dossier says **why**.

---

## Example A: triage finds something new (a real run)

This one is real: the first triage run, on the gut atlas, 2026-11-18.

**Starting point:** the tracker has a new-term request for the gut label
`Mid Crypt Colonocytes` (row 068, filed with CL). Nobody has looked at the gut
atlas since.

You ask Claude to triage the gut atlas. The `triage` skill:

1. finds the current gut dataset and checks the link is current;
2. builds a table of every label (`just triage-labels <dataset URL>`) from CAP's
   own export, with one batched name search against CL and the current label
   of every mapped CL term;
3. reads the CAP feedback on the dataset;
4. judges each flagged label, and writes a **candidates file**, not tracker
   rows.

It runs no expression analysis and reads no papers. The whole run took a few
minutes for 93 labels; 22 were flagged.

`reports/triage/2026-11-18_hgca.candidates.tsv` (one row, shown as a list)

```
id            T002
label         Mid Crypt Colonocytes        (5431 cells)
current       CL:1000347 colonocyte (now 'crypt top colonocyte')
proposed      CL:0019042 mid crypt colonocyte
class         mis-mapping
status        tracked-needs-update
priority      high
signals       curator-says-no-term has-assessment mapped-to-category
              term-relabelled-in-cl name-matches-other-term:other-branch
tracker_rows  068_gut_mid-crypt-colonocytes
next          mapping-check
notes         The new-term request in row 068 is now CL:0019042. CL has
              relabelled the current CL:1000347 'crypt top colonocyte', so the
              mapping now claims crypt-top cells. Row needs to become a CAP edit.
```

Two things happened in CL's 2026-11-13 release, and triage caught both:

- **Our new-term request worked.** CL added `CL:0019042 mid crypt colonocyte`.
  The tracker still says "waiting on CL".
- **The existing mapping changed meaning.** CL relabelled `CL:1000347` from
  "colonocyte" to "crypt top colonocyte". CAP still maps `Mid Crypt Colonocytes`
  to it, so the atlas now says these cells are crypt-top colonocytes. Nobody
  edited anything on CAP; the ontology moved underneath it.

`priority: high` because a mapping is now wrong and the fix is a simple CAP
edit. The same run found the same pattern for colonocyte progenitors,
enterocyte progenitors and mid villus enterocytes, and new candidates not in the
tracker at all (e.g. `CD4 Tfr` → `T follicular regulatory cell`).

**Then a person decides** what to do with each candidate. A
`tracked-needs-update` row is a change to an existing tracker row (here:
switch row 068 from a new-term request to a CAP edit). A `new` candidate may
become a tracker row. How both happen is still being agreed with the team.
Either way, the next step for the row is `mapping-check`, which confirms the
proposed term before any CAP edit is drafted.

---

## Example B: a quick check that stops at step 2, and corrects the tracker

**Row `055_kidney_vsmc-ren-vsmc-ren`.** The kidney atlas has two labels,
`VSMC_REN` and `VSMC_REN+`: vascular smooth muscle cells that make renin. Both
are mapped to `CL:0000359 vascular associated smooth muscle cell`. The tracker
calls this a `mis-mapping` and proposes `CL:0000648 kidney granular cell`, with
a CAP edit as the fix.

**1. Start the dossier**

```sh
just gen-evidence 055_kidney_vsmc-ren-vsmc-ren
```

This fills the header from the tracker row: both CAP links, markers (REN;
canonical ACTA2, MYH11, TAGLN, CNN1, PDGFRB), CAP's synonym "granular cell",
CAP's own `ontologyAssessment`, and the tracker's evidence and notes.

**2. Run the mapping check.** Ask Claude: "mapping-check row 055". The skill:

- reads both labels as "kidney vascular smooth muscle cell that makes renin",
  and decides one term fits both;
- searches CL by name (`renin secreting cell`, `juxtaglomerular cell`,
  `granular cell`, …) and with a semantic search describing the biology;
- compares the candidates in one table, including the current term, the
  tracker's proposal and CAP's own suggestion (`CL:1001066`);
- classifies the result and decides whether to stop.

The comparison shows that **CL changed under the tracker's feet.** In the CL
release the tracker was written against, `CL:0000648` was "kidney granular
cell" and sat outside the vascular smooth muscle branch, so "mis-mapping" was
right. In the 2026-11-13 release it is "juxtaglomerular granular cell" and
sits under a new term, `CL:0019004 renin secreting kidney vascular associated
smooth muscle cell`, which sits under the current mapping. So the mapping is
now under-specific, not wrong, and `CL:0019004` says exactly what the row
shows, without the extra location claim `CL:0000648` makes.

**The finished dossier:** [`reports/kidney/evidence/055_kidney_vsmc-ren-vsmc-ren.md`](../reports/kidney/evidence/055_kidney_vsmc-ren-vsmc-ren.md).
Its verdict block:

```verdict
step: mapping-check
date: 2026-11-19
verdict: under-specific; CL:0019004 renin secreting kidney vascular associated
  smooth muscle cell sits under the current CL:0000359 vascular associated
  smooth muscle cell (CL 2026-11-13). One term fits both VSMC_REN and
  VSMC_REN+.
confidence: med
confidence_reason: the semantic and lexical searches agree, and the definition
  matches the labels and markers. The placement holds only in the 2026-11-13
  release; in 2026-06-08 CL:0000648 was outside the VSMC branch and CL:0019004
  appears absent.
assumptions: annotation taken at face value
next: stop
next_reason: CAP edit to CL:0019004, once it is confirmed that CAP's CL
  version has it. CL:0000648 instead would need an annotation-check for the
  JG location.
term: CL:0019004 renin secreting kidney vascular associated smooth muscle cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```

`next: stop`. No expression data or papers were needed: a few ontology queries
were enough, which is the point of checking cheaply first.

**3. Act on it.** The dossier disagrees with the tracker's class, so a person
updates the row (how that is done is being agreed with the team). Once the row
proposes `CL:0019004`, the fix uses the existing tools:

```sh
just gen-cap-note 055_kidney_vsmc-ren-vsmc-ren   # checklist for the curator
# the curator logs into CAP and changes the mapping by hand
just mark-cap-done 055_kidney_vsmc-ren-vsmc-ren  # tracker: comment_status -> done
```

Cost: one short session. Most rows should take about this long.

**A check that doesn't stop.** Row `011_optic-nerve_fibro-sclera`
(`Fibro_sclera`, mapped to `fibroblast`) also corrects the tracker, but goes
on. The tracker proposes `CL:0000347 scleral cell`, which in CL is not a
fibroblast at all: it sits directly under `eukaryotic cell`. No CL term is both
a fibroblast and part of the sclera, so the verdict is `new-term-needed`, and a
new-term request needs every step (`next: annotation-check`). See
[`reports/optic-nerve/evidence/011_optic-nerve_fibro-sclera.md`](../reports/optic-nerve/evidence/011_optic-nerve_fibro-sclera.md).

---

## Example C: escalation that changes the answer

**Row `074_gut_contractile-pericytes`.** The gut atlas has a label
`Contractile Pericytes` mapped to `pericyte`. CAP's curators asked for a new
"contractile pericyte" term. The tracker currently says `new-term-rejected`,
route `skip`.

This example shows why the ladder matters. A cheap check alone would give the
wrong answer.

**Step 2: mapping check.** It finds no CL term for a contractile pericyte, so
its verdict is `new-term-needed`. But a new-term request needs every step, so
it doesn't stop:

```verdict
step: mapping-check
date: 2026-11-20
verdict: new-term-needed; no CL term for a contractile subtype of pericyte;
  CL:0000669 pericyte is the closest
confidence: med
confidence_reason: lexical and semantic search both found nothing more specific
assumptions: annotation taken at face value
next: annotation-check
next_reason: a new-term request needs it; label makes two claims
  (pericyte AND contractile) to test separately
term: CL:0000669 pericyte
class: new-term-needed
```

**Step 3: annotation check.** Now we test what the label claims, using CAP's
expression data:

1. Check the CAP link is current (`cap-current-dataset`).
2. Read the context from obs: tissue, donors.
3. Run DE against the sibling labels, in both directions.
4. Check the detection rate (`pct_detected`) of the genes that matter.

```verdict
step: annotation-check
date: 2026-11-21
verdict: misannotation; not pericytes. Lacks the pericyte K-ATP channel pair
  (ABCC9 2.6%, KCNJ8 5.8%) while keeping PDGFRB, NOTCH3, RGS5, the profile of
  arteriolar vascular smooth muscle
confidence: med
confidence_reason: clear expression evidence; not yet backed by literature
assumptions: none
next: mapping-check
next_reason: re-map as vascular smooth muscle, not pericyte
data: reports/gut/raw/074_gut_contractile-pericytes/3400.hgca_celltype_v1.ContractilePericytes-vs-Pericytes.logfc.csv
  reports/gut/raw/074_gut_contractile-pericytes/3400.hgca_celltype_v1.mural_panel.csv
```

*(The ABCC9 and KCNJ8 figures are real measurements from the earlier analysis.)*

This **overturns** the step 2 result, which assumed the label was right. The
earlier section stays in the file, and the new section says what it overturns.

**Step 2 again, on what the cells really are:**

```verdict
step: mapping-check
date: 2026-11-21
verdict: mis-mapping; best fit CL:0008035 microcirculation associated smooth
  muscle cell, on a different branch from the current CL:0000669 pericyte
confidence: med
confidence_reason: semantic search found it; label wording would not
assumptions: annotation per annotation-check of 2026-11-21
next: literature-check
next_reason: we are contradicting the curators; need citations
term: CL:0008035 microcirculation associated smooth muscle cell
class: mis-mapping
```

**Step 4: literature check.** We're telling the atlas authors their label is
wrong, so every claim needs a source. The skill:

1. finds the atlas paper and the papers it cites;
2. searches for the pericyte markers in human tissue, including what else
   they mark;
3. caches full texts and quotes the sentences that matter.

```verdict
step: literature-check
date: 2026-11-22
verdict: supported; ABCC9/KCNJ8 as pericyte markers and their absence in
  arteriolar SMC are documented in <PMCID>, <PMCID>; RERGL is a known
  arteriolar SMC marker <PMCID>
confidence: high
confidence_reason: each claim has at least one quoted source
assumptions: none
next: stop
next_reason: evidence ready for a CAP correction with citations
data: data/literature/jats/<PMCID>.xml
```

**Result:** the tracker said "skip". The evidence now says "change the CAP
mapping to CL:0008035, and tell the curators the label is wrong". Changing the
tracker row to match is a person's decision; how agents propose tracker changes
is still to be agreed with the team.

Cost: four sessions. Worth it, because the cheap answer was wrong.

---

## Example D: a new-term request, every step

**Row `007_optic-nerve_fibro-dura`.** A fibroblast of the dura (the tough
outer covering of the optic nerve), mapped to plain `fibroblast`. The tracker
notes say no CL term exists, and that the nearest-sounding one (CL:1000298) is
a mesothelial cell, not a fibroblast. Route: `github_issue` (new-term
request), not started.

**Step 2: mapping check.**

```verdict
step: mapping-check
date: 2026-11-20
verdict: new-term-needed; no dura fibroblast term. CL:1000298 rejected
  (mesothelial, not fibroblast); <meningeal fibroblast term, if any> is the
  nearest parent
confidence: med
confidence_reason: semantic search run, nothing closer
assumptions: annotation taken at face value
next: annotation-check
next_reason: a new-term request needs discriminating markers
term: CL:0000057 fibroblast
class: new-term-needed
```

**Step 3: annotation check.** CL will ask what tells this cell apart from its
neighbours, so this step looks for **discriminating markers**: genes in this
cluster but not in its sibling fibroblasts (pia, arachnoid, sclera).

```verdict
step: annotation-check
date: 2026-11-21
verdict: label supported; a distinct fibroblast population. Discriminating vs
  Fibro_pia and Fibro_arachnoid by <GENE1> (<n>% vs ≤<n>%), <GENE2> (<n>% vs ≤<n>%)
confidence: med
confidence_reason: clear expression evidence; not yet backed by literature
assumptions: none
next: literature-check
next_reason: the new-term request needs citations for location,
  markers and function
data: reports/optic-nerve/raw/007_optic-nerve_fibro-dura/...
```

**Step 4: literature check.**

```verdict
step: literature-check
date: 2026-11-22
verdict: supported; dural fibroblasts described in <PMCID>; <GENE1> as a dural
  fibroblast marker in <PMCID>; location and function quotes cached
confidence: high
confidence_reason: each claim has at least one quoted source
assumptions: none
next: stop
next_reason: ready to draft the new-term request
data: data/literature/jats/<PMCID>.xml
```

**Make the fix.**

```sh
just gen-ntr 007_optic-nerve_fibro-dura    # draft stub; tracker -> drafted
# the draft-github-issue skill fills in the label, parent term and a
#   definition citing the papers, using the dossier as its evidence
just preview-ntr reports/optic-nerve/cl_term_requests/007_..._ntr.md   # paste-ready text
# the curator posts it by hand on obophenotype/cell-ontology
just mark-ntr-filed 007_optic-nerve_fibro-dura <issue URL>             # tracker -> filed
just sync-tickets                          # later: picks up the CL PR and closure
```

The CL editors get a request with markers, location, function and citations
already worked out. Early requests from this repo went without citations, and
CL's review bot kept finding papers we should have cited.

---

## Who does what

| | Agents (skills, CLI) | People |
|---|---|---|
| Find candidates | `triage` | Decide which go into the tracker |
| Investigate | `mapping-check` → `annotation-check` → `literature-check`, writing dossiers | Read dossiers; overrule them |
| Update the tracker | Status changes through the CLI | Decisions: route, class, new rows |
| Fix on CAP | Draft a checklist | Make the edit; mark it done |
| New CL term | Draft the request | Post it; record the link |

## What exists today (2026-11-19)

| Piece | Status |
|---|---|
| Tracker, CAP edit notes, new-term drafting, status | Working |
| Dossier files; `gen-evidence` and `evidence` commands | Built |
| `mapping-check` | Built; tried on rows 011, 021, 055 and 090 (their dossiers are in `reports/`) |
| `triage` | Built; first run on the gut atlas |
| `annotation-check`, `literature-check` | Later; until then, done by hand |
| Moving triage results and verdicts into the tracker | To be agreed with the team (Pause 1 in [`reconciliation_plan.md`](reconciliation_plan.md)) |
