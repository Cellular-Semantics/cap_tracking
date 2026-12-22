# CAP edit: tuft cells (HEOCA organoids)

- work item: none yet (found through the CL scan, issue #110)
- atlas: HEOCA organoid atlases (marked as an organoid atlas in the tracker)
- project_id: 604, labelset `level_2`
- existing feedback: one anonymous `agree` on 1373's label (2025-12-28),
  about clustering, not the term. None on 1374's.

| Dataset | Title | Label id | Cells | Link |
|---|---|---|---|---|
| 1373 | human intestine organoid cell atlas | 296528 | 2,203 | https://celltype.info/project/604/dataset/1373/label/296528 |
| 1374 | human endoderm organoid cell atlas | 297341 | 1,873 | https://celltype.info/project/604/dataset/1374/label/297341 |

File on **both**: different cell counts, so not the same set of cells (as
with the colonocytes and enterocytes notes). 1375 (lung organoids) has no
tuft cell label.

## Current CL mapping
CL:0019032, which CL now calls *mature intestinal tuft cell*. CAP still
shows the old name, "intestinal tuft cell".

## Proposed CL mapping
CL:0019046 *intestinal tuft cell* (checked in OLS4, CL 2026-11-13: not
obsolete; "A tuft cell that is part of the intestinal epithelium";
parents tuft cell and intestinal epithelial cell; CL:0019032 now sits
under it).

## Why
CL narrowed CL:0019032 to mature tuft cells: no longer proliferating, with
a fully formed tuft and cytospinules. The label is the general "tuft
cells", and nothing recorded says these organoid cells are mature, so the
current id claims more than the label does. CL:0019046 is the new general
term. Ontology check only; the annotation was taken at face value.

## Comment for the refine
> CL:0019032 has been renamed "mature intestinal tuft cell" (CL release
> 2026-11-13) and now covers mature tuft cells only. The general term is
> now CL:0019046 intestinal tuft cell.

## Manual action checklist
1. Log in to CAP; open each link above.
2. Refine the ontology term on each: CL:0019032 → CL:0019046, with the comment above.
3. Read back with `cap feedback <dataset URL> --full`: picking a term can
   rewrite the synonyms field (currently "intestinal brush cell").
4. No work item to mark done yet.

1373 also has tuft cell labels in other labelsets (`level_3` 295971,
`level_2_original` 296173, `level_3_original` 296142, `cell_type` 296191).
The coverage sweep uses only `level_2`; leave them unless you decide otherwise.
