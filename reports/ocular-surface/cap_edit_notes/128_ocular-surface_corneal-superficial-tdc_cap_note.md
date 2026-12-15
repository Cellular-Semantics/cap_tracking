# CAP edit: Corneal_superficial_TDC

- row_id: 128_ocular-surface_corneal-superficial-tdc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3579,3580

**This label is in 2 datasets.** Edit each copy:
- dataset 3579 (scRNA, epithelial subset), label 985751: https://celltype.info/project/1077/dataset/3579/label/985751
- dataset 3580 (scRNA, all cells), label 985792: https://celltype.info/project/1077/dataset/3580/label/985792

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping
corneal epithelial cell (CL:0000575)

## Why
- class: under-specific. CL:0000575 sits under epithelial cell and has no subtypes, so it is the finest term CL has.
- evidence (mapping-check 2026-12-09; marker panel of 2026-12-08):
  - Corneal: KRT12 99%, KRT3 82% in 3579.
  - Mixes wing and superficial cells: KRT24 51% and BCAS1 20%, against 87% and 94% in the outermost-layer label Corneal_Superficial_Epi of 3581.
  - 15,148 of its 63,553 cells (24%) come from corneo-scleral junction samples.
  - Its rationale gives only 2.8% TDC from the Chen reference.
- A finer term for the outermost corneal cells has been requested (CL #3914, from row 132). This label is not a clean example of it, so CL:0000575 stays.
- dossier: `reports/ocular-surface/evidence/128_ocular-surface_corneal-superficial-tdc.md`

## Manual action checklist
1. Log into the CAP website.
2. Open each label above (project 1077).
3. Leave refine feedback from epithelial cell (CL:0000066) to corneal epithelial cell (CL:0000575).
4. Add the comment for that dataset (paste as is):

   **Dataset 3580 (label 985792):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal superficial epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3914).
   >
   > NB: This label looks like a mix of wing and superficial corneal cells rather than only the outermost layer. In this dataset: KRT12 99%, KRT3 82%, GJB6 79%, with few basal markers (LAMA3 19%, NTRK2 15%) and almost no dividing cells (MKI67 0.3%). 24% of its cells come from corneo-scleral junction samples. The rationale's 2.8% TDC match to the Chen reference seems low for a "superficial TDC" label.

   **Dataset 3579 (label 985751):**

   > Suggest changing ontology mapping to 'corneal epithelial cell' until a closer matching term is available ('corneal superficial epithelial cell': https://github.com/obophenotype/cell-ontology/issues/3914).
   >
   > NB: This label looks like a mix of wing and superficial corneal cells rather than only the outermost layer. In this dataset: KRT12 99%, KRT3 82%, but the superficial markers KRT24 (51%) and BCAS1 (20%) are well below the snRNA label Corneal_Superficial_Epi in dataset 3581 (87% and 94%). 24% of its cells come from corneo-scleral junction samples.

5. Come back here and run: `just mark-cap-done 128_ocular-surface_corneal-superficial-tdc --who "<your name>"`
6. When CL releases a term for these cells, update CAP to it.
