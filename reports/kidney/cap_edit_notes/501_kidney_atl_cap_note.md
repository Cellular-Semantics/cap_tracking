# CAP edit: ATL

- row_id: 501_kidney_atl
- atlas: Kidney
- project_id: 1073
- dataset_ids: 3564,3565
- labels to edit:
  - 3564 coarse_annotation ATL (4,708 cells): https://celltype.info/project/1073/dataset/3564/label/976181
  - 3565 coarse_annotation ATL (15,170 cells): https://celltype.info/project/1073/dataset/3565/label/982116
- full note, with the comment to paste into the refine: `reports/kidney/cap_edit_notes/thin-ascending-limb_cap_note.md`

## Current CL mapping
thin ascending limb epithelial cell (CL:1001108)

## Proposed CL mapping
- 3565 label: kidney loop of Henle thin ascending limb epithelial cell (CL:1001107)
- 3564 label: kidney loop of Henle ascending limb epithelial cell (CL:1001016).
  The annotation check found 3564's ATL is not clearly thin limb; see
  reports/kidney/evidence/501_kidney_atl.md and the 3564 comment in the full note.

## Why
- class: mis-mapping
- evidence: triage signals: term-relabelled-in-cl
- notes: reports/triage/2026-12-22_kidney-cl-scan-110.candidates.tsv T001: Found by the CL scan (#110, review of CL:1001108 recorded follow_up). CL relabelled CL:1001108 to medullary THICK ascending limb; ATL is the thin ascending limb, so the mapping is now on the wrong branch. 3564 ATL lists CASR among its markers, usually a thick limb gene; 3565 was called on CLDN10 without UMOD. CAP note: reports/kidney/cap_edit_notes/thin-ascending-limb_cap_note.md.
- section_ref: (none)

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3564,3565 for project 1073.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Paste the comment from the full note into the refine, then read back with
   `cap feedback <dataset URL> --full`: picking a term can rewrite the synonyms.
6. Come back here and run: `just mark-cap-done 501_kidney_atl --who "<your name>"`
