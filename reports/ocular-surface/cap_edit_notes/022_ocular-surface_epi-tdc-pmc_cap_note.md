# CAP edit: Epi-TDC/PMC

- row_id: 022_ocular-surface_epi-tdc-pmc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578,3581

**This label is in 2 datasets.** Edit each copy:
- dataset 3578 (scRNA, fetal included), label 985645: https://celltype.info/project/1077/dataset/3578/label/985645
- dataset 3581 (snRNA), label 986062: https://celltype.info/project/1077/dataset/3581/label/986062

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check and annotation-check, 2026-12-09):
  - Corneal epithelium between the PMC and TDC stages, KRT12 96% in 3578. The authors' finer labels in 3579/3580 put all of it in Corneal_superficial_TDC.
  - In 3578, 9,611 of the 17,770 cells come from corneo-scleral junction (limbus) samples; those are KRT15 48% against 19% in cornea-sample cells. The authors' rationale also says "all from chen_cornea and chen_limbus".
  - The 3581 rationale says "not sure whether we should keep this cluster".
- The matching new-term item was retired (2026-12-09): a transitional state needs no CL term of its own.
- proposal recorded by Maria (accept-proposal, 2026-12-09).
- dossier: `reports/ocular-surface/evidence/022_ocular-surface_epi-tdc-pmc.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Change the ontology mapping from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add this curator comment (paste as is):

   > Mapped to corneal epithelial cell (CL:0000575), the finest CL term for this label; CL has no corneal stage subtypes.
   > In 3579/3580 these cells are labelled Corneal_superficial_TDC. Note: in 3578 just over half of the cells come from corneo-scleral junction (limbus) samples and are more often KRT15+ (48% against 19% in cornea-sample cells), so the label may include some limbal cells.

5. Come back here and run: `just mark-cap-done 022_ocular-surface_epi-tdc-pmc --who "<your name>"`
