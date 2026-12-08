# CAP edit: Limbus Fibroblasts

- row_id: 202_ocular-surface_limbus-fibroblasts
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3580 (only this dataset has a "Limbus Fibroblasts" label)
- label: Limbus Fibroblasts (author_cell_type), label 985770, 42,132 cells
- link: https://celltype.info/project/1077/dataset/3580/label/985770

## Current CL mapping
keratocyte (CL:0002363)

## Proposed CL mapping
fibroblast (CL:0000057)

## Why
- class: mis-mapping
- CL defines keratocyte as a fibroblast of the corneal stroma. 88% of these
  cells come from limbus samples, and in Uberon the limbus is not part of the
  cornea.
- The limbus-sampled cells mostly lack keratocyte genes (KERA 15%, ALDH3A1
  33%, against at least 91% in Corneal Stromal Keratocytes) and carry an
  activated programme (MMP3, MMP1, CXCL8, IL11). About 4,100 cornea-sampled
  cells look like keratocytes, a minority.
- CL has no limbal fibroblast term (OLS4, 2026-12-08), so fibroblast is the
  best existing term. Revisit if CL adds one.
- No CAP feedback had been filed on this label (2026-12-08).
- Evidence: reports/ocular-surface/evidence/202_ocular-surface_limbus-fibroblasts.md,
  which carries over the annotation and literature checks in
  reports/ocular-surface/evidence/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2.md.
- section_ref: HCA exact-CL coverage report 2026-11-30, section 4.3 (corneal
  stroma / fibroblast).

## Suggested CAP comment
> Remapped from keratocyte (CL:0002363) to fibroblast (CL:0000057).
> Keratocyte is defined as a cell of the corneal stroma, but most cells in
> this label come from limbus samples and lack keratocyte markers (KERA and
> ALDH3A1 detected in 15% and 33% of limbus-sampled cells, against over 90%
> in Corneal Stromal Keratocytes). CL has no limbal fibroblast term yet.

## Manual action checklist
1. Log into the CAP website.
2. Open the label link above (dataset 3580, project 1077). Nothing changes in
   datasets 3578, 3579 or 3581.
3. Change the ontology mapping from keratocyte (CL:0002363) to fibroblast
   (CL:0000057).
4. Optionally add the suggested comment above on CAP.
5. Come back here and run: `just mark-cap-done 202_ocular-surface_limbus-fibroblasts --who "Courtney"`
