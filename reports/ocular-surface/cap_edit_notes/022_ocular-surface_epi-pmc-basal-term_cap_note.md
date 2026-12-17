# CAP edit: Epi-PMC (remap after CL release)

- row_id: 022_ocular-surface_epi-pmc-basal-term
- atlas: Ocular surface; project 1077
- labels (author_cell_type), different cells; one refine each:
  - 3578 label 985644, 64,378 cells: https://celltype.info/project/1077/dataset/3578/label/985644
  - 3581 label 986057, 23,875 nuclei: https://celltype.info/project/1077/dataset/3581/label/986057

**Wait:** CL:0020152 corneal basal epithelial cell is on CL master (PR #3920, merged 2026-12-15) but was not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4.

## Current CL mapping
epithelial cell (CL:0000066) on CAP, with Maria's refines of 2026-12-09 to corneal epithelial cell (CL:0000575) on both labels. Both comments said "until a closer matching term is available" and linked CL #3919.

## Proposed CL mapping
corneal basal epithelial cell (CL:0020152)

## Why
Epi-PMC is corneal basal epithelium, not post-mitotic suprabasal cells: in 3581 COL17A1 99%, LAMA3 88%, NTRK2 82%, not dividing. Its 3578 cells became two basal labels in 3579/3580 (Corneal_suprabasal_PMC and Corneal_basal_lTAC: LAMA3 81–82%, NTRK2 79%, COL17A1 99%). The dividing cells among them fit the new transit amplifying term, which CL places under corneal basal epithelial cell. Evidence: reports/ocular-surface/evidence/022_ocular-surface_epi-pmc.md

## CAP comment: 3578
> CL has now added 'corneal basal epithelial cell' (CL #3919), so suggest it in place of corneal epithelial cell. In datasets 3579/3580 these cells are Corneal_suprabasal_PMC and Corneal_basal_lTAC, and both carry basal markers there (LAMA3 81–82%, NTRK2 79%, COL17A1 99%).

## CAP comment: 3581
> CL has now added 'corneal basal epithelial cell' (CL #3919), so suggest it in place of corneal epithelial cell. These nuclei carry basal markers (COL17A1 99%, LAMA3 88%, NTRK2 82%) and are not dividing.

## Manual action checklist
1. Confirm CL:0020152 is in OLS4 with this label.
2. On each label, edit your existing refine: change the ontology term to corneal basal epithelial cell (CL:0020152) and add that dataset's comment.
3. Read the refines back and check that only the term and comment changed.
4. Run `just mark-cap-done 022_ocular-surface_epi-pmc-basal-term --who "Maria"`, then set the route back to github_issue.
