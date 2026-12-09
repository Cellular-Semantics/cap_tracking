# CAP edit: Capillary

- row_id: 205_ocular-surface_capillary
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3580

## Current CL mapping
endothelial cell of artery (CL:1000413)

## Proposed CL mapping
capillary endothelial cell (CL:0002144)

## Why
- class: mis-mapping
- evidence: triage signals: label name; same term and markers as sibling Artery
- notes: reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T003: Mapped to the same term and canonical markers (HEY1, IGFBP3) as its sibling Artery, which looks like a copy. Expression is between artery and venule: arterial markers lower than Artery (HEY1 27% vs 62%, IGFBP3 38% vs 65%), ACKR1 low (12%); its cells split between 3578's arterial-capillary cluster (2,449) and venous cluster (2,873). Face value: capillary endothelial cell.
- section_ref: (none)

## CAP comment (as filed with the refine, 2026-12-09)

> This label's CAP annotation is a copy of the Artery label's: same term, synonym, markers and rationale. CAP's DE shows the cells are small-vessel endothelium on the arterial side (SEMA3G, CXCL12, BTNL9 vs Venule_Sclera), without Artery's stress genes (HMOX1, MMP1). Capillary endothelial cell, as the authors named it, fits better than artery.

Also changed in the same refine: synonym "arterial endothelial cell" (copied
from Artery) to "capillary EC"; CAP set the category to microvascular
endothelial cell. The stored marker lists are still Artery's copy.

Evidence: `reports/ocular-surface/evidence/205_ocular-surface_capillary.md`.

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3580 for project 1077.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Optionally add the evidence above as a curator comment on CAP.
6. Come back here and run: `just mark-cap-done 205_ocular-surface_capillary --who "<your name>"`
