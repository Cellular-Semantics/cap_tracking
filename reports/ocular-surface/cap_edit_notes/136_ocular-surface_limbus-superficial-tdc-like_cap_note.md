# CAP edit: Limbus_superficial_TDC_like (remap after CL release)

- row_id: 136_ocular-surface_limbus-superficial-tdc-like
- atlas: Ocular surface; project 1077
- labels (author_cell_type), same cells in both datasets; one refine each:
  - 3579 label 985748: https://celltype.info/project/1077/dataset/3579/label/985748
  - 3580 label 985778: https://celltype.info/project/1077/dataset/3580/label/985778

**Wait:** CL:0020149 corneal limbus epithelial cell and CL:0020150 corneal limbal wing epithelial cell are on CL master (PR #3912, merged 2026-12-10) but were not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4. CL #3960 (genus of CL:0020149) does not change the id.

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal limbal wing epithelial cell (CL:0020150)

## Why
The cells have the limbal wing profile, not a superficial one. Numbers from dataset 3579 (% of cells). Evidence: reports/ocular-surface/evidence/136_ocular-surface_limbus-superficial-tdc-like.md

## CAP comment (same on both labels)
> These cells have the limbal wing profile (KRT15 80%, KRT12 97%, GJB6 85%) and lack the superficial markers (BCAS1 14%, KRT24 14%, ENTPD1 0%, RARRES1 4%). They look like wing cells, not superficial terminally differentiated cells. Suggest 'corneal limbal wing epithelial cell'.

## Manual action checklist
1. Confirm CL:0020150 is in OLS4 with this label.
2. On each label above, leave refine feedback changing the term from epithelial cell (CL:0000066) to corneal limbal wing epithelial cell (CL:0020150), and paste the comment.
3. Read the refines back and check that only the term changed.
