# CAP edit: Limbus_basal_LSC/LPC (remap after CL release)

- row_id: 133_ocular-surface_limbus-basal-lsc-lpc-new-term
- atlas: Ocular surface; project 1077
- labels (author_cell_type), same cells in both datasets; one refine each:
  - 3579 label 985753: https://celltype.info/project/1077/dataset/3579/label/985753
  - 3580 label 985794: https://celltype.info/project/1077/dataset/3580/label/985794

**Wait:** CL:0020149 corneal limbus epithelial cell and CL:0020150 corneal limbal wing epithelial cell are on CL master (PR #3912, merged 2026-12-10) but were not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4. CL #3960 (genus of CL:0020149) does not change the id.

## Current CL mapping
progenitor cell (CL:0011026)

## Proposed CL mapping
corneal limbus epithelial cell (CL:0020149)

## Why
Limbal basal epithelium with a GPHA2+ stem/progenitor subset, not a progenitor population as a whole. Maria chose the limbus term over CL:4033093 (limbal epithelial stem cell of cornea). Numbers from dataset 3579 (% of cells). Evidence: reports/ocular-surface/evidence/133_ocular-surface_limbus-basal-lsc-lpc.md

## CAP comment (same on both labels)
> Limbal basal epithelium: KRT15 97%, KRT19 87%, GJB6 28% (79–96% in the corneal labels), and little cycling (MKI67 2%). GPHA2, a limbal stem/progenitor marker, is in 26% of cells, so stem and progenitor cells are a subset rather than the whole cluster. Suggest 'corneal limbus epithelial cell' rather than progenitor cell.

## Manual action checklist
1. Confirm CL:0020149 is in OLS4 with this label.
2. On each label above, leave refine feedback changing the ontology term from progenitor cell (CL:0011026) to corneal limbus epithelial cell (CL:0020149), and paste the comment.
3. Read the refines back (`cap feedback … --full`) and check that only the term changed; CAP can rewrite synonyms when a term is picked.
