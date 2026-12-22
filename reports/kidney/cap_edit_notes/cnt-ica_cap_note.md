# CAP edit: CNT_ICA (kidney, single cell)

- work item: none yet (found through the CL scan, issue #110)
- atlas: kidney, project_id 1073
- existing feedback on this label: none (checked 2026-12-22)

| Dataset | Labelset | Label | Label id | Cells | Link |
|---|---|---|---|---|---|
| 3565 (single cell) | coarse_annotation | CNT_ICA | 982114 | 5,803 | https://celltype.info/project/1073/dataset/3565/label/982114 |

File on **3565 only**. The same-named label in 3564 (976178, 1,686 cells,
single nucleus, so different cells) is already on CL:4030019 *kidney
connecting tubule intercalated cell*, which fits.

## Current CL mapping
CL:1000849 *kidney distal convoluted tubule epithelial cell*. CAP shows the
name "connecting tubule Intercalated cell", which is not this id's name.

## Proposed CL mapping
CL:4030020 *kidney connecting tubule alpha-intercalated cell* (checked in
OLS4, CL 2026-11-13: not obsolete; "A renal alpha-intercalated cell that is
part of the renal connecting tubule"; parents renal alpha-intercalated
cell and CL:4030019 kidney connecting tubule intercalated cell).

## Why
The label is a connecting tubule type A (alpha) intercalated cell, but the
id is a distal convoluted tubule cell: a different segment and cell type.
CAP's stored name says connecting tubule intercalated cell, so this looks
like the wrong id was picked. "ICA" is read as intercalated cell type A;
if that reading is in doubt, CL:4030019 (the parent) is the safe choice.
Ontology check only; the annotation was taken at face value.

## Comment for the refine
> This label is mapped to CL:1000849 kidney distal convoluted tubule
> epithelial cell, but it is a connecting tubule type A intercalated cell:
> CL:4030020 kidney connecting tubule alpha-intercalated cell. (The same
> label in the single-nucleus dataset uses CL:4030019.)

## Manual action checklist
1. Log in to CAP; open the link above.
2. Refine the ontology term: CL:1000849 → CL:4030020, with the comment above.
3. Read back with `cap feedback <dataset URL> --full`: picking a term can
   rewrite the synonyms field.
4. No work item to mark done yet.

Optional: 3564's CNT_ICA could move from CL:4030019 to CL:4030020 too, for
consistency. That is a better-term fix, not part of the CL scan.
