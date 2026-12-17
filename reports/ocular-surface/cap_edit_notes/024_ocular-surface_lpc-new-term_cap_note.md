# CAP edit: LPC (remap after CL release)

- row_id: 024_ocular-surface_lpc-new-term
- atlas: Ocular surface; project 1077
- labels (author_cell_type), different cells; one refine each, with its own comment:
  - 3578 label 985654: https://celltype.info/project/1077/dataset/3578/label/985654
  - 3581 label 986068: https://celltype.info/project/1077/dataset/3581/label/986068

**Wait:** CL:0020149 corneal limbus epithelial cell and CL:0020150 corneal limbal wing epithelial cell are on CL master (PR #3912, merged 2026-12-10) but were not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4. CL #3960 (genus of CL:0020149) does not change the id.

## Current CL mapping
progenitor cell (CL:0011026)

## Proposed CL mapping
corneal limbus epithelial cell (CL:0020149)

## Why
Limbal basal epithelium with a GPHA2+ stem/progenitor subset. Maria chose the limbus term over CL:4033093. Evidence: reports/ocular-surface/evidence/024_ocular-surface_lpc.md

## CAP comment: 3578
> Limbal basal epithelium: KRT15 94%, KRT19 85%, GJB6 25%, little cycling (MKI67 2%). GPHA2, a limbal stem/progenitor marker, is in 25% of cells, so stem and progenitor cells are a subset rather than the whole cluster. Suggest 'corneal limbus epithelial cell' rather than progenitor cell.

## CAP comment: 3581
> Limbal basal epithelium: KRT15 89%, KRT19 75%, GJB6 8%, no cycling (MKI67 0%), and 86% of nuclei from limbus samples. GPHA2 (stem/progenitor) is in 12%, so stem and progenitor cells are a subset. The rationale's 99.6% match to conjunctival basal cells looks like a reference-similarity score: conjunctival markers are only moderate here (KRT13 38%, MUC4 15%). Suggest 'corneal limbus epithelial cell' rather than progenitor cell.

## Manual action checklist
1. Confirm CL:0020149 is in OLS4 with this label.
2. On each label, leave refine feedback changing the term from progenitor cell (CL:0011026) to corneal limbus epithelial cell (CL:0020149), and paste that dataset's comment.
3. Read the refines back and check that only the term changed.
