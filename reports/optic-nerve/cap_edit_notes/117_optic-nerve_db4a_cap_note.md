# CAP edit: DB4a

- row_id: 117_optic-nerve_db4a
- atlas: Optic nerve
- project_id: 1080
- dataset_ids: 3591
- label: DB4a (label id 990209, labelset author_cell_type, 2,117 cells)
- link: https://celltype.info/project/1080/dataset/3591/label/990209

## Current CL mapping
diffuse bipolar 4 cell (CL:4033031)

## Proposed CL mapping
diffuse bipolar 4a cell (CL:4033095)

## Why
- class: mis-mapping
- evidence: mis-mapping; split from 075_optic-nerve_db4a-db4b, which incorrectly bundled two distinct clusters together.
- markers on CAP: TTR, LINC01915 (canonical: TTR); synonym: DB4 cell
- rationale on CAP: Predicted as DB4a based on human retina cell atlas reference using scArches
- mapping check: reports/optic-nerve/evidence/075_optic-nerve_db4a-db4b.md (2026-12-02)
- notes: mirrors 046_retina_db4a-db4b, independently present in this separate atlas/project (findings.tsv F031)
- section_ref: (none)

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3591 for project 1080.
3. Locate the label DB4a (or open the link above).
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. If you can't edit the mapping directly, leave `refine` feedback instead, e.g.
   "Suggest changing ontology mapping to 'diffuse bipolar 4a cell'" (CL:4033095).
6. Come back here and run: `just mark-cap-done 117_optic-nerve_db4a`
