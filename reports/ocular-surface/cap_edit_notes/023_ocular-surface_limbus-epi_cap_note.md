# CAP edit: Limbus_Epi (remap after CL release)

- row_id: 023_ocular-surface_limbus-epi
- atlas: Ocular surface; project 1077
- label (author_cell_type): 3581 label 986066, 1,719 nuclei: https://celltype.info/project/1077/dataset/3581/label/986066

**Wait:** CL:0020149 corneal limbus epithelial cell and CL:0020150 corneal limbal wing epithelial cell are on CL master (PR #3912, merged 2026-12-10) but were not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4. CL #3960 (genus of CL:0020149) does not change the id.

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal limbal wing epithelial cell (CL:0020150). This replaces the earlier interim plan of stratified squamous epithelial cell (CL:0000240), which was never filed.

## Why
Two-thirds of the nuclei are limbal wing cells; the third from cornea samples look like corneal post-mitotic cells. Evidence: reports/ocular-surface/evidence/023_ocular-surface_limbus-epi.md

## CAP comment
> About two-thirds of nuclei (68%) come from corneo-scleral junction samples and look like limbal wing cells (KRT12+, KRT15 and KRT19 intermediate, not cycling). The third from cornea samples (543 nuclei) look like corneal post-mitotic cells (KRT15 1%, KRT19 4%) and may belong with the corneal labels. Suggest 'corneal limbal wing epithelial cell'.

## Manual action checklist
1. Confirm CL:0020150 is in OLS4 with this label.
2. Leave refine feedback changing the term from epithelial cell (CL:0000066) to corneal limbal wing epithelial cell (CL:0020150), and paste the comment.
3. Read the refine back and check that only the term changed.
