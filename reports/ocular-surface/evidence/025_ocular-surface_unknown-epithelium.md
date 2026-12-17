# 025_ocular-surface_unknown-epithelium: Unknown Epithelium

Evidence dossier, started 2026-12-17 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985655 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | needs-resolution-before-mapping |
| Action route | blocked |
| Markers | KRT12, DENND2C, KRT5, CLDN1, EZR, CLDN4, TACSTD2, MT-CO1, PERP, DSP |
| Synonyms | epitheliocyte |
| Rationale | 22.8% conjunctival epithelium+17.1% corneal epithelium+23.5% limbal stem/progenitor cells from Lako fetal dataset; majorclass annotated by KRT5; not sure whether we should keep this cluster since it has relatively-lower nCount_RNA and nFeature_RNA |
| Tracker evidence | annotators: 'not sure whether we should keep this cluster' |

## triage — 2026-12-17

- **Current version:** `cap-current-dataset` on
  https://celltype.info/project/1077/dataset/3578/label/985655 says CURRENT:
  dataset 3578 (project 1077, v3.0). Label 985655, CL:0000066 epithelial
  cell, 29,133 cells.
- **Where the cells come from** (CAP obs for 3578, saved for work item 200):
  every study in the atlas contributes, adult and fetal. chen_cornea
  12,025, chen_limbus 9,288, lako_fetal 4,217, lako_adult 1,202, dickman
  910 and five smaller studies; 73 donors, 103 samples, no donor over 14%.
  Each study gives only 0.1–6% of its cells to this label. Tissue: cornea
  12,901, corneo-scleral junction 9,886, ocular surface region 5,419.
  All `majorclass` Epithelium; all normal.
- **What the source studies called them:** most studies have no published
  label for these cells. Where they do, the labels are mixed. Lako fetal:
  corneal epithelium 617, conjunctival epithelium 559, limbal
  stem/progenitor cells 160. Lako adult: a scatter of corneal, conjunctival
  and limbal labels, plus a few red blood cells and immune cells. The same
  Lako fetal clusters otherwise went to Conj-Epi, Epi-PMC and LPC, so this
  label takes a slice of each, not one source cluster.
- **Quality:** much lower RNA content than every other epithelial label.
  Median 1,030 genes and 1,833 reads per cell, against 2,433–3,542 genes
  for the other eight epithelial labels. Within every study but one, these
  cells have far fewer genes than the same study's other epithelial cells
  (e.g. lako_fetal 617 vs 3,644; chen_limbus 952 vs 2,895). 49% have under
  1,000 genes, against 3% of other epithelial cells. The exception is
  chen_fetal (347 cells, 3,696 vs 2,856). Mitochondrial reads (median 3.8%)
  and the doublet score (pANN 0.11) are normal.
- **The authors' own note** says the same: "not sure whether we should keep
  this cluster since it has relatively-lower nCount_RNA and nFeature_RNA".
  The coverage sweep (2026-12-08) judged it "not a single type".
- **CAP feedback:** none recorded on this label in the tracker.

**Reading.** This looks like a low-RNA cluster: epithelial cells from every
study and region that grouped together because they captured less RNA, not
because they are one cell type. Their source labels span corneal,
conjunctival and limbal epithelium. The current mapping, CL:0000066
epithelial cell, says only what is known and is not wrong. A more specific
term would claim more than the cells show.

```verdict
step: triage
date: 2026-12-17
verdict: >-
  link current; a low-RNA epithelial cluster (median 1,030 genes against
  2,433–3,542 for the other epithelial labels) drawn from every study,
  whose source labels mix corneal, conjunctival and limbal epithelium; not
  one cell type, and the current CL:0000066 epithelial cell is as specific
  as the evidence allows
confidence: med
confidence_reason: >-
  the low RNA content is clear in nine of ten studies and matches the
  authors' note; marker expression was not checked, so a real population
  hidden among low-quality cells is not ruled out
assumptions: none
next: stop
next_reason: >-
  no CAP edit improves on epithelial cell; a person should decide whether
  to retire the item, or to suggest to the authors that the cluster be
  removed or its cells reassigned
term: CL:0000066 epithelial cell
class: correct-mapping
data: >-
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/obs_3578.parquet,
  reports/ocular-surface/raw/025_ocular-surface_unknown-epithelium/tri025b.txt,
  reports/ocular-surface/raw/025_ocular-surface_unknown-epithelium/tri025c.txt
versions: cap-current-dataset skill; CAP obs for 3578 (saved 2026-12-07), read 2026-12-17 with pandas and pyarrow
```

## annotation-check — 2026-12-17

Per-gene detection in dataset 3578 (`cap-gene-expression`, cap-client
0.4.0), % of cells with the gene detected, against the atlas's other eight
epithelial labels. ACTB is a control for how much RNA a cell captured.

