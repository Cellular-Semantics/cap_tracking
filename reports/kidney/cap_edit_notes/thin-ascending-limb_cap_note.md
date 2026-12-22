# CAP edit: thin ascending limb labels (kidney)

- work item: none yet (found through the CL scan, issue #110)
- atlas: kidney, project_id 1073
- existing feedback on these labels: none (checked 2026-12-22)

| Dataset | Labelset | Label | Label id | Cells | Link |
|---|---|---|---|---|---|
| 3564 (single nucleus) | coarse_annotation | ATL | 976181 | 4,708 | https://celltype.info/project/1073/dataset/3564/label/976181 |
| 3564 (single nucleus) | fine_annotation | ATL | 976789 | 4,708 | https://celltype.info/project/1073/dataset/3564/label/976789 |
| 3565 (single cell) | coarse_annotation | ATL | 982116 | 15,170 | https://celltype.info/project/1073/dataset/3565/label/982116 |
| 3565 (single cell) | fine_annotation | ATL | 982266 | 15,170 | https://celltype.info/project/1073/dataset/3565/label/982266 |
| 3565 (single cell) | coarse_annotation | aATL | 982120 | 5,582 | https://celltype.info/project/1073/dataset/3565/label/982120 |
| 3565 (single cell) | fine_annotation | aATL_CCL2+ | 982276 | 5,582 | https://celltype.info/project/1073/dataset/3565/label/982276 |

File on **all six**. 3564 and 3565 are different assays, so different
cells. Within a dataset the coarse and fine labels hold the same cells, but
each label carries its own mapping (as with VSMC_REN / VSMC_REN+).

## Current CL mapping
CL:1001108, which CL now calls *kidney loop of Henle medullary thick
ascending limb epithelial cell*. CAP still shows the old name, "thin
ascending limb epithelial cell".

## Proposed CL mapping
CL:1001107 *kidney loop of Henle thin ascending limb epithelial cell*
(checked in OLS4, CL 2026-11-13: not obsolete; "An epithelial cell that is
part of some loop of Henle thin ascending limb"; parents kidney inner
medulla cell and kidney loop of Henle ascending limb epithelial cell).

## Why
The id CAP holds now means a **thick** ascending limb cell in the outer
medulla (OLS4: parent CL:1001106 thick ascending limb). ATL is the thin
ascending limb, a different segment, so the current mapping is on the
wrong branch. aATL and aATL_CCL2+ are adaptive states of the same cells;
CL has no state term, so the base type is the best fit (the coverage sweep
records them as needing a state term). Ontology check only; the annotation
was taken at face value.

## Comment for the refine
> CL:1001108 is now "kidney loop of Henle medullary thick ascending limb
> epithelial cell" (CL release 2026-11-13). This label is the thin
> ascending limb, which is CL:1001107 kidney loop of Henle thin ascending
> limb epithelial cell.

## Manual action checklist
1. Log in to CAP; open each link above.
2. Refine the ontology term on each: CL:1001108 → CL:1001107, with the comment above.
3. Read back with `cap feedback <dataset URL> --full`: picking a term can
   rewrite the synonyms field.
4. No work item to mark done yet.
