# CAP edit: Epi-PMC

- row_id: 022_ocular-surface_epi-pmc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578,3581

**This label is in 2 datasets.** Edit each copy:
- dataset 3578 (scRNA, fetal included), label 985644: https://celltype.info/project/1077/dataset/3578/label/985644
- dataset 3581 (snRNA), label 986057: https://celltype.info/project/1077/dataset/3581/label/986057

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check and annotation-check, 2026-12-09):
  - The lower corneal epithelium (basal plus wing cells): KRT12 99%, KRT14 93%, GJB6 93% in 3578.
  - In 3579/3580 the authors split these cells into Corneal_suprabasal_PMC (79%) and Corneal_basal_lTAC (13%), with 4% to Corneal_superficial_TDC and 4% to limbal or conjunctival labels.
  - 3581 (23,875 nuclei) is 95% from cornea samples; KRT15 4%.
  - In 3578, cells from limbus samples are KRT15-high (73%), but the authors' finer labels put most of them (91%) in corneal labels.
- proposal recorded by Maria (accept-proposal, 2026-12-09).
- dossier: `reports/ocular-surface/evidence/022_ocular-surface_epi-pmc.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Change the ontology mapping from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add this curator comment (paste as is):

   > Mapped to corneal epithelial cell (CL:0000575), the finest CL term for this label; CL has no basal, wing or post-mitotic corneal subtypes.
   > The label covers the lower corneal epithelium (KRT12 99%, KRT14 93%, GJB6 93% in 3578). In 3579/3580 the same cells are split into Corneal_suprabasal_PMC (79%) and Corneal_basal_lTAC (13%).

5. Come back here and run: `just mark-cap-done 022_ocular-surface_epi-pmc --who "<your name>"`
