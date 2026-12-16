# CAP edit: Uveal_Melanocytes

- row_id: 500_ocular-surface_uveal-melanocytes
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3581 (snRNA; the only dataset with this label)
- label: Uveal_Melanocytes (author_cell_type), label 986081, 334 cells
- link: https://celltype.info/project/1077/dataset/3581/label/986081

## Current CL mapping
melanocyte (CL:0000148)

## Proposed CL mapping
uveal melanocyte (CL:4030000)

## Why
- class: under-specific. CL:4030000 sits under melanocyte and is defined as
  a melanocyte of the uvea (iris, ciliary body and choroid).
- The cells are uveal, not conjunctival (% of cells, dataset 3581): MET 83,
  ERBB4 76, NRG3 81, against 5–6 in Conj_Melanocytes. The conjunctival genes
  are low: KIT 17, LEF1 6, TFAP2B 5, PLPPR4 5, against 63–83.
- All samples are anterior (corneoscleral wedge, cornea, sclera), so the cells
  are most likely iris root and ciliary body. The data can't separate those,
  so uveal melanocyte is the right grain; nothing waits on the next CL
  release.
- The same label in the trabecular meshwork atlas (item 006) was remapped to
  CL:4030000.
- The label already has one feedback entry: the marker-list swap filed on
  2026-12-16 (item 018). This is a separate refine for the ontology term.
- Evidence: reports/ocular-surface/evidence/500_ocular-surface_uveal-melanocytes.md

## CAP comment (draft, for the refine)
> These cells express the uveal melanocyte genes MET, ERBB4 and NRG3 (76–83%
> of cells, against 5–6% in Conj_Melanocytes) and lack the conjunctival
> melanocyte genes KIT, LEF1, TFAP2B and PLPPR4. Suggest mapping to the more
> specific 'uveal melanocyte' (CL:4030000).

## Manual action checklist
1. Log into the CAP website.
2. Open the label link above (dataset 3581). Nothing changes in datasets
   3578, 3579 or 3580.
3. Leave refine feedback changing the ontology term from melanocyte
   (CL:0000148) to uveal melanocyte (CL:4030000). Change nothing else; the
   marker lists are covered by the earlier refine.
4. Paste the comment above.
5. Come back here and run: `just mark-cap-done 500_ocular-surface_uveal-melanocytes --who "Maria"`
