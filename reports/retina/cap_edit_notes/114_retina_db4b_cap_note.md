# CAP edit: DB4b

- row_id: 114_retina_db4b
- atlas: Retina
- project_id: 544
- dataset_ids: 1154,1156 (both current, checked 2026-12-02)
- label: DB4b (labelset author_cell_type, 4,553 cells in each dataset)
- links:
  - https://celltype.info/project/544/dataset/1154/label/211305
  - https://celltype.info/project/544/dataset/1156/label/713436

## Current CL mapping
diffuse bipolar 4 cell (CL:4033031)

## Proposed CL mapping
diffuse bipolar 4b cell (CL:4033096)

## Why
- class: mis-mapping
- evidence: mismapping. Split from '046_retina_db4a-db4b', which incorrectly bundled two distinct CAP clusters into one finding; data/findings.tsv's original export (F016-F019) always had these as separate entries.
- markers on CAP: NOS1AP (canonical: PRSS12); synonym: DB4b cell
- rationale on CAP: Mapped to mouse BC5D, macaque DB4. Known markers are curated from macaque markers.
- mapping check: reports/retina/evidence/114_retina_db4b.md (2026-12-02)
- notes: §5b priority 4 (split from 046_retina_db4a-db4b)
- section_ref: 3;5b

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 1154,1156 for project 544.
3. Locate the label DB4b in both datasets (or open the links above).
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. If you can't edit the mapping directly, leave `refine` feedback on both datasets instead, e.g.
   "Suggest changing ontology mapping to 'diffuse bipolar 4b cell'" (CL:4033096).
6. Come back here and run: `just mark-cap-done 114_retina_db4b`
