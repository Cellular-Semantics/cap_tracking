# CAP feedback: Uveal/TM Fibroblasts and Uveal_Melanocytes (marker lists swapped)

- row_id: 018_ocular-surface_uveal-tm-fibroblasts
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3581 (snRNA; the two labels exist only in this dataset)
- labels (author_cell_type):
  - Uveal/TM Fibroblasts, label 986077, 859 cells:
    https://celltype.info/project/1077/dataset/3581/label/986077
  - Uveal_Melanocytes, label 986081, 334 cells (not tracked; same fix):
    https://celltype.info/project/1077/dataset/3581/label/986081

## Current CL mapping
- Uveal/TM Fibroblasts: fibroblast (CL:0000057)
- Uveal_Melanocytes: melanocyte (CL:0000148)

## Proposed CL mapping
No change from this note. Fibroblast is correct for Uveal/TM Fibroblasts. The
tracker's old proposal (uveal melanocyte, CL:4030000) was rejected on
2026-12-16. A more specific fibroblast term is left to a mapping check.

## What is wrong
The two labels' marker gene lists (`markerGenes`) are swapped. The cell labels
and mappings are right.

| Label | Marker list on CAP now | Should be |
|---|---|---|
| Uveal/TM Fibroblasts | TRPM1, AFF3, PMEL, TYR, PAX3, STK32A, BCL2, ABCB5, SGCD, DLC1 | MIR99AHG, CASC15, DYNC1I1, RBMS3, TTC28, ADAMTSL3, PTPRG, BMP5, BICC1, EYA1 |
| Uveal_Melanocytes | MIR99AHG, CASC15, DYNC1I1, RBMS3, TTC28, ADAMTSL3, PTPRG, BMP5, BICC1, EYA1 | TRPM1, AFF3, PMEL, TYR, PAX3, STK32A, BCL2, ABCB5, SGCD, DLC1 |

## Why
- Per-cell detection in 3581 (CAP expression, 2026-12-16), % of cells:
  - Melanocyte genes in Uveal/TM Fibroblasts are at background: TYR 1.5,
    PMEL 2.2, TRPM1 2.9 (Uveal_Melanocytes: 91.9, 92.2, 98.8).
  - Fibroblast genes are high: DCN 79.4, PDGFRA 80.7, COL1A2 75.7.
  - Genes listed for Uveal_Melanocytes are in the fibroblasts instead: BMP5
    84.4 vs 1.5, EYA1 82.5 vs 2.1, ADAMTSL3 90.7 vs 2.4, BICC1 93.7 vs 5.4.
  - Genes listed for Uveal/TM Fibroblasts are in the melanocytes instead:
    STK32A 90.1 vs 37.7, SGCD 91.3 vs 41.8, AFF3 96.7 vs 58.2.
- The canonical markers agree with the labels: DCN, BMP5, EYA1 for the
  fibroblasts and MLANA, TYR for the melanocytes. Only the marker lists are
  on the wrong labels.
- No CAP feedback had been filed on either label (checked 2026-12-16).
- Evidence: reports/ocular-surface/evidence/018_ocular-surface_uveal-tm-fibroblasts.md

## CAP comment (draft; one per label)

On **Uveal/TM Fibroblasts**:
> The marker gene list on this label looks swapped with Uveal_Melanocytes.
> It lists melanocyte genes (TRPM1, PMEL, TYR, PAX3, ABCB5), but in this
> dataset they are detected in only 1–3% of these cells, against 88–99% of
> Uveal_Melanocytes. The genes listed for Uveal_Melanocytes (e.g. BMP5,
> EYA1, ADAMTSL3, BICC1) are detected in 82–94% of these cells and 2–5% of
> the melanocytes. The cells themselves look like fibroblasts (DCN 79%,
> PDGFRA 81%), so the label and its mapping to fibroblast are fine. Please
> swap the two labels' marker lists.

On **Uveal_Melanocytes**:
> The marker gene list on this label looks swapped with Uveal/TM
> Fibroblasts. Genes listed here (e.g. BMP5, EYA1, ADAMTSL3, BICC1) are
> detected in only 2–5% of these cells and 82–94% of Uveal/TM Fibroblasts.
> The genes listed for Uveal/TM Fibroblasts (TRPM1, PMEL, TYR, PAX3, ABCB5)
> are detected in 88–99% of these cells. Please swap the two labels' marker
> lists.

## Manual action checklist
1. Log into the CAP website.
2. Open the Uveal/TM Fibroblasts link above (dataset 3581). If the refine
   form lets you edit the marker genes, propose the swapped list; otherwise
   leave the comment above as feedback. Don't change the ontology mapping.
3. Do the same on the Uveal_Melanocytes link.
4. Nothing changes in datasets 3578, 3579 or 3580; they have no such labels.
5. Come back here and run: `just mark-cap-done 018_ocular-surface_uveal-tm-fibroblasts --who "Maria"`
