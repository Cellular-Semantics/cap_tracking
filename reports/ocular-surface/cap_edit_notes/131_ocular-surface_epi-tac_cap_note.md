# CAP edit: Epi-TAC

- row_id: 131_ocular-surface_epi-tac
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3581

Label:
- dataset 3581 (snRNA), label 986064: https://celltype.info/project/1077/dataset/3581/label/986064

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check 2026-12-09; 3581 panel of 2026-12-08):
  - Corneal: 98% of nuclei from cornea samples; KRT12 96%, KRT3 63%, KRT15 3%.
  - Cycling: MKI67 40%.
  - Rationale: 77.7% K_Epi-TA ("K" = cornea) from the Sanes reference.
- CL's transit amplifying cell (CL:0009010) is not under epithelial cell and has only gut subtypes, so it would drop the cornea.
- dossier: `reports/ocular-surface/evidence/131_ocular-surface_epi-tac.md`

## Manual action checklist
1. Log into the CAP website.
2. Open the label above (project 1077).
3. Change the ontology mapping from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add this curator comment (paste as is):

   > Mapped to corneal epithelial cell (CL:0000575), the finest CL term for this label; CL has no corneal transit amplifying subtype (CL:0009010 transit amplifying cell has only gut subtypes).
   > Corneal (98% of nuclei from cornea samples; KRT12 96%) and cycling (MKI67 40%).

5. Come back here and run: `just mark-cap-done 131_ocular-surface_epi-tac --who "<your name>"`
