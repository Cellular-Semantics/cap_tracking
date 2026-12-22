# CAP edit: enterocytes (HEOCA organoids)

- work item: none yet (found through the CL scan, issue #110)
- atlas: HEOCA organoid atlases (marked as an organoid atlas in the tracker)
- project_id: 604, labelset `level_2`
- existing feedback: one anonymous `idk` on 1373's label (2025-12-28)
  asking to separate small and large intestine cells. Not about the term.
  None on 1374's or 1375's.

| Dataset | Title | Label id | Cells | Link |
|---|---|---|---|---|
| 1373 | human intestine organoid cell atlas | 296526 | 42,374 | https://celltype.info/project/604/dataset/1373/label/296526 |
| 1374 | human endoderm organoid cell atlas | 297345 | 31,239 | https://celltype.info/project/604/dataset/1374/label/297345 |
| 1375 | human lung organoid cell atlas | 297927 | 116 | https://celltype.info/project/604/dataset/1375/label/297927 |

File on **all three**: the cell counts differ, so these are not the same
cells.

## Current CL mapping
CL:0000584, which CL now calls *mature enterocyte*. CAP still shows the old
name, "enterocyte".

## Proposed CL mapping
CL:0019033 *enterocyte* (checked in OLS4, CL 2026-11-13: not obsolete; "A
gut absorptive cell that is part of the intestinal epithelium"; CL:0000584
now sits under it).

## Why
The label is the general "enterocytes". The current id now says
*mature*, which nothing in the label claims, and organoid-grown cells may
not be mature. CL:0019033 is the general term. This is the softer of the
three fixes: it removes a claim rather than correcting a clear error.
Ontology check only; the annotation was taken at face value.

## Comment for the refine
> CL:0000584 has been renamed "mature enterocyte" (CL release 2026-11-13).
> The general term for enterocytes is now CL:0019033 enterocyte, which
> makes no claim about maturity.

## Manual action checklist
1. Log in to CAP; open each link above.
2. Refine the ontology term on each: CL:0000584 → CL:0019033, with the comment above.
3. Read back with `cap feedback <dataset URL> --full`.
4. No work item to mark done yet.

**Worth a look, not part of this edit:** 116 cells labelled "enterocytes"
in the *lung* organoid atlas (1375). Intestinal cells in lung organoids are
unexpected; it may be a label carried over from the integrated endoderm
atlas. Not checked.

`level_2_original` in 1373 also has an "enterocytes" label (296144); not
the labelset the coverage sweep uses.
