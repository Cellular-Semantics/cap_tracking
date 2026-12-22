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

File on **all six**, but **not with the same term**: the two 3564 labels
get CL:1001016, the four 3565 labels CL:1001107 (see "3564: a different
term" below). 3564 and 3565 are different assays, so different
cells. Within a dataset the coarse and fine labels hold the same cells, but
each label carries its own mapping (as with VSMC_REN / VSMC_REN+).

## Current CL mapping
CL:1001108, which CL now calls *kidney loop of Henle medullary thick
ascending limb epithelial cell*. CAP still shows the old name, "thin
ascending limb epithelial cell".

## Proposed CL mapping
**3565 labels (4):** CL:1001107 *kidney loop of Henle thin ascending limb epithelial cell*
(checked in OLS4, CL 2026-11-13: not obsolete; "An epithelial cell that is
part of some loop of Henle thin ascending limb"; parents kidney inner
medulla cell and kidney loop of Henle ascending limb epithelial cell).

**3564 labels (2, ATL coarse and fine):** CL:1001016 *kidney loop of Henle
ascending limb epithelial cell* (checked in OLS4, CL 2026-11-13: not
obsolete; "Any kidney loop of Henle epithelial cell that is part of some
ascending limb of loop of Henle"; its children are the thick and the thin
ascending limb terms).

## Why
The id CAP holds now means a **thick** ascending limb cell in the outer
medulla (OLS4: parent CL:1001106 thick ascending limb). ATL is the thin
ascending limb, a different segment, so the current mapping is on the
wrong branch. aATL and aATL_CCL2+ are adaptive states of the same cells;
CL has no state term, so the base type is the best fit (the coverage sweep
records them as needing a state term). Ontology check only; the annotation
was taken at face value.

## 3564: a different term
An annotation check (reports/kidney/evidence/501_kidney_atl.md, 2026-12-22)
found that 3564's ATL lacks the thin limb profile of 3565's ATL. In 3564
ATL, TACSTD2 is in 14% of cells and CRYAB in 5% (3564 DTL: 50%, 46%), while
the thick limb transporter SLC12A1 is in 83% and CASR in 86% (3564 TAL:
100%, 93%); UMOD is low (14%, TAL 93%). It looks like a UMOD-low thick
limb group or cells at the thin-to-thick junction. CL:1001016 holds either
way; the comment asks the authors.

## Comment for the refine (3565 labels)
> CL:1001108 is now "kidney loop of Henle medullary thick ascending limb
> epithelial cell" (CL release 2026-11-13). This label is the thin
> ascending limb, which is CL:1001107 kidney loop of Henle thin ascending
> limb epithelial cell.

## Comment for the refine (3564 labels)
> CL:1001108 is now "kidney loop of Henle medullary thick ascending limb
> epithelial cell" (CL release 2026-11-13). In this single-nucleus dataset
> the ATL cells express the thick limb genes SLC12A1 (83%) and CASR (86%)
> but few thin limb genes (TACSTD2 14%, CRYAB 5%, against 50% and 46% in
> DTL), unlike ATL in the single-cell dataset. Suggest the broader
> CL:1001016 kidney loop of Henle ascending limb epithelial cell until it is
> clear whether these are thin or thick ascending limb cells. Could you
> confirm which they are?

## Manual action checklist
1. Log in to CAP; open each link above.
2. Refine the ontology term: on the four 3565 labels CL:1001108 → CL:1001107;
   on the two 3564 labels CL:1001108 → CL:1001016. Use the matching comment.
3. Read back with `cap feedback <dataset URL> --full`: picking a term can
   rewrite the synonyms field.
4. No work item to mark done yet.
