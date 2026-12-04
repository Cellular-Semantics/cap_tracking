# 015_optic-nerve_melanocyte-melanocytes: Melanocyte, Melanocytes

Evidence dossier, started 2026-12-03 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Optic nerve |
| Current CL mapping | `CL:0000148` melanocyte |
| Tracker's proposed mapping | `CL:4030000` choroidal melanocyte |
| Tracker class | under-specific |
| Action route | cap_comment |

## mapping-check — 2026-12-03

**Read as:** "Melanocyte" in the optic nerve atlas (CAP project 1080, dataset
3591, labelset `author_cell_type`, label 990277, 8,286 cells). Markers PMEL
and PAX3. The rationale says only "Annotated by the markers PMEL and PAX3".
The dataset's tissues are optic disc and cranial nerve II. The label and markers
say what kind of cell this is, but not where it sits.

**Searches:** `oq cohort --text-contains melanocyte` (CL; label or synonym)
listed every CL melanocyte term. The eye-related ones are CL:4030000 and
CL:0002485. No CL term mentions the optic nerve, the optic disc or the lamina
cribrosa. Labels and definitions were read in OLS4 (CL 2026-11-13), because
Ubergraph (2026-06-08) still gives CL:4030000 its old label, "choroidal
melanocyte". Semantic search was **not run**: on 2026-12-03 OLS4 reported
`can_embed: false` for every embedding model.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000148 | melanocyte | is current | correct but broad |
| CL:4030000 | uveal melanocyte | under current; part of uvea (UBERON:0001768) | chosen, if the cells are uveal (see annotation-check) |
| CL:0002485 | retinal melanocyte | under current | rejected: "a melanocyte of the retina"; nothing places these cells in the neural retina |
| skin, hair follicle, eyelid melanocyte terms | | under current | rejected: wrong tissue |

**Why this and not the nearest rival:** CL:4030000 is the only eye melanocyte
term whose location fits tissue next to the optic nerve head. But its location
(uvea) is something the label does not show by itself.

**Against the tracker:** agree with class `under-specific` and proposal
CL:4030000. The tracker still records the old name "choroidal melanocyte".

```verdict
step: mapping-check
date: 2026-12-03
verdict: under-specific; CL:4030000 uveal melanocyte sits under the current
  CL:0000148 melanocyte, but asserts a uveal location the label does not show
confidence: med
confidence_reason: lexical search covers every CL melanocyte term; semantic search unavailable
assumptions: annotation taken at face value
next: annotation-check
next_reason: the term asserts uveal location; check where the cells came from
term: CL:4030000 uveal melanocyte
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13; semantic search not run (no embedding model available)
```

## annotation-check — 2026-12-03

**Question:** are the cells in this label uveal (choroidal) melanocytes, and
are any of them melanoma cells?

**Data:** obs table of dataset 3591 (959,629 nuclei), read from CAP's public
h5ad with `remote-h5ad-obs`. Dataset confirmed current with
`cap-current-dataset` on 2026-12-03. No expression data was used.

**Tissue.** 8,201 of 8,286 cells (99%) are from `optic disc` samples, where
they are 2.3% of the cells. Only 85 (1%) are from `cranial nerve II`, where they
are 0.01% of the cells. The cells are not from the optic nerve itself.

**Melanoma.** 37 cells (0.4%) come from donors with `reported_diseases`
"[metastatic melanoma]". They are too few to change the call.

**Cells found alongside them.** Across the 44 optic disc samples, the fraction
of melanocytes per sample rises with the fraction of `Capillary_fenestrated`
cells (Spearman 0.76). It rises much less with RPE_1 (0.20), RPE_2 (0.13),
Pigmented_cell_1 (0.20) and cones (-0.05). The capillaries of the choroid
(the choriocapillaris) are fenestrated, so this points to choroid tissue being
caught in the optic disc samples.

**One donor dominates.** BCM_23_1080 (one optic disc sample, 31,331 cells)
contributes 6,093 melanocytes, 74% of the label and 19% of that sample. The
same sample is rich in RPE_1, Fibro_RPEchoroid, Pigmented_cell_1/2,
Capillary_fenestrated and rods. It looks like a dissection that took in a lot
of the choroid around the optic disc.

**Reading.** The label is mostly melanocytes from the choroid around the optic
disc, caught when the optic nerve head was dissected. That is a uveal location,
so CL:4030000 fits. The 85 cells from cranial nerve II might be another
kind of melanocyte, for example from the optic nerve's meninges. There are too
few to treat separately, and nothing here supports an "optic nerve melanocyte"
term.

**Limits.** One sample accounts for three-quarters of the cells. PMEL and PAX3
do not separate uveal from other melanocytes. The choroid link is inferred
from the other cells in each sample, not from a choroid label in `tissue`.

```verdict
step: annotation-check
date: 2026-12-03
verdict: label is melanocytes from peripapillary choroid in optic disc samples;
  CL:4030000 uveal melanocyte fits; no case for an optic nerve melanocyte term
confidence: med
confidence_reason: 99% from optic disc samples and tracks fenestrated capillaries; one sample gives 74% of cells
assumptions: Capillary_fenestrated marks choriocapillaris in these samples
next: stop
next_reason: enough to file CAP feedback to CL:4030000
term: CL:4030000 uveal melanocyte
class: under-specific
data: reports/optic-nerve/raw/015_optic-nerve_melanocyte-melanocytes/obs_3591.parquet
versions: h5ad-obs 0.3.1; cap-client 0.4.0
```

## mapping-check — 2026-12-03

**Read as:** as in the annotation-check above: melanocytes from the choroid
around the optic disc.

**Searches:** read the melanocyte terms on CL master (`src/ontology/cl-edit.owl`),
added by PR obophenotype/cell-ontology#3881 (merged 2026-12-02). They are not
yet in a CL release, so this is a provisional result. OLS4 (CL 2026-11-13)
does not have them yet.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0019054 | choroidal melanocyte | under CL:4030000 uveal melanocyte, under current | chosen: defined as a uveal melanocyte that is part of the choroid (UBERON:0001776) |
| CL:4030000 | uveal melanocyte | under current | correct but less specific; chosen in the first mapping-check above |
| CL:0019061 | leptomeningeal melanocyte | under current | rejected for the label; may fit the 85 cells from cranial nerve II, too few to split |
| CL:0019053 | ocular melanocyte | under current; above uveal | rejected: less specific than uveal |

**Why this and not the nearest rival:** the annotation-check points to the
choroid specifically, and CL:0019054 says exactly that. CL:4030000 is
still right if the choroid reading is not trusted.

**Against the tracker:** this replaces the earlier verdict's CL:4030000. The
tracker now records CL:0019054, with the route set to blocked until the term
is released.

```verdict
step: mapping-check
date: 2026-12-03
verdict: under-specific; CL:0019054 choroidal melanocyte (CL master, unreleased)
  sits under CL:4030000 and the current CL:0000148 melanocyte
confidence: med
confidence_reason: rests on the annotation-check's choroid reading; term not yet released
assumptions: annotation per annotation-check of 2026-12-03
next: stop
next_reason: file CAP feedback once CL:0019054 is released and confirmed in OLS4
term: CL:0019054 choroidal melanocyte
class: under-specific
data: none (ontology queries only)
versions: CL master cl-edit.owl fetched 2026-12-03
```
