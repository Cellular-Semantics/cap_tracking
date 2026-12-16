# 018_ocular-surface_uveal-tm-fibroblasts: Uveal/TM Fibroblasts

Evidence dossier, started 2026-12-16 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986077 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:4030000` choroidal melanocyte (or label is a doublet) |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | TRPM1, AFF3, PMEL, TYR, PAX3, STK32A, BCL2, ABCB5, SGCD, DLC1 |
| Canonical markers | DCN, BMP5, EYA1 |
| Rationale | 40% FibroX+93.8% Uveal_Fibro from Sanes datasets; majorclass annotated by DCN |
| Tracker evidence | TRPM1, PMEL, TYR, PAX3, ABCB5 are melanocyte markers |

## annotation-check — 2026-12-16

**Question.** The tracker proposes remapping this label from fibroblast to
uveal melanocyte (`CL:4030000`; the recorded text says "choroidal melanocyte",
but OLS4 gives `CL:4030000` as *uveal melanocyte*), or calling it a doublet.
The proposal came over from the retired spreadsheet with no dossier. Its only
evidence is the label's CAP marker list (TRPM1, PMEL, TYR, PAX3, ABCB5).

**Dataset.** `cap-current-dataset` on 2026-12-16: dataset 3581 (project 1077,
v3.0) is current. Label 986077 is unchanged: `CL:0000057`, 859 nuclei.

**Per-cell detection** (`cap-gene-expression`, all 26 `author_cell_type`
labels, % of nuclei with expression > 0):

| Gene | Uveal/TM Fibroblasts (859) | Uveal_Melanocytes (334) | Conj_Melanocytes (1677) | Limbus/Sclera Fibroblasts (1179) |
|---|---|---|---|---|
| TYR | 1.5 | 91.9 | 93.9 | 1.7 |
| PMEL | 2.2 | 92.2 | 81.4 | 1.4 |
| MLANA | 1.8 | 75.4 | 76.9 | 0.7 |
| DCT | 2.8 | 73.4 | 97.1 | 4.1 |
| TRPM1 | 2.9 | 98.8 | 99.2 | 1.8 |
| PAX3 | 1.4 | 90.1 | 92.4 | 0.6 |
| ABCB5 | 1.0 | 88.3 | 32.3 | 4.5 |
| DCN | 79.4 | 2.7 | 4.9 | 59.8 |
| COL1A2 | 75.7 | 27.2 | 3.3 | 72.8 |
| COL1A1 | 46.6 | 1.5 | 0.6 | 39.0 |
| PDGFRA | 80.7 | 1.5 | 1.0 | 60.0 |
| MYOC | 58.7 | 6.9 | 4.2 | 9.8 |

The melanocyte genes are at background level in Uveal/TM Fibroblasts
(1–3%, the same as in epithelial and endothelial labels). Fibroblast genes
are high. So these nuclei are fibroblasts, not melanocytes, and there is no
sign of a melanocyte–fibroblast doublet population: a doublet set would show
both programmes in a sizeable share of nuclei.

**Why the marker list said melanocyte.** The CAP marker lists of this label
and Uveal_Melanocytes look swapped. Uveal_Melanocytes lists MIR99AHG, CASC15,
DYNC1I1, RBMS3, TTC28, ADAMTSL3, PTPRG, BMP5, BICC1 and EYA1, which overlap
the canonical markers of *this* label (DCN, BMP5, EYA1). The detection data
fit the swap:

| Gene (listed for) | Uveal/TM Fibroblasts | Uveal_Melanocytes |
|---|---|---|
| BMP5 (Uveal_Melanocytes) | 84.4 | 1.5 |
| EYA1 (Uveal_Melanocytes) | 82.5 | 2.1 |
| ADAMTSL3 (Uveal_Melanocytes) | 90.7 | 2.4 |
| BICC1 (Uveal_Melanocytes) | 93.7 | 5.4 |
| CASC15 (Uveal_Melanocytes) | 94.5 | 38.6 |
| STK32A (Uveal/TM Fibroblasts) | 37.7 | 90.1 |
| SGCD (Uveal/TM Fibroblasts) | 41.8 | 91.3 |
| AFF3 (Uveal/TM Fibroblasts) | 58.2 | 96.7 |

Each label's listed markers are expressed more widely in the *other* label.
The cell labels themselves are right; only the two `markerGenes` lists are
attached to the wrong label. That is an author-side metadata error and
affects the Uveal_Melanocytes label too, which is not in the tracker.

**Other notes.**
- MYOC (58.7%) suggests trabecular meshwork cells are present, which fits the
  label. MYOC is not specific here: it is also high in smooth muscle (91.5%)
  and corneal endothelium (57–63%).
- The rationale says the label pools source labels; in 3581's Sanes labels
  Uveal_Fibro (736), TM_Fibro (109) and FibroX (10) add up to about this
  label's size. So it mixes uveal and trabecular meshwork fibroblasts, which
  bears on how specific a CL term can be.

**Conclusion.** The tracker's proposal is wrong: drop the remap to uveal
melanocyte. `CL:0000057` fibroblast is correct as far as it goes. Whether a
more specific term fits a mixed uveal + TM fibroblast label is a mapping
question for the next step. Separately, the swapped marker lists should go
to the authors as CAP feedback.

```verdict
step: annotation-check
date: 2026-12-16
verdict: the label is fibroblasts, not melanocytes or doublets; melanocyte
  genes at background (TYR 1.5%, PMEL 2.2%) and fibroblast genes high (DCN
  79%, PDGFRA 81%); the melanocyte marker list comes from a swap of CAP
  marker lists with Uveal_Melanocytes; proposal CL:4030000 rejected
confidence: high
confidence_reason: per-cell detection on all 859 nuclei; the swap is shown in both directions by the two labels' listed markers
assumptions: CAP normalised expression with detection threshold > 0
next: mapping-check
next_reason: fibroblast is right but may be under-specific for a pooled uveal + TM fibroblast label; marker-list swap to report to authors
term: CL:0000057 fibroblast
class: correct-mapping
data: reports/ocular-surface/raw/018_ocular-surface_uveal-tm-fibroblasts/expr_3581.csv;
  reports/ocular-surface/raw/018_ocular-surface_uveal-tm-fibroblasts/expr_3581_swapcheck.csv
versions: cap-client 0.4.0 (cap-tools 0.4.1)
```
