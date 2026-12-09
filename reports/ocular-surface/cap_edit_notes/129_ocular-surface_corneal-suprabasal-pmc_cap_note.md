# CAP edit: Corneal_suprabasal_PMC

- row_id: 129_ocular-surface_corneal-suprabasal-pmc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3579,3580

**This label is in 2 datasets.** Edit each copy:
- dataset 3579 (scRNA, epithelial subset), label 985749: https://celltype.info/project/1077/dataset/3579/label/985749
- dataset 3580 (scRNA, all cells), label 985779: https://celltype.info/project/1077/dataset/3580/label/985779

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check 2026-12-09; marker panels of 2026-12-08):
  - Corneal: KRT12 99%, KRT3 58%, GJB6 93%, KRT14 94% in 3579; few cells cycling (MKI67 2%, TK1 5%).
  - The same keratin profile as Corneal_basal_lTAC (row 130); the two differ mainly in cell-cycle genes.
  - Its rationale gives 97% PMC and also 61.3% TAC from the Chen reference.
- dossier: `reports/ocular-surface/evidence/129_ocular-surface_corneal-suprabasal-pmc.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Change the ontology mapping from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add this curator comment (paste as is):

   > Mapped to corneal epithelial cell (CL:0000575), the finest CL term for this label; CL has no wing (suprabasal) corneal subtype.
   > Its keratins (KRT12 99%, KRT3 58%, KRT14 94%, GJB6 93%) match Corneal_basal_lTAC; the two labels differ mainly in cell-cycle genes (MKI67 2% here against 23% there), not in layer markers.

5. Come back here and run: `just mark-cap-done 129_ocular-surface_corneal-suprabasal-pmc --who "<your name>"`
