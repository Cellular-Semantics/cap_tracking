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
  resections (642, 9 donors). 954 cells come from biopsies in total. The
  radial-layer field looks too coarse for Lee2020, which are resections.
- **A consistent signature.** Against the other fibroblasts: KCNN3, THBS4,
  RAMP1, GUCY1A1, CA8, PLCB4, C7 and DPT. MPF share a deep programme with
  S3 (MGP, OGN, C1QTNF3, CCDC80). The MPF–S3 split (more C7, SCN7A, KCNN3,
  GUCY1A1 in MPF; more CFD, SFRP1, MFAP5, SCARA5 in S3) holds within each
  main study, and within donors for most top genes.
- **Published muscularis PDGFRA+ (SIP) genes.** KCNN3 (61% of MPF vs ≤11%
  in other labels) and P2RY1 (29% vs ≤11%) are highest in MPF. MPF are
  PDGFRA+ and KIT-/ANO1- (not ICC), lack the SMC genes MYH11, DES and MYOCD,
  and lack the serosal genes WT1, UPK3B, MSLN and CACNA1G. Sources:
  Kurahashi 2012 doi:10.1111/j.1582-4934.2011.01510.x; Ha 2017
  doi:10.1371/journal.pone.0182265. Quotes are in
  `reports/gut/muscularis_fibroblasts/literature_markers.md`; three were
  checked by hand against the source.
- **Two groups under one label.** Resection-derived MPF (He2020, Lee2020)
  carry the full signature (KCNN3 81–83%, P2RY1 48%, CA8 29–42%). The
  largest source, Kong2023_v2 ileal biopsies (844 cells), barely does
  (KCNN3 35%, P2RY1 4%, CA8 6%). Its MPF still differ from its S3 in the
  same direction, but without the SIP genes. They may be a deep C7+
  S3-like fibroblast, which is the authors' "deep S3" question. Study and
  sample type can't be separated: no donor has both.
- **Technical genes.** Stress, ribosomal and mitochondrial genes make up
  10–20% of some top-100 lists; they are flagged in the tables.
- **Possible contamination.** SCN7A and SNCA are also glial, and TAC1 may
  be ambient RNA from neurons.

```verdict
step: annotation-check
date: 2026-12-22
verdict: >-
  In resection samples the label marks a coherent PDGFRA+ KCNN3+ P2RY1+
  non-contractile fibroblast distinct from S3, consistent with the muscularis
  PDGFRA+ (SIP) fibroblast-like cell; the largest contributor (Kong2023_v2
  biopsies) lacks the SIP genes and may be a deep S3-like fibroblast, so the
  label likely mixes two populations and its location is not established
confidence: med
confidence_reason: >-
  signature holds within studies and donors and matches published SIP genes;
  few donors, one dominates the muscularis samples, study and sample type
  confounded
assumptions: author labels and sampling metadata taken as recorded; cell-level Wilcoxon (not pseudobulk)
next: literature-check
next_reason: >-
  expert review by Josh De Sousa Casal of the DE tables, then a cited literature
  check before any CL or Uberon request
class: new-term-needed
data: reports/gut/raw/073_gut_muscularis-propria-fibroblasts/degs/
versions: scanpy 1.13.1 (Python 3.12); cap-client 0.4.0; CAP dataset 3545 v5.0
```
