# CAP edit: tuft cells

- row_id: 508_heoca-lung-organoid_tuft-cells
- atlas: HEOCA lung organoid
- project_id: 604
- dataset_ids: 1373,1374
- labels to edit:
  - 1373 level_2 tuft cells (2,203 cells): https://celltype.info/project/604/dataset/1373/label/296528
  - 1374 level_2 tuft cells (1,873 cells): https://celltype.info/project/604/dataset/1374/label/297341
- full note, with the comment to paste into the refine: `reports/heoca-lung-organoid/cap_edit_notes/tuft-cells_cap_note.md`

## Current CL mapping
intestinal tuft cell (CL:0019032)

## Proposed CL mapping
intestinal tuft cell (CL:0019046)

## Why
- class: mis-mapping
- evidence: triage signals: term-relabelled-in-cl name-matches-other-term:above-current
- notes: reports/triage/2026-12-22_heoca-cl-scan-110.candidates.tsv T003: Found by the CL scan (#110, review of CL:0019032 recorded follow_up). CL narrowed CL:0019032 to mature intestinal tuft cell; nothing recorded says these organoid cells are mature, and CL:0019046 is the new general term. Tracker name hint (gut 118) is other cells. CAP note: reports/heoca-lung-organoid/cap_edit_notes/tuft-cells_cap_note.md.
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
6. Come back here and run: `just mark-cap-done 508_heoca-lung-organoid_tuft-cells --who "<your name>"`
