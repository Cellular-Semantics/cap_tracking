# CAP edit: Epi-PMC

- row_id: 022_ocular-surface_epi-pmc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578,3581

**This label is in 2 datasets.** Edit each copy, with its own comment (step 4):
- dataset 3578 (scRNA, fetal included), label 985644: https://celltype.info/project/1077/dataset/3578/label/985644
- dataset 3581 (snRNA), label 986057: https://celltype.info/project/1077/dataset/3581/label/986057

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575), as an interim term until CL adds corneal basal epithelial cell (CL #3919, https://github.com/obophenotype/cell-ontology/issues/3919).

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has today.
- evidence (annotation-check and literature-check, 2026-12-09):
  - These are corneal **basal** cells. 3581 (23,875 nuclei): LAMA3 88%, NTRK2 82%, COL17A1 99%, ITGB4 78%, MKI67 0%; the wing-type Epi-TDC has LAMA3 17%, NTRK2 14%. LAMA3 and NTRK2 are the corneal basal markers of van Zyl et al. 2022 (PMID:35858321).
  - The 3578 cells became Corneal_suprabasal_PMC (79%) and Corneal_basal_lTAC (13%) in 3579/3580. Both carry basal markers in 3580 (LAMA3 81–82%, NTRK2 79%, COL17A1 99%), so "suprabasal" does not fit.
  - "PMC" (post-mitotic cell) is a stage name from the Li DQ et al. reference (PMID:33388438), not a cell type.
- proposal recorded by Maria (accept-proposal, 2026-12-09); new-term request filed as CL #3919 (work item `022_ocular-surface_epi-pmc-basal-term`).
- dossier: `reports/ocular-surface/evidence/022_ocular-surface_epi-pmc.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Leave refine feedback from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add the comment for that dataset (paste as is):

   **Dataset 3581 (label 986057):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal basal epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3919).
   >
   > NB: These are corneal basal cells: LAMA3 88%, NTRK2 82%, COL17A1 99% and MKI67 0% in this dataset (the wing-type Epi-TDC has LAMA3 17%, NTRK2 14%).

   **Dataset 3578 (label 985644):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal basal epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3919).
   >
   > NB: In datasets 3579/3580 these cells are labelled Corneal_suprabasal_PMC and Corneal_basal_lTAC. Both carry basal markers there (LAMA3 81–82%, NTRK2 79%, COL17A1 99%), so "suprabasal" does not fit.

5. Come back here and run: `just mark-cap-done 022_ocular-surface_epi-pmc --who "<your name>"`
6. When CL releases the corneal basal epithelial cell term (#3919), update CAP to it.
