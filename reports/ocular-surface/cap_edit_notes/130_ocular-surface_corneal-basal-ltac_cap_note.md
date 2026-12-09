# CAP edit: Corneal_basal_lTAC

- row_id: 130_ocular-surface_corneal-basal-ltac
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3579,3580

**This label is in 2 datasets.** Edit each copy:
- dataset 3579 (scRNA, epithelial subset), label 985750: https://celltype.info/project/1077/dataset/3579/label/985750
- dataset 3580 (scRNA, all cells), label 985790: https://celltype.info/project/1077/dataset/3580/label/985790

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check 2026-12-09; marker panels of 2026-12-08):
  - Corneal: KRT12 100%, KRT14 95%, GJB6 96% in 3579.
  - The cycling corneal cells: MKI67 23%, TOP2A 25%, TK1 24%, against 2 to 5% in Corneal_suprabasal_PMC.
  - Layer keratins match Corneal_suprabasal_PMC; TP63 is a little higher (71% against 50%).
- CL's transit amplifying cell (CL:0009010) is not under epithelial cell and has only gut subtypes, so it would drop the cornea.
- dossier: `reports/ocular-surface/evidence/130_ocular-surface_corneal-basal-ltac.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Change the ontology mapping from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add this curator comment (paste as is):

   > Mapped to corneal epithelial cell (CL:0000575), the finest CL term for this label; CL has no corneal basal or transit amplifying subtype.
   > These are the cycling corneal epithelial cells (MKI67 23%, TK1 24%, against 2 to 5% in Corneal_suprabasal_PMC). Their layer keratins match Corneal_suprabasal_PMC, so the basal/suprabasal split looks like a cycling split.

5. Come back here and run: `just mark-cap-done 130_ocular-surface_corneal-basal-ltac --who "<your name>"`
