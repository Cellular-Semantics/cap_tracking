# 073_gut_muscularis-propria-fibroblasts: Muscularis Propria Fibroblasts

Evidence dossier, started 2026-12-22 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Gut |
| Dataset(s) | 3548 |
| CAP link(s) | https://celltype.info/project/1070/dataset/3548/label/952190 |
| Labelset | hgca_celltype_v1 |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | DPT, C7, KCNN3, CA8, PLCB4 |
| Canonical markers | DPT, KCNN3, PDGFRA |
| Rationale | These fibroblasts are defined by DPT, C7, KCNN3, CA8 and PLCB4 expression and were initially annotated as Muscularis Propria fibroblasts in the hierarchy, but our experts repeatedly note that some clusters with this label are present in many biopsy-derived datasets, which is difficult to reconcile with a strictly muscularis-only population. Marker profiles suggest a deeper S3-like or muscle-adjacent fibroblast population, but current spatial evidence is insufficient to cleanly separate muscularis propria fibroblasts from subserosal or submucosal fibroblasts in the integrated data. We therefore keep this label as a provisional deeper muscle-layer fibroblast class with moderate confidence and flag the spatial assignment as uncertain. Do we need a "deep S3" sub-label? |
| CAP ontologyAssessment | Muscularis propria fibroblast exists as a subtype that doesn't fit under the other "S1/S2/S3" nomenclature. We should find a consensus from fibroblast experts and create a new label for these that fits the nomenclature |
| Tracker evidence | doesn't fit existing S1/S2/S3 fibroblast scheme |

## annotation-check — 2026-12-22

Asked for by Maria. Josh De Sousa Casal, a gut fibroblast expert the HGCA
put us in touch with, asked for marker lists. Steps 1–2 were skipped: the
item is a new-term request, and the open question is what the cells are,
not which CL term fits.

Data: HGCA v1 – Stroma, CAP dataset 3545 (project 1070, v5.0, confirmed
current on 2026-12-22), the 52,016-cell subset of 3548 with the same labels.
The h5ad was downloaded. Wilcoxon DE on the author log-normalised `.X`,
with a donor-consistency check. The comparisons and their results are in
`reports/gut/muscularis_fibroblasts/README.md` and the workbook beside it.
No CAP feedback exists on dataset 3545.

Findings:

- **Sampling.** Only 823 of the 2,419 MPF cells come from samples recorded
  as including muscularis. 654 of those are one He2020 rectal donor.
  1,596 cells come from samples recorded as epithelium plus lamina propria
  only: Kong2023_v2 ileal biopsies (844 cells, 3 donors) and Lee2020 CRC
  resections (642). 954 cells come from biopsies in total. This supports
  the authors' doubt about where the cells sit.
- **A consistent signature.** Against the other fibroblasts: KCNN3, THBS4,
  RAMP1, GUCY1A1, CA8, PLCB4, C7 and DPT. MPF share a deep programme with
  S3 (MGP, OGN, C1QTNF3, CCDC80), and the MPF–S3 split holds within samples
  with muscularis and within samples without it.
- **Published muscularis PDGFRA+ (SIP) genes.** KCNN3 (61% of MPF vs ≤11%
  in other labels) and P2RY1 (29% vs ≤11%) are highest in MPF. MPF are
  PDGFRA+ and KIT-/ANO1- (not ICC), lack the SMC genes MYH11, DES and MYOCD,
  and lack the serosal genes WT1, UPK3B, MSLN and CACNA1G. Sources:
  Kurahashi 2012 doi:10.1111/j.1582-4934.2011.01510.x; Ha 2017
  doi:10.1371/journal.pone.0182265. Quotes are in
  `reports/gut/muscularis_fibroblasts/literature_markers.md`; three were
  checked by hand against the source.
- **Biopsy-derived vs muscularis-derived MPF** share the signature, but it
  is weaker in the biopsy cells. No donor has both kinds of sample, so
  sample type can't be separated from study.
- **Possible contamination.** SCN7A and SNCA are also glial, and TAC1 may
  be ambient RNA from neurons.

```verdict
step: annotation-check
date: 2026-12-22
verdict: >-
  The label marks a coherent PDGFRA+ KCNN3+ P2RY1+ non-contractile fibroblast
  distinct from S3, consistent with the muscularis PDGFRA+ (SIP) fibroblast-like
  cell, but most of its cells come from samples without recorded muscularis, so
  its location is not established from these data
confidence: med
confidence_reason: >-
  signature consistent across sample types and supported by published SIP
  genes; few donors, one dominates the muscularis samples, study and sample
  type confounded
assumptions: author radial-layer metadata taken as recorded; cell-level Wilcoxon (not pseudobulk)
next: literature-check
next_reason: >-
  expert review by Josh De Sousa Casal of the DE tables, then a cited literature
  check before any CL or Uberon request
class: new-term-needed
data: reports/gut/raw/073_gut_muscularis-propria-fibroblasts/degs/
versions: scanpy 1.13.1 (Python 3.12); cap-client 0.4.0; CAP dataset 3545 v5.0
```
