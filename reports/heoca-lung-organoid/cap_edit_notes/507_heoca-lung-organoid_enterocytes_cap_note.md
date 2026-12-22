# CAP edit: enterocytes

- row_id: 507_heoca-lung-organoid_enterocytes
- atlas: HEOCA lung organoid
- project_id: 604
- dataset_ids: 1373,1374,1375
- labels to edit:
  - 1373 level_2 enterocytes (42,374 cells): https://celltype.info/project/604/dataset/1373/label/296526
  - 1374 level_2 enterocytes (31,239 cells): https://celltype.info/project/604/dataset/1374/label/297345
  - 1375 level_2 enterocytes (116 cells): https://celltype.info/project/604/dataset/1375/label/297927
- full note, with the comment to paste into the refine: `reports/heoca-lung-organoid/cap_edit_notes/enterocytes_cap_note.md`

## Current CL mapping
enterocyte (CL:0000584)

## Proposed CL mapping
enterocyte (CL:0019033)

## Why
- class: mis-mapping
- evidence: triage signals: term-relabelled-in-cl name-matches-other-term:above-current
- notes: reports/triage/2026-12-22_heoca-cl-scan-110.candidates.tsv T002: Found by the CL scan (#110, review of CL:0000584 recorded follow_up). CL relabelled CL:0000584 to mature enterocyte; CL:0019033 is the new general term. CAP lists synonyms 'differentiated enterocyte | mature enterocyte', possibly copied from CL's old synonyms: mapping-check should decide whether the authors meant mature cells. 116 cells in the lung organoid atlas (1375) are odd. Tracker name hints (gut 070) are other cells. CAP note: reports/heoca-lung-organoid/cap_edit_notes/enterocytes_cap_note.md.
- section_ref: (none)

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 1373,1374,1375 for project 604.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Paste the comment from the full note into the refine, then read back with
   `cap feedback <dataset URL> --full`: picking a term can rewrite the synonyms.
6. Come back here and run: `just mark-cap-done 507_heoca-lung-organoid_enterocytes --who "<your name>"`
