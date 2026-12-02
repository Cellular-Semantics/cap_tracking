# CAP edit: DB4a

- row_id: 113_retina_db4a
- atlas: Retina
- project_id: 544
- dataset_ids: 1154,1156 (both current, checked 2026-12-02)
- label: DB4a (labelset author_cell_type, 44,604 cells in each dataset)
- links:
  - https://celltype.info/project/544/dataset/1154/label/211302
  - https://celltype.info/project/544/dataset/1156/label/713435

## Current CL mapping
diffuse bipolar 4 cell (CL:4033031)

## Proposed CL mapping
diffuse bipolar 4a cell (CL:4033095)

## Why
- class: mis-mapping
- evidence: mismapping. Split from '046_retina_db4a-db4b', which incorrectly bundled two distinct CAP clusters into one finding; data/findings.tsv's original export (F016-F019) always had these as separate entries.
- markers on CAP: DIRC3, KCNJ3, LINC01915, PTPRK (canonical: TTR); synonym: DB4 cell
- rationale on CAP: Mapped to mouse BC5A, macaque DB4. Known markers are curated from macaque markers.
- mapping check: reports/retina/evidence/113_retina_db4a.md (2026-12-02)
- notes: §5b priority 4 (split from 046_retina_db4a-db4b)
- section_ref: 3;5b

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 1154,1156 for project 544.
3. Locate the label DB4a in both datasets (or open the links above).
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. If you can't edit the mapping directly, leave `refine` feedback on both datasets instead, e.g.
   "Suggest changing ontology mapping to 'diffuse bipolar 4a cell'" (CL:4033095).
6. Come back here and run: `just mark-cap-done 113_retina_db4a`
