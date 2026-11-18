# How a finding moves through cap_tracking: a walkthrough

For anyone new to the repo. It follows four real tracker rows through the
whole process, from first spotting a problem to the fix on CAP or in the Cell
Ontology (CL).

> **The rows are real; the investigation results are illustrative.** Some CL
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

## Example A: triage finds something new

**Starting point:** nobody has looked at the gut atlas's immune cells.

You ask Claude to triage the gut atlas. The `triage` skill reads CAP's exports
for every label. For each one it checks the mapped CL term against the label's
wording, the term's place in the ontology, the label's markers, and any
feedback already filed on CAP. It runs no expression analysis and reads no
papers.

It writes a **candidates file**, not tracker rows:

`reports/triage/2026-11-20_gut.tsv` (one line shown)

```
id    label                currentTerm  currentLabel  proposedTerm  proposedLabel       class        priority  notes
T014  Gamma Delta T Cells  CL:0000893   thymocyte     CL:0000798    gamma-delta T cell  mis-mapping  high      Mature gut T cells mapped to a thymic precursor. Label and markers (TRDC) say mature gd T. No CAP feedback filed.
```

`priority: high` because this is a mapping on the wrong branch, not just a
vague one. A thymocyte is a developing T cell in the thymus, a different kind
of cell.

**Then a person decides** which candidates go into the tracker. How that
happens (all at once, or after review) is still to be agreed with the team.
Once it is a row, its dossier starts with the triage result, and it goes to
step 2 like any other row.

---

## Example B: a quick check that stops at step 2, and corrects the tracker

**Row `011_optic-nerve_fibro-sclera`.** The optic nerve atlas labels a cluster
`Fibro_sclera` and maps it to `fibroblast`. The tracker calls this
`under-specific` and proposes `CL:0000347 scleral cell`, with a CAP edit as the
fix.

**1. Start the dossier**

```sh
just gen-evidence 011_optic-nerve_fibro-sclera
```

**2. Run the mapping check.** Ask Claude: "mapping-check row 011". The skill:

- reads the label as "fibroblast of the sclera" (the white outer coat of the
  eye);
- searches CL by name and by graph, plus a semantic search describing the
  biology;
- compares the candidates side by side, including the current term and the
  tracker's proposed term;
- classifies the result and decides whether to stop.

The side-by-side comparison shows something the tracker missed: in CL,
`CL:0000347 scleral cell` is **not** a kind of fibroblast. It sits directly
under `eukaryotic cell`, and its definition is just "A cell of the sclera of
the eye". Moving the mapping there would gain the tissue but lose
"fibroblast". So the tracker's "under-specific" is wrong, and the proposed CAP
edit shouldn't be made as it stands.

**The finished dossier:** `reports/optic-nerve/evidence/011_optic-nerve_fibro-sclera.md`

````markdown
# 011_optic-nerve_fibro-sclera: Fibro_sclera

Evidence dossier, started 2026-11-20 from the tracker row.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Optic nerve |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:0000347` scleral cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Tracker evidence | NOX4, BICC1 |

## mapping-check — 2026-11-20

**Read as:** a fibroblast of the sclera, from the label (`Fibro_` =
fibroblast, `sclera` = tissue). Tissue context: optic nerve and its sheaths,
human adult.

**Searches:** lexical `exact` on "scleral fibroblast" (no hit); `alt-names`
"scleral cell", "sclera fibroblast" (hit: CL:0000347). Semantic search:
"collagen-producing fibroblast of the sclera of the eye" (<results>).

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000057 | fibroblast | is current | kept |
| CL:0000347 | scleral cell | other branch: directly under eukaryotic cell | rejected: not a fibroblast in CL; definition is location only |
| <CURIE> | <fibroblast of a nearby eye tissue> | under current | rejected: different tissue |

**Why this and not the nearest rival:** CL:0000347 names the right tissue but
not the cell type, so moving to it would trade one fact for another.

**Against the tracker:** **disagree.** The tracker says `under-specific` with
CL:0000347; in CL that term isn't under fibroblast.

```verdict
step: mapping-check
date: 2026-11-20
verdict: correct-mapping for now; no fibroblast term for the sclera. The
  tracker's CL:0000347 scleral cell is on another branch (not a fibroblast)
confidence: med — hierarchy checked; semantic search found nothing closer
assumptions: annotation taken at face value
next: stop — a person decides: leave as fibroblast, request "scleral
  fibroblast", or ask CL to place scleral cell under fibroblast
term: CL:0000057 fibroblast
class: correct-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 llama-embed-nemotron-8b_pca512
```
````

`next: stop`. No expression data or papers were needed to find this: a few
ontology queries were enough, which is the point of checking cheaply first.

**3. Act on it.** This time the dossier says the tracker is wrong, so a
person updates the row (how that is done is being agreed with the team). If the
mapping check had agreed with the tracker, the fix would have used the
existing tools:

```sh
just gen-cap-note 011_optic-nerve_fibro-sclera   # checklist for the curator
# the curator logs into CAP and changes the mapping by hand
just mark-cap-done 011_optic-nerve_fibro-sclera  # tracker: comment_status -> done
```

Cost: one short session. Most rows should take about this long.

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
confidence: med — lexical and semantic search both found nothing more specific
assumptions: annotation taken at face value
next: annotation-check — a new-term request needs it; label makes two claims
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
  (ABCC9 2.6%, KCNJ8 5.8%) while keeping PDGFRB, NOTCH3, RGS5: the profile of
  arteriolar vascular smooth muscle
confidence: med — clear expression evidence; not yet backed by literature
assumptions: none
next: mapping-check — re-map as vascular smooth muscle, not pericyte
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
confidence: med — semantic search found it; label wording would not
assumptions: annotation per annotation-check of 2026-11-21
next: literature-check — we are contradicting the curators; need citations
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
assumptions: none
next: stop — evidence ready for a CAP correction with citations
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
confidence: med — semantic search run, nothing closer
assumptions: annotation taken at face value
next: annotation-check — a new-term request needs discriminating markers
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
  Fibro_pia / Fibro_arachnoid: <GENE1> (<n>% vs ≤<n>%), <GENE2> (<n>% vs ≤<n>%)
confidence: med
assumptions: none
next: literature-check — the new-term request needs citations for location,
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
assumptions: none
next: stop — ready to draft the new-term request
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

## What exists today (2026-11-18)

| Piece | Status |
|---|---|
| Tracker, CAP edit notes, new-term drafting, status | Working |
| Dossier files; `gen-evidence` and `evidence` commands | Built |
| `mapping-check` | Built, not yet tried on real rows |
| `triage` | Next |
| `annotation-check`, `literature-check` | Later; until then, done by hand |
| Moving triage results and verdicts into the tracker | To be agreed with the team (Pause 1 in [`reconciliation_plan.md`](reconciliation_plan.md)) |
