# CAP edit: CNT_ICA

- row_id: 505_kidney_cnt-ica
- atlas: Kidney
- project_id: 1073
- dataset_ids: 3565
- labels to edit:
  - 3565 coarse_annotation CNT_ICA (5,803 cells): https://celltype.info/project/1073/dataset/3565/label/982114
- full note, with the comment to paste into the refine: `reports/kidney/cap_edit_notes/cnt-ica_cap_note.md`

## Current CL mapping
connecting tubule Intercalated cell (CL:1000849)

## Proposed CL mapping
kidney connecting tubule alpha-intercalated cell (CL:4030020)

## Why
- class: mis-mapping
- evidence: triage signals: term-relabelled-in-cl
- notes: reports/triage/2026-12-22_kidney-cl-scan-110.candidates.tsv T005: Found by the CL scan (#110, review of CL:1000849 recorded follow_up). In 3565 a connecting tubule type A intercalated cell (canonical SLC26A7, SLC4A1) is mapped to a distal convoluted tubule term; CAP's stored name says connecting tubule intercalated cell, so the wrong id was picked. 3564's CNT_ICA already uses CL:4030019 and is not included. 'ICA' read as type A; CL:4030019 is the safe fallback. CAP note: reports/kidney/cap_edit_notes/cnt-ica_cap_note.md.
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
6. Come back here and run: `just mark-cap-done 505_kidney_cnt-ica --who "<your name>"`
