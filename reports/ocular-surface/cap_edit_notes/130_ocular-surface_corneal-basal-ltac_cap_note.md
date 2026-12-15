# CAP edit: Corneal_basal_lTAC

- row_id: 130_ocular-surface_corneal-basal-ltac
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3579,3580

**This label is in 2 datasets.** Edit each copy, with its own comment (step 4):
- dataset 3579 (scRNA, epithelial subset), label 985750: https://celltype.info/project/1077/dataset/3579/label/985750
- dataset 3580 (scRNA, all cells), label 985790: https://celltype.info/project/1077/dataset/3580/label/985790

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575), as an interim term until CL adds corneal basal epithelial cell (CL #3919, https://github.com/obophenotype/cell-ontology/issues/3919). Most of these cells are not dividing, so #3919 fits the label better than transit amplifying cell of corneal epithelium (CL #3917), which covers only its dividing cells.

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has today.
- evidence (annotation-checks of 2026-12-09; `reports/ocular-surface/evidence/130_ocular-surface_corneal-basal-ltac.md`):
  - Corneal basal cells. 3580 (7,301 cells): LAMA3 82%, NTRK2 79%, COL17A1 99%, ITGB4 68%. Corneal_superficial_TDC has LAMA3 19%, NTRK2 15%.
  - 31% are dividing (MKI67, TOP2A or TK1 detected), against 7% in Corneal_suprabasal_PMC. The non-dividing 69% are just as basal (LAMA3 84%, COL17A1 99%). So this label and Corneal_suprabasal_PMC (129) are one basal layer, split by how many cells are dividing.
  - 3579 (2026-12-08 panels): MKI67 23%, TK1 24%, TP63 71%, KRT14 95%. 3579's expression data could not be pulled on 2026-12-09, so its basal markers come from the same cells in 3580.
  - 128 of the 307 cells that the Li DQ et al. reference (PMID:33388438) called TAC are in this label. "lTAC" is read as "late transit amplifying cell"; the authors have not confirmed this.
- Cited as supporting evidence in CL #3917 (transit amplifying cell of corneal epithelium) and CL #3919 (corneal basal epithelial cell).

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Leave refine feedback from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add the comment for that dataset (paste as is):

   **Dataset 3580 (label 985790):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal basal epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3919).
   >
   > NB: These are corneal basal cells (LAMA3 82%, NTRK2 79%, COL17A1 99% in this dataset), of which 31% are dividing (MKI67, TOP2A or TK1 detected; 7% in Corneal_suprabasal_PMC). The non-dividing cells are just as basal, so this label and Corneal_suprabasal_PMC look like one basal layer split by cell cycle. The dividing subset fits 'transit amplifying cell of corneal epithelium' (https://github.com/obophenotype/cell-ontology/issues/3917).

   **Dataset 3579 (label 985750):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal basal epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3919).
   >
   > NB: In this dataset MKI67 is detected in 23% of cells and TK1 in 24%; most cells are not dividing. The same cells in dataset 3580 carry the basal markers LAMA3 (82%) and NTRK2 (79%), so this label and Corneal_suprabasal_PMC look like one basal layer split by cell cycle. The dividing subset fits 'transit amplifying cell of corneal epithelium' (https://github.com/obophenotype/cell-ontology/issues/3917).

5. Come back here and run: `just mark-cap-done 130_ocular-surface_corneal-basal-ltac --who "<your name>"`
6. When CL releases the corneal basal epithelial cell term (#3919), update CAP to it.
