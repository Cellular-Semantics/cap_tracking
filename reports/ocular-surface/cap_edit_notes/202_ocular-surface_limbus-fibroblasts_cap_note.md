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
  33%), where limbus-sampled cells in Corneal Stromal Keratocytes have them
  (72%, 80%). So the difference is in the cells, not the tissue. They carry
  an activated programme (MMP3, MMP1, CXCL8, IL11). About 4,100
  cornea-sampled cells look like keratocytes, a minority.
- CL has no limbal fibroblast term (OLS4, 2026-12-08), so fibroblast is the
  best existing term. Revisit if CL adds one.
- No CAP feedback had been filed on this label (2026-12-08).
- Evidence: reports/ocular-surface/evidence/202_ocular-surface_limbus-fibroblasts.md,
  which carries over the annotation and literature checks in
  reports/ocular-surface/evidence/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2.md.
- section_ref: HCA exact-CL coverage report 2026-11-30, section 4.3 (corneal
  stroma / fibroblast).

## CAP comment (as filed with the refine, 2026-12-08)
> Most cells are limbus-sampled and lack keratocyte markers (KERA 15%,
> ALDH3A1 33%, vs 72% and 80% in limbus-sampled Corneal Stromal
> Keratocytes). They look like limbal stromal fibroblasts; CL has no limbal
> fibroblast term yet.

Done: Courtney filed this as refine feedback on CAP on 2026-12-08
(keratocyte CL:0002363 to fibroblast CL:0000057). The refine also replaced
the synonyms "corneal fibroblast, corneal keratocyte" with "unknown".

## Manual action checklist
1. Log into the CAP website.
2. Open the label link above (dataset 3580, project 1077). Nothing changes in
   datasets 3578, 3579 or 3581.
3. Change the ontology mapping from keratocyte (CL:0002363) to fibroblast
   (CL:0000057).
4. Optionally add the suggested comment above on CAP.
5. Come back here and run: `just mark-cap-done 202_ocular-surface_limbus-fibroblasts --who "Courtney"`
