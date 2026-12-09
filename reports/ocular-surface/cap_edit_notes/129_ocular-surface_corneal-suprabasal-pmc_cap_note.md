# CAP edit: Corneal_suprabasal_PMC

- row_id: 129_ocular-surface_corneal-suprabasal-pmc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3579,3580

**This label is in 2 datasets.** Edit each copy, with its own comment (step 4):
- dataset 3579 (scRNA, epithelial subset), label 985749: https://celltype.info/project/1077/dataset/3579/label/985749
- dataset 3580 (scRNA, all cells), label 985779: https://celltype.info/project/1077/dataset/3580/label/985779

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575), as an interim term until CL adds corneal basal epithelial cell (CL #3919, https://github.com/obophenotype/cell-ontology/issues/3919).

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has today.
- evidence (annotation-checks of 2026-12-09; `reports/ocular-surface/evidence/129_ocular-surface_corneal-suprabasal-pmc.md`):
  - Despite the name, these are corneal **basal** cells. 3580 (45,660 cells): LAMA3 81%, NTRK2 79%, COL17A1 99%, ITGA6 91%, ITGB4 61%; only 7% dividing. The wing/superficial label Corneal_superficial_TDC has LAMA3 19%, NTRK2 15%. LAMA3 and NTRK2 are the corneal basal markers of van Zyl et al. 2022 (PMID:35858321).
  - The same basal layer as Corneal_basal_lTAC (130), which has more dividing cells (31%).
  - 3579 (2026-12-08 panel): KRT14 94%, TP63 50%, KRT3 58%, MKI67 2%; Corneal_superficial_TDC has KRT14 55%, KRT3 82%. 3579's expression data could not be pulled on 2026-12-09, so its basal markers come from the same cells in 3580.
  - "PMC" (post-mitotic cell) is a stage name from the Li DQ et al. reference (PMID:33388438). The rationale gives 97% PMC and 61.3% TAC from that reference.
- This label supports the corneal basal epithelial cell request (CL #3919), whose lead example is Epi-PMC (datasets 3578/3581); most of these cells were Epi-PMC in 3578.

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Leave refine feedback from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add the comment for that dataset (paste as is):

   **Dataset 3580 (label 985779):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal basal epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3919).
   >
   > NB: Despite the name, these are corneal basal cells, not suprabasal: LAMA3 81%, NTRK2 79%, COL17A1 99% and only 7% dividing in this dataset (Corneal_superficial_TDC has LAMA3 19%, NTRK2 15%). They form one basal layer with Corneal_basal_lTAC, which has more dividing cells.

   **Dataset 3579 (label 985749):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal basal epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3919).
   >
   > NB: Despite the name, these are corneal basal cells, not suprabasal. In this dataset: KRT14 94%, TP63 50%, MKI67 2% (Corneal_superficial_TDC: KRT14 55%). The same cells in dataset 3580 carry the basal markers LAMA3 (81%) and NTRK2 (79%).

5. Come back here and run: `just mark-cap-done 129_ocular-surface_corneal-suprabasal-pmc --who "<your name>"`
6. When CL releases the corneal basal epithelial cell term (#3919), update CAP to it.
