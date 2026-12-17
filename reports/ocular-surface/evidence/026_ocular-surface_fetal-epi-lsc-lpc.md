# 026_ocular-surface_fetal-epi-lsc-lpc: Fetal_Epi/LSC/LPC

Evidence dossier, started 2026-12-17 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985656 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0011026` progenitor cell |
| Tracker's proposed mapping | — |
| Tracker class | needs-resolution-before-mapping |
| Action route | cap_comment |
| Markers | PTPRD, NEDD4L, EXOC6B, KRT17, MT-ATP6, IGF2BP2, MT-CO3, DSC3, KMT2C, MT-CYB |
| Rationale | majorclass annotated by KRT5; all from fetal multiome dataset from Chen lab; a relative-higher expression of MT-genes, not sure whether we should keep this cluster |
| Tracker evidence | annotators flag same doubt as Unknown Epithelium |

## triage — 2026-12-17

- **Current version:** `cap-current-dataset` on
  https://celltype.info/project/1077/dataset/3578/label/985656 says CURRENT:
  dataset 3578 (project 1077, v3.0). Label 985656, CL:0011026 progenitor
  cell, 12,995 cells.
- **Why it was blocked:** the retired spreadsheet gave it class
  `needs-resolution-before-mapping` and route `blocked` ("annotators flag
  same doubt as Unknown Epithelium"). Nothing was waited on; the question
  can be answered from CAP's data. Unblocked to `cap_comment` today.
- **Where the cells come from** (CAP obs for 3578, saved for work item 200):
  94% from one study, chen_fetal (12,218 cells, 10x multiome, single
  nuclei), 13–23 weeks post-fertilisation; 60 donors in all, four fetuses
  give 77%. Tissue: corneo-scleral junction 10,414, cornea 2,456 (all 22
  pcw). The label holds 80% of chen_fetal's epithelial cells; the rest went
  mostly to Conj-Epi (2,545).
- **What the source studies called them:** chen_fetal has no published
  label in the obs. The few hundred cells from other studies carry mixed
  corneal and limbal labels.
- **Quality:** median 2,818 genes, in range for the epithelial labels
  (2,433–3,542). Mitochondrial reads 6.1%, about double the adult labels,
  but every chen_fetal epithelial label has 5–8%, so it is a property of the
  study, not of this label. Doublet score (pANN) 0.11, normal.
- **The authors' note:** "a relative-higher expression of MT-genes, not sure
  whether we should keep this cluster". The MT signal is the study's, as
  above.

```verdict
step: triage
date: 2026-12-17
verdict: >-
  link current; the chen_fetal study's fetal ocular surface epithelium (94%
  of cells, 13–23 pcw, corneo-scleral junction and cornea); quality normal
  for its study, the high mitochondrial share is study-wide; mapped only to
  progenitor cell
confidence: high
confidence_reason: CAP's version check and the saved obs read cleanly
assumptions: none
next: annotation-check
next_reason: decide which epithelium these fetal cells are before choosing a term
data: >-
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/obs_3578.parquet,
  reports/ocular-surface/raw/026_ocular-surface_fetal-epi-lsc-lpc/tri026.txt
