# CAP edit: colonocytes

- row_id: 506_heoca-lung-organoid_colonocytes
- atlas: HEOCA lung organoid
- project_id: 604
- dataset_ids: 1373,1374
- labels to edit:
  - 1373 level_2 colonocytes (17,041 cells): https://celltype.info/project/604/dataset/1373/label/296530
  - 1374 level_2 colonocytes (14,094 cells): https://celltype.info/project/604/dataset/1374/label/297348
- full note, with the comment to paste into the refine: `reports/heoca-lung-organoid/cap_edit_notes/colonocytes_cap_note.md`

## Current CL mapping
colonocyte (CL:1000347)

## Proposed CL mapping
colonocyte (CL:0019036)

## Why
- class: mis-mapping
- evidence: triage signals: term-relabelled-in-cl name-matches-other-term:above-current
- notes: reports/triage/2026-12-22_heoca-cl-scan-110.candidates.tsv T001: Found by the CL scan (#110, review of CL:1000347 recorded follow_up). CL narrowed CL:1000347 to crypt top colonocyte; the label is general colonocytes, and CL:0019036 is the new general term. 1373 and 1374 have different cell counts (17,041 and 14,094), so not the same cells. Tracker name hints (gut 067/068) are other cells. CAP note: reports/heoca-lung-organoid/cap_edit_notes/colonocytes_cap_note.md.
- section_ref: (none)

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 1373,1374 for project 604.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Paste the comment from the full note into the refine, then read back with
   `cap feedback <dataset URL> --full`: picking a term can rewrite the synonyms.
6. Come back here and run: `just mark-cap-done 506_heoca-lung-organoid_colonocytes --who "<your name>"`
