# CAP edit: aATL_CCL2+

- row_id: 504_kidney_aatl-ccl2-plus
- atlas: Kidney
- project_id: 1073
- dataset_ids: 3565
- labels to edit:
  - 3565 fine_annotation aATL_CCL2+ (5,582 cells): https://celltype.info/project/1073/dataset/3565/label/982276
- full note, with the comment to paste into the refine: `reports/kidney/cap_edit_notes/thin-ascending-limb_cap_note.md`

## Current CL mapping
thin ascending limb epithelial cell (CL:1001108)

## Proposed CL mapping
kidney loop of Henle thin ascending limb epithelial cell (CL:1001107)

## Why
- class: mis-mapping
- evidence: triage signals: term-relabelled-in-cl
- notes: reports/triage/2026-12-22_kidney-cl-scan-110.candidates.tsv T004: Adaptive state of the thin ascending limb (KPMP a-prefix); CL has no state term, so the base type CL:1001107 is the best existing fit (coverage records it as needing a state term). Same CL:1001108 problem as ATL. CAP note: reports/kidney/cap_edit_notes/thin-ascending-limb_cap_note.md.
- section_ref: (none)

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3565 for project 1073.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Paste the comment from the full note into the refine, then read back with
   `cap feedback <dataset URL> --full`: picking a term can rewrite the synonyms.
6. Come back here and run: `just mark-cap-done 504_kidney_aatl-ccl2-plus --who "<your name>"`
