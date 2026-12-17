# CAP edit: Limbus_suprabasal_eTAC_CorFate (remap after CL release)

- row_id: 134_ocular-surface_limbus-suprabasal-etac-corfate
- atlas: Ocular surface; project 1077
- labels (author_cell_type), same cells in both datasets; one refine each:
  - 3579 label 985745: https://celltype.info/project/1077/dataset/3579/label/985745
  - 3580 label 985771: https://celltype.info/project/1077/dataset/3580/label/985771

**Wait:** CL:0020149 corneal limbus epithelial cell and CL:0020150 corneal limbal wing epithelial cell are on CL master (PR #3912, merged 2026-12-10) but were not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4. CL #3960 (genus of CL:0020149) does not change the id.

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal limbus epithelial cell (CL:0020149)

## Why
Limbal epithelium that is not transit amplifying: almost no cells cycling at capture. Numbers from dataset 3579 (% of cells). Evidence: reports/ocular-surface/evidence/134_ocular-surface_limbus-suprabasal-etac-corfate.md

## CAP comment (same on both labels)
> Few of these cells were cycling at capture (MKI67 0.1%, TK1 1.8%, against 23% in Corneal_basal_lTAC), fewer even than in the post-mitotic label (Corneal_suprabasal_PMC, MKI67 2%). So "transit amplifying" doesn't seem to fit. They look like limbal suprabasal cells leaning corneal (KRT12 75%). Suggest 'corneal limbus epithelial cell'.

## Manual action checklist
1. Confirm CL:0020149 is in OLS4 with this label.
2. On each label above, leave refine feedback changing the term from epithelial cell (CL:0000066) to corneal limbus epithelial cell (CL:0020149), and paste the comment.
3. Read the refines back and check that only the term changed.
