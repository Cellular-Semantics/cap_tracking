# 204_ocular-surface_cc-venendo: CC_VenEndo

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578,3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985640; https://celltype.info/project/1077/dataset/3581/label/986074 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000115` endothelial cell |
| Tracker's proposed mapping | `CL:0000071` blood vessel endothelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | CC_VenEndo: ADGRL4, MCTP1, CALCRL, RALGAPA2, ZNF385D, DOCK4, SPARCL1, TCF4, B2M, PECAM1 \| CC_VenEndo: LDB2, PECAM1, TSHZ2, MCTP1, ZNF385D, ELMO1, DOCK4, TGFBR2, ADGRL4, EMCN |
| Canonical markers | CC_VenEndo: AQP1, COL15A1 \| CC_VenEndo: PECAM1, VWF, COL15A1 |
| Synonyms | CC_VenEndo: endotheliocyte \| CC_VenEndo: endotheliocyte |
| Rationale | CC_VenEndo: 83% VEnC from Shi dataset;88.5% blood vessels from Lako adult dataset;58.7% lymphatic vessels from Lako fetal dataset;98.1% LSC from Chen dataset; majorclass annotated by PECAM1 \| CC_VenEndo: 98.2% CC_VenEndo+18% VascEndo from Sanes datasets; majorclass annotated by PECAM1, celltype annotated by COL15A1 |
| Tracker evidence | triage signals: label name; expression; literature |
| Tracker notes | reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T002: Venous-tree endothelium: van Zyl et al. 2022 (doi:10.1073/pnas.2200914119) define CC_VenEndo as endothelium of collector channels, aqueous veins and scleral venous plexus (AQP1, POSTN, COL15A1, ACKR1, SELE). In 3581 only this cluster has ACKR1/SELP/SELE; vs Vascular Endothelium its top genes are SELE, SELP, POSTN. In 3578 it also holds most of 3580's venules (Venule_Sclera, Venule_postCapillary), so vein endothelial cell (CL:0002543) would misfile the venules; no CL term spans vein and venule. No collector-channel term: not justified while the cluster is mostly ordinary venous endothelium. |

## triage — 2026-12-09

From the coverage report (2026-11-30, section 4.3, "Vascular endothelium"
row) and CAP. All of datasets 3578 and 3581 are the current published copies
(cap-current-dataset). CAP feedback: none on this label in any of them.
The report suggests a collector channel endothelial term.
```verdict
step: triage
date: 2026-12-09
verdict: >-
  mapped to plain endothelial cell; the name suggests collector channel and venous endothelium; links current; no feedback
confidence: high
confidence_reason: CAP's version check and feedback read both succeeded
assumptions: none
next: mapping-check
next_reason: find the best existing term and test the new-term suggestion
data: none (CAP version check and feedback read, not saved)
versions: cap-current-dataset skill; cap-client 0.4.0 (cap feedback)
```

## mapping-check — 2026-12-09

OLS4: no collector channel term in CL or Uberon. Uberon has aqueous vein
(`UBERON:0004030`, a vein). CL has `CL:0002543` vein endothelial cell
(with `CL:4033097` Schlemm's canal endothelial cell under it) and
`CL:1000414` endothelial cell of venule, both under `CL:0000071` blood
vessel endothelial cell. No CL term spans vein and venule endothelium.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; endothelial cell is far too general; blood vessel endothelial cell or vein endothelial cell, depending on what the cluster holds
confidence: med
confidence_reason: >-
  the choice between vein and blood vessel depends on whether the cluster includes venules
assumptions: annotation taken at face value
next: annotation-check
next_reason: check what the cluster contains and test the collector channel reading
term: CL:0000071 blood vessel endothelial cell
class: under-specific
data: none (ontology queries only)
versions: OLS4 MCP
```

## annotation-check — 2026-12-09

**3581** (% of cells expressing):

| Gene | CC_VenEndo | Vascular Endothelium | Schlemm Endothelium | Lymphatic Endothelium |
|---|---|---|---|---|
| ACKR1 | 26.7 | 3.2 | 3.2 | 0.7 |
| SELP | 29.1 | 1.3 | 3.6 | 0.4 |
| SELE | 18.1 | 0.8 | 1.6 | 0.7 |
| COL15A1 | 69.2 | 14.5 | 6.4 | 2.1 |
| AQP1 | 45.7 | 19.7 | 4.8 | 1.8 |
| GJA5 | 0.2 | 15.6 | 0.0 | 0.1 |
| SEMA3G | 0.4 | 28.4 | 0.0 | 0.2 |
| PROX1 | 8.8 | 1.2 | 39.0 | 60.1 |

DE in 3581 (logFC, score > 3): CC_VenEndo vs Vascular Endothelium leads
with TLL1, RAB3C, PLCXD3, VCAN, SELE, SELP, POSTN; the reverse leads with
SEMA3G, GJA5, HEY1 (arterial). Against Schlemm Endothelium it is
COL15A1+, PROX1-low.

**3578**: matching 3578's cells to 3580's labels by barcode, this cluster
holds 17,303 Venule_Sclera, 5,315 Venule_postCapillary and 2,873
Capillary cells (of 3580's labels), so it is the venous microvasculature
as a whole, not collector channels alone.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  under-specific; venous-tree endothelium (venule markers, no arterial or lymphatic ones) that in 3578 also holds most venules; blood vessel endothelial cell is the term correct for all of it; no collector channel term justified
confidence: high
confidence_reason: expression, DE and the 3580 cross-match agree, in two datasets
assumptions: cells match across 3578 and 3580 by barcode
next: literature-check
next_reason: confirm what the source study meant by CC_VenEndo
term: CL:0000071 blood vessel endothelial cell
class: under-specific
data: >-
  reports/ocular-surface/raw/204_ocular-surface_cc-venendo/expr_3581.csv, reports/ocular-surface/raw/204_ocular-surface_cc-venendo/de_3581_CCVenEndo_vs_VascularEndothelium.csv, reports/ocular-surface/raw/204_ocular-surface_cc-venendo/pct_3580labels_from_3578.csv
versions: cap-client 0.4.0 (cap expression, cap degs --vs)
```

## literature-check — 2026-12-09

The label comes from the Sanes lab anterior segment atlas (van Zyl et al. 2022, PNAS, doi:10.1073/pnas.2200914119). There,
CC_VenEndo "expressed markers previously associated with collector
channels and aqueous veins (AQP1, POSTN, COL15A1); it may also contain
endothelium lining of other vessels of the venous tree, especially within
scleral venous plexuses", and an earlier section of the same paper places
it in "endothelium lining the collector channels, aqueous veins, and
scleral venous plexuses, expressing ACKR1/DARC, AQP1, SELE, and COL15A1".
Their Vasc_Endo "may correspond to capillary endothelium and/or
endothelium lining vessels of the arterial tree".

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  under-specific; the source study defines CC_VenEndo as mixed venous-tree endothelium (collector channels, aqueous veins, scleral venous plexus), matching the data; blood vessel endothelial cell
confidence: high
confidence_reason: the source paper's own description agrees with CAP's expression data
assumptions: none
next: stop
next_reason: >-
  CAP edit endothelial cell to blood vessel endothelial cell (draft-cap-comment); a collector channel new-term request would need a population that separates from other venous endothelium
term: CL:0000071 blood vessel endothelial cell
class: under-specific
data: >-
  none (literature search: Semantic Scholar via Asta)
versions: Asta Semantic Scholar MCP
```
