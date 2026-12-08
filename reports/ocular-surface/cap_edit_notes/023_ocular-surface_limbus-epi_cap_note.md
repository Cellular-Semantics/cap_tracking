# CAP edit: Limbus_Epi

- row_id: 023_ocular-surface_limbus-epi
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3581
- label: Limbus_Epi (label 986066, labelset author_cell_type)
- link: https://celltype.info/project/1077/dataset/3581/label/986066

## Current CL mapping
epithelial cell (CL:0000066)

## Proposed CL mapping (interim)
stratified squamous epithelial cell (CL:0000240)

**Do not use the tracker's proposed term.** The tracker still shows
limbal epithelial stem cell of cornea (CL:4033093), copied from the old
spreadsheet by the 2026-12-03 migration. The evidence dossier rejects it:
that term is defined as basal-layer stem cells, and this label is mostly
limbal wing (suprabasal) cells. The stem cells are labelled separately in
this dataset as LPC. The tracker's proposal will be corrected separately.

This is an interim fix. CL has no limbal epithelial cell term. A new-term
request for "corneal limbal wing epithelial cell" is drafted in
`reports/ocular-surface/cl_term_requests/023_ocular-surface_limbus-epi_ntr.md`,
with its parent "corneal limbus epithelial cell" in
`023_ocular-surface_limbus-epi-parent-term_ntr.md` (same folder).
Once CL adds it, the label should be remapped to the new term.

## Why
- class: under-specific (best existing term), new term needed
- evidence: the full ladder is in `reports/ocular-surface/evidence/023_ocular-surface_limbus-epi.md`
  (mapping-check, annotation-check and literature-check, all 2026-12-08).
  - 68% of the nuclei are from limbus samples and match the published limbal
    wing profile: KRT15+ KRT12+ GJB6+ (van Zyl et al. 2022, PMID:35858321).
  - They are neither stem cells nor conjunctival cells.
  - CL:0000240 is the most specific existing CL term that is true of every
    nucleus in the label.
- caveat: about a third of the nuclei come from central cornea samples and
  look like corneal wing cells. That is worth raising with the atlas authors
  in a CAP comment.

## Manual action checklist
1. Log into the CAP website.
2. Open dataset 3581 of project 1077, label Limbus_Epi (link above).
3. Change the ontology mapping from epithelial cell (CL:0000066) to
   stratified squamous epithelial cell (CL:0000240).
4. Optionally leave a curator comment: these cells match limbal wing
   epithelium (KRT15+ KRT12+ GJB6+, PMID:35858321); a CL term for them has
   been requested. Also mention the cornea-sample third.
5. Come back here and run: `just mark-cap-done 023_ocular-surface_limbus-epi --who "<your name>"`