| Gene | What it marks | This label (29,133) | Epi-TDC | Epi-PMC | Epi-TDC/PMC | Conj-Epi | LPC | Limbus_Epi-C1 | Limbus_Epi-C2 | Fetal_Epi/LSC/LPC |
|---|---|---|---|---|---|---|---|---|---|---|
| ACTB | control | **71.2** | 97.5 | 96.7 | 99.8 | 97.4 | 88.2 | 98.5 | 95.9 | 95.3 |
| KRT5 | epithelium | 86.9 | 99.1 | 99.8 | 99.5 | 94.0 | 96.8 | 94.2 | 95.0 | 98.8 |
| KRT12 | cornea | **76.1** | 98.2 | 98.8 | 96.1 | 47.1 | 49.6 | 31.4 | 68.5 | 44.8 |
| KRT3 | cornea | 39.0 | 72.6 | 54.2 | 67.3 | 13.5 | 4.3 | 1.4 | 10.2 | 13.5 |
| KRT13 | conjunctiva | 24.2 | 34.7 | 13.2 | 53.8 | 95.4 | 24.9 | 21.1 | 44.1 | 35.7 |
| KRT4 | conjunctiva | **10.5** | 12.8 | 2.8 | 13.6 | 73.9 | 3.1 | 2.9 | 14.0 | 23.9 |
| MUC5AC | goblet cells | 0.1 | 0.0 | 0.0 | 0.0 | 0.2 | 0.0 | 0.0 | 0.0 | 0.1 |
| KRT15 | limbal / basal | 25.9 | 34.9 | 54.7 | 35.1 | 69.9 | 93.7 | 61.5 | 37.5 | 53.6 |
| KRT14 | basal | 56.0 | 57.1 | 92.5 | 68.8 | 48.4 | 97.5 | 96.7 | 82.6 | 53.3 |
| TP63 | basal / stem | 15.9 | 40.8 | 54.4 | 16.1 | 26.2 | 50.7 | 25.4 | 4.9 | 42.4 |
| MKI67 | dividing | 1.0 | 0.2 | 4.5 | 0.5 | 1.1 | 2.5 | 0.5 | 0.1 | 7.5 |
| COL1A1 | stroma | 15.8 | 3.1 | 9.4 | 9.0 | 26.9 | 8.7 | 12.9 | 7.1 | 94.7 |
| PTPRC | immune | 0.7 | 0.2 | 0.4 | 0.2 | 0.5 | 0.3 | 0.3 | 0.3 | 1.9 |

By study, within this label (largest five, and chen_fetal):

| Study | Cells | ACTB | KRT12 | KRT3 | KRT13 | KRT4 | KRT15 | COL1A1 |
|---|---|---|---|---|---|---|---|---|
| chen_cornea | 12,025 | 76.9 | 90.6 | 60.2 | 10.6 | 9.0 | 12.1 | 8.2 |
| chen_limbus | 9,288 | 63.6 | 63.3 | 16.6 | 36.8 | 9.5 | 43.0 | 12.1 |
| lako_fetal | 4,217 | 72.4 | 69.3 | 33.4 | 31.9 | 13.9 | 26.6 | 47.6 |
| lako_adult | 1,202 | 65.6 | 82.8 | 28.1 | 43.8 | 17.1 | 31.9 | 2.4 |
| dickman | 910 | 71.3 | 77.4 | 47.0 | 5.9 | 2.3 | 11.3 | 2.0 |
| chen_fetal | 347 | 85.9 | 47.0 | 35.7 | 68.0 | 68.6 | 31.7 | 97.1 |

**Reading.**

1. **Low capture confirmed.** Even ACTB is detected in only 71% of cells,
   against 88–100% in every other epithelial label, so every gene reads
   lower here. Compare genes with each other, not with other labels'
   absolute numbers.
2. **Mostly corneal-type epithelium.** KRT12 is in 76% of cells, close to
   ACTB itself, and KRT4 is low (10.5%), the pattern of the corneal labels
   (Epi-TDC, Epi-PMC), not of Conj-Epi (KRT4 74%). TP63 and KRT15 are low,
   so the cells are mostly not basal or limbal stem cells. Few are dividing
   (MKI67 1%).
3. **But not all corneal.** The chen_cornea share (41% of cells) is clearly
   corneal (KRT12 91%, KRT13 11%). The chen_limbus share (32%) is mixed:
   KRT12 63%, KRT13 37%, KRT15 43%, like the limbal labels. The small
   chen_fetal share looks conjunctival (KRT13 and KRT4 68–69%) with stromal
   COL1A1 (97%), and lako_fetal also has COL1A1 in 48%, suggesting
   contamination or stromal RNA in the fetal cells.
4. **No other lineage.** Immune cells (PTPRC under 1%) and goblet cells
   (MUC5AC 0.1%) are essentially absent.

So the label is a low-RNA slice of the ocular surface epithelium: corneal in
the main, with limbal and some conjunctival cells, and a little stromal
signal in the fetal cells. It is not one cell type. CL:0000575 corneal
epithelial cell (OLS4: exists, not obsolete, under CL:0000066 epithelial
cell) would fit the chen_cornea cells but not the limbal and conjunctival
third, so the current CL:0000066 epithelial cell remains the honest term
for the label as a whole.

```verdict
step: annotation-check
date: 2026-12-17
verdict: >-
  a low-RNA, mixed ocular surface epithelial cluster (ACTB 71% against
  88–100% elsewhere); mostly corneal-type (KRT12 76%, KRT4 10.5%) with a
  limbal and conjunctival share from limbus samples and some stromal RNA in
  the fetal cells; not one cell type, so CL:0000066 epithelial cell stays
confidence: med
confidence_reason: >-
  clear and consistent across studies, but low capture lowers every number,
  and per-cell co-expression was not read, so a small real subpopulation
  cannot be excluded
assumptions: >-
  detection rates comparable after allowing for low capture (judged against
  ACTB); per-study splits read from the same pull
next: stop
next_reason: >-
  no CL term fits the label better than epithelial cell; a person should
  decide whether to retire the item, optionally telling the authors that
  the cluster is low-quality and mostly corneal
term: CL:0000066 epithelial cell
class: correct-mapping
data: >-
  reports/ocular-surface/raw/025_ocular-surface_unknown-epithelium/expression_3578.csv
versions: cap-client 0.4.0 (cap-gene-expression); OLS4 MCP (CL 2026-11-13)
```