versions: cap-current-dataset skill; CAP obs for 3578 (saved 2026-12-07), read 2026-12-17 with pandas and pyarrow
```

## annotation-check — 2026-12-17

**DEGs** (`cap-degs`, cap-client 0.4.0, on-demand, top 60). Against the
rest of the atlas and against LPC, Epi-PMC and Conj-Epi, this label's
genes are mostly technical or stage-related, not identity markers: long
genes typical of single-nucleus data (PTPRD, NRG3, ERBB4, ADARB2, GRIA4,
CNTNAP2, LRP1B), fetal genes (IGF2BP1/3, DLK1, SOX11, HBG1/2) and stromal
genes (COL1A1/2, DPT). chen_fetal is the only single-nucleus study, so the
DEGs mostly separate study and stage. The reverse comparisons show what
these cells lack: Epi-PMC has mature corneal genes (KRT12, ALDH3A1, CLU),
LPC has GPHA2 and KRT14, Conj-Epi has PIGR, MUC21, AQP5.

**Gene detection** (`cap-gene-expression`, cap-client 0.4.0), % of cells.
Because of the study effect, compare within chen_fetal:

| chen_fetal cells | n | PAX6 | KRT12 | KRT3 | KRT13 | KRT4 | MUC16 | KRT19 | KRT15 | KRT14 | TP63 | GPHA2 | MKI67 | COL1A1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **this label** | 12,218 | 70.0 | 43.2 | 13.1 | 36.9 | 25.2 | 21.3 | 88.6 | 53.1 | 51.6 | 42.6 | 0.1 | 7.6 | 98.7 |
| Conj-Epi | 2,545 | 78.0 | 16.4 | 17.0 | 94.6 | 90.6 | 91.5 | 97.9 | 46.3 | 20.8 | 13.5 | 0.2 | 3.7 | 99.4 |
| LPC | 245 | 86.5 | 5.7 | 2.5 | 24.1 | 14.3 | 16.7 | 97.1 | 49.8 | 33.9 | 59.6 | 0.0 | 1.6 | 93.9 |

This label by tissue (all studies): cornea samples (2,456) KRT12 82.9%,
KRT3 33.2%; corneo-scleral junction samples (10,414) KRT12 35.5%, KRT3
8.8%, KRT14 49.1%, TP63 40.5%. Adult labels for scale: GPHA2 24.6% in LPC;
KRT12 98–99% in Epi-PMC and Epi-TDC.

**Reading.**

1. **Not conjunctival.** Within chen_fetal, the fetal conjunctiva went to
   Conj-Epi (KRT13 95%, KRT4 91%, MUC16 92%); this label has 37%, 25%, 21%.
2. **Fetal corneal and limbal epithelium, still immature.** KRT12, the
   corneal keratin, is in 83% of cells from cornea samples and 36% of cells
   from the corneo-scleral junction, where basal markers (KRT14, TP63,
   KRT15) are as common. PAX6 70%, KRT19 89%.
3. **Not the adult limbal stem cell.** GPHA2 is essentially absent (0.1%),
   against 25% in the adult LPC label.
4. **More cycling than adult epithelium:** MKI67 7.6%, against 0–5% in the
   adult labels. Fits growing fetal epithelium.
5. **COL1A1 ~99% in every chen_fetal label**, epithelial or not, so it is
   ambient or nuclear RNA in that study, not a property of these cells.

So this is a real population: the developing corneal and limbal epithelium
of mid-gestation, not a low-quality cluster. It separates from the adult
labels by stage and by technology.

```verdict
step: annotation-check
date: 2026-12-17
verdict: >-
  fetal corneal and limbal epithelium (13–23 pcw), not conjunctival (KRT13,
  KRT4, MUC16 far below fetal Conj-Epi) and not adult limbal stem cells
  (GPHA2 0.1%); KRT12 in 83% of cornea-sample cells and 36% of
  corneo-scleral junction cells; a real population, separated from the
  adult labels by stage and single-nucleus technology
confidence: med
confidence_reason: >-
  consistent within chen_fetal and by tissue; DEGs are dominated by study
  effects, so the call rests on a marker panel, and the tissue split is
  across all studies, not within chen_fetal alone
assumptions: >-
  detection rates compared within one study; the tissue cross-tab is
  dominated by chen_fetal (94% of the label)
next: mapping-check
next_reason: choose the CL term for fetal corneal and limbal epithelium
data: >-
  reports/ocular-surface/raw/026_ocular-surface_fetal-epi-lsc-lpc/expression_3578.csv,
  reports/ocular-surface/raw/026_ocular-surface_fetal-epi-lsc-lpc/degs_vs_rest_logfc.csv
versions: cap-client 0.4.0 (cap-degs, cap-gene-expression)
```

## mapping-check — 2026-12-17

**Read as:** fetal corneal and limbal epithelium, per the annotation-check
of today.

**Searches:** `exact`/`stemmed` (onto-query 0.4.0 `lexical`, OLS4 backend)
on "corneal epithelial cell" (CL:0000575), "ocular surface epithelial
cell" (none), "limbal epithelial cell" (CL:4033093 only), "epithelial
progenitor cell" (gut, mammary and fallopian tube terms only), "corneal
epithelial progenitor" (none). Semantic search (OLS4 MCP,
`llama-embed-nemotron-8b_pca512`, `cl`, 8 results) on "fetal corneal and
limbal epithelial cell of the developing ocular surface, KRT12 and PAX6
positive, proliferating, not conjunctival": CL:4033093, CL:0000575 and
unrelated epithelia. Ubergraph was blocked by the sandbox firewall, so
`oq term` did not run; terms were read from OLS4 (CL 2026-11-13).

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000575 | corneal epithelial cell | other branch (under epithelial cell) | **chosen**: "An epithelial cell of the cornea"; fits the KRT12+ PAX6+ cells, and the fetal limbus is part of the corneal epithelium's developing rim |
| CL:0011026 | progenitor cell | is current | rejected: names no lineage or tissue; the cycling share (7.6%) is real but does not make the whole label a progenitor |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (epithelial fate stem cell) | rejected: GPHA2 absent, KRT12 present; at this stage the stem cells are not yet confined to the limbus (literature below) |
| CL:0000066 | epithelial cell | parent of the chosen term | rejected: true but vaguer than the evidence |
| CL:0020149 | corneal limbus epithelial cell | — | not in OLS4 yet (CL #3912 merged, unreleased); could suit the junction cells once released |

**Why this and not the nearest rival:** corneal epithelial cell names the
lineage and tissue the markers show; the limbal stem cell term claims a
stem identity and location these fetal cells do not yet have.

**Against the tracker:** the tracker had class
`needs-resolution-before-mapping` and no proposal. The resolution is that
the cluster is real; this proposes CL:0000575.

```verdict
step: mapping-check
date: 2026-12-17
verdict: >-
  mis-mapping; CL:0000575 corneal epithelial cell, on a different branch
  from the current CL:0011026 progenitor cell, fits the fetal corneal and
  limbal epithelium the annotation check found
