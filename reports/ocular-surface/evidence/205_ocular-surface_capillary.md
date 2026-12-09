# 205_ocular-surface_capillary: Capillary

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3580/label/985787 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:1000413` endothelial cell of artery |
| Tracker's proposed mapping | `CL:0002144` capillary endothelial cell |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | ARL15, SRGN, PTPRG, SOS1, ADGRF5, RAMP2, EFNB2, PLPP1, RASGRF2, PODXL |
| Canonical markers | HEY1, IGFBP3 |
| Synonyms | arterial endothelial cell |
| Rationale | 14.9% VEnC from Shi dataset; 14.5% blood vessels from Lako adult dataset; majorclass annotated by PECAM1,celltype annotated by HEY1 |
| Tracker evidence | triage signals: label name; same term and markers as sibling Artery |
| Tracker notes | reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T003: Mapped to the same term and canonical markers (HEY1, IGFBP3) as its sibling Artery, which looks like a copy. Expression is between artery and venule: arterial markers lower than Artery (HEY1 27% vs 62%, IGFBP3 38% vs 65%), ACKR1 low (12%); its cells split between 3578's arterial-capillary cluster (2,449) and venous cluster (2,873). Face value: capillary endothelial cell. |

## triage — 2026-12-09

From the coverage report (2026-11-30, section 4.3, "Vascular endothelium"
row) and CAP. All of datasets 3580 and 3578 are the current published copies
(cap-current-dataset). CAP feedback: none on this label in any of them.
Found while checking the vascular endothelium row: Capillary is mapped to endothelial cell of artery, with the same canonical markers (HEY1, IGFBP3) as its sibling Artery.
```verdict
step: triage
date: 2026-12-09
verdict: >-
  label named Capillary is mapped to endothelial cell of artery, identical to its sibling Artery in term and canonical markers; link current; no feedback
confidence: high
confidence_reason: CAP's version check and feedback read both succeeded
assumptions: none
next: mapping-check
next_reason: check the face-value term
data: none (CAP version check and feedback read, not saved)
versions: cap-current-dataset skill; cap-client 0.4.0 (cap feedback)
```

## mapping-check — 2026-12-09

At face value a capillary endothelial cell: `CL:0002144` exists and is
current (under microvascular endothelial cell). Artery is wrong for a
label named Capillary.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  mis-mapping; capillary endothelial cell (CL:0002144) at face value, not endothelial cell of artery
confidence: med
confidence_reason: >-
  identical term and markers to Artery suggest a copy error, but the authors may have meant arterial capillaries
assumptions: annotation taken at face value
next: annotation-check
next_reason: check whether the cells look arterial or capillary
term: CL:0002144 capillary endothelial cell
class: mis-mapping
data: none (ontology queries only)
versions: OLS4 MCP
```

## annotation-check — 2026-12-09

Read via 3578 per cell, as for 203 (CAP services fail for 3580).
% of cells expressing:

| Gene | Capillary | Artery | Venule_Sclera |
|---|---|---|---|
| HEY1 | 27.3 | 61.6 | 5.0 |
| IGFBP3 | 38.4 | 65.2 | 4.5 |
| SEMA3G | 22.6 | 25.6 | 0.4 |
| GJA5 | 7.9 | 4.1 | 0.1 |
| ACKR1 | 11.5 | 1.6 | 75.2 |
| AQP1 | 44.3 | 27.7 | 74.1 |
| CA4 | 3.2 | 0.2 | 0.8 |

Its cells split between 3578's Vascular Endothelium (2,449, the
arterial-capillary cluster) and CC_VenEndo (2,873, venous). Arterial
markers at about half the Artery level, venule markers low: between
artery and venule, as capillaries are. Classic capillary markers (CA4)
are weak in this tissue for every label.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  mis-mapping; intermediate between artery and venule, not arterial; capillary endothelial cell fits better than endothelial cell of artery
confidence: med
confidence_reason: >-
  no positive capillary marker in this tissue; the case rests on it being clearly less arterial than Artery
assumptions: >-
  cells match across 3578 and 3580 by barcode; detection percentages comparable across labels
next: stop
next_reason: >-
  CAP edit artery to capillary (draft-cap-comment); a mapping fix needs no literature step
term: CL:0002144 capillary endothelial cell
class: mis-mapping
data: >-
  reports/ocular-surface/raw/205_ocular-surface_capillary/pct_3580labels_from_3578.csv, reports/ocular-surface/raw/205_ocular-surface_capillary/expr_3578_percell.csv
versions: cap-client 0.4.0 (cap expression --per-cell on 3578); h5ad-obs 0.3.1
```
