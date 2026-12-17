# CAP edit: Limbus_Epi-C2 (remap after CL release)

- row_id: 138_ocular-surface_limbus-epi-c2
- atlas: Ocular surface; project 1077
- label (author_cell_type): 3578 label 985637: https://celltype.info/project/1077/dataset/3578/label/985637

**Wait:** CL:0020149 corneal limbus epithelial cell and CL:0020150 corneal limbal wing epithelial cell are on CL master (PR #3912, merged 2026-12-10) but were not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4. CL #3960 (genus of CL:0020149) does not change the id.

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal limbus epithelial cell (CL:0020149)

## Why
Limbal epithelium, not transit amplifying. Numbers from dataset 3578 (% of cells). Evidence: reports/ocular-surface/evidence/138_ocular-surface_limbus-epi-c2.md

## CAP comment
> Limbal suprabasal epithelium leaning corneal (KRT12 68%), with almost no cells cycling (MKI67 0.05%). Most of these cells are Limbus_suprabasal_eTAC_CorFate in dataset 3579. Suggest 'corneal limbus epithelial cell'.

## Manual action checklist
1. Confirm CL:0020149 is in OLS4 with this label.
2. Leave refine feedback changing the term from epithelial cell (CL:0000066) to corneal limbus epithelial cell (CL:0020149), and paste the comment.
3. Read the refine back and check that only the term changed.