confidence: med
confidence_reason: >-
  lexical and semantic search agree; the junction cells are less mature and
  might suit corneal limbus epithelial cell (CL:0020149) once released;
  Ubergraph blocked, so ancestors read from OLS4
assumptions: annotation per annotation-check of 2026-12-17
next: stop
next_reason: CAP edit from progenitor cell to corneal epithelial cell
term: CL:0000575 corneal epithelial cell
class: mis-mapping
data: none (ontology queries only)
versions: >-
  onto-mapping 0.5.0 (onto-query 0.4.0, lexical via OLS4; term not run,
  Ubergraph blocked); OLS4 MCP llama-embed-nemotron-8b_pca512; CL 2026-11-13
```

## literature-check — 2026-12-17

**Partial: one source, read only as Semantic Scholar snippets.** Run because
the label claims LSC/LPC identity at a fetal stage, which the data alone
cannot place.

| Claim | Source | Quote |
|---|---|---|
| Stem/progenitor markers span the whole fetal limbal/corneal epithelium before stratification | Latta et al. 2021, *The Ocular Surface*, doi:10.1016/j.jtos.2021.09.001 | "before stratification of the ocular surface epithelium, stem cells are not restricted to the limbus but rather distributed throughout the entire limbal/corneal epithelium" |
| KRT15 marks the whole ocular surface early, then only the limbus from 17 weeks | same | "In early human development (8-14 WG), KRT15 is expressed across the entire ocular surface including conjunctiva, limbal and corneal epithelia, but becomes restricted to the limbal epithelium from 17 WG" |
| Fetal ocular surface and conjunctival epithelium are separate clusters by 12 weeks | same | "transcriptional data from the developing human cornea at 12 WG, where there are two separate clusters of ocular surface and conjunctival epithelial cells" |
| A proliferating epithelial progenitor cluster appears at 18 weeks | same | "a proliferating epithelial progenitor cluster with highly expressed corneal epithelial stem and progenitor markers TP63, CLDN1, CLDN4 and TXNIP at 18 WG" |

This supports the reading: at 13–23 pcw the corneal and limbal epithelium
is one immature, partly proliferating population with progenitor features,
separate from conjunctiva, and the limbal stem cell is not yet a distinct
cell. That fits the label name and argues against the limbal stem cell
term. It is one review, not the primary studies; enough for a CAP edit,
not for a new-term request.

```verdict
step: literature-check
date: 2026-12-17
verdict: >-
  supports fetal corneal/limbal epithelium with progenitor features,
  separate from conjunctiva, with stem cells not yet confined to the
  limbus; consistent with CL:0000575 and against CL:4033093
confidence: low
confidence_reason: one review, read as snippets; primary studies not checked
assumptions: review statements taken as accurate for human mid-gestation
next: stop
next_reason: enough for the CAP edit; a new-term request for a fetal term would need the primary studies
term: CL:0000575 corneal epithelial cell
class: mis-mapping
data: none (Semantic Scholar snippet search)
versions: Asta Semantic Scholar snippet_search, 2026-12-17
```

## CAP feedback filed — 2026-12-17

No new verdict. Courtney filed refine feedback on dataset 3578, label
985656, proposing CL:0000575 corneal epithelial cell, with the evidence
above (seen by `sync-cap` on 2026-12-17). Proposal accepted and the CAP
edit marked done in the tracker. If CL:0020149 corneal limbus epithelial
cell reaches a CL release, the corneo-scleral junction cells could be
looked at again.
