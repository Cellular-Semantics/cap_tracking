# CAP edit: Epi-TDC

- row_id: 021_ocular-surface_epi-tdc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578,3581

**This label is in 2 datasets.** Edit each copy:
- dataset 3578 (scRNA, fetal included), label 985643: https://celltype.info/project/1077/dataset/3578/label/985643
- dataset 3581 (snRNA), label 986059: https://celltype.info/project/1077/dataset/3581/label/986059

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check and annotation-check, 2026-12-09):
  - 3581 (50,366 nuclei) is cleanly corneal: 95% from cornea samples; KRT12 96%, KRT3 85%, KRT15 2%, KRT19 5%.
  - 3578 (72,541 cells) is mixed. Cells from cornea samples (about 59%) have the corneal profile (KRT15 12%, KRT19 19%). Cells from limbus samples and the Chen limbal reference (about 28%) are KRT15-high (75 to 78%), like limbal wing cells.
  - The authors' finer labels in 3579/3580 agree: of 62,169 cells that were Epi-TDC, 71% are now corneal labels (mostly Corneal_superficial_TDC) and 26% are Limbus_superficial_TDC_like.
- decision: CL:0000575 on both datasets (Maria, 2026-12-09). It fits the corneal majority; the comment tells the authors about the limbal part of the 3578 label.
- dossier: `reports/ocular-surface/evidence/021_ocular-surface_epi-tdc.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Change the ontology mapping from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add this curator comment (paste as is):

   > Mapped to corneal epithelial cell (CL:0000575), the finest CL term for this label; CL has no corneal layer or stage subtypes.
   > In 3581 the label is corneal (95% of nuclei from cornea samples; KRT15 2%, KRT19 5%).
   > In 3578 about a quarter of the cells are limbal: cells from limbus samples are KRT15-high (about 75%), and in datasets 3579/3580 these same cells are labelled Limbus_superficial_TDC_like (16,339 of 62,169 former Epi-TDC cells). Could 3578 and 3581 use the finer labels of 3579/3580, so the limbal cells can be mapped separately?
   > New CL terms requested for limbal epithelium: corneal limbus epithelial cell (https://github.com/obophenotype/cell-ontology/issues/3908) and corneal limbal wing epithelial cell (https://github.com/obophenotype/cell-ontology/issues/3909).

5. Come back here and run: `just mark-cap-done 021_ocular-surface_epi-tdc --who "<your name>"`
