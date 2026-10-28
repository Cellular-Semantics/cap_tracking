# CAP edit: Secretory Progenitors

- row_id: 071_gut_secretory-progenitors
- atlas: Gut
- project_id: 1030
- dataset_ids: not recorded on this tracker row; per `data/archive/2026_01_09_ols_report.csv` rows 10/37, this label appears in datasets 3397 ("Epithelial Lineage") and 3400 ("All Cells")

## Current CL mapping
secretory epithelial cell (CL:1100001)

## Proposed CL mapping
transit amplifying cell of small intestine (CL:0009012)

## Why
- class: new-term-requested-by-curators; interim-mapping-available
- evidence: current mapping is not even an intestinal term
- notes: curator claim correct ('no intestinal term'); §5c gives closer interim mapping
- section_ref: 5a;5c

**This is an interim fix, not the final answer.** A new-term request for the
more precise "secretory progenitor cell" has already been filed against
cell-ontology: https://github.com/obophenotype/cell-ontology/issues/3804.
`CL:0009012` is only the closer *existing* term to swap to now so the
dataset stops showing a mapping that isn't even intestinal. If/when that NTR
is merged, this label should be revisited and remapped again to the new
term — track that as a future row rather than assuming this edit is final.

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) (see above) for project 1030.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Optionally add the evidence above as a curator comment on CAP.
6. Come back here and run: `just mark-cap-done 071_gut_secretory-progenitors`
