# CAP edit: Corneal_Superficial_Epi (remap after CL release)

- row_id: 132_ocular-surface_corneal-superficial-epi
- atlas: Ocular surface; project 1077
- label (author_cell_type): 3581 label 986056, 5,330 nuclei: https://celltype.info/project/1077/dataset/3581/label/986056 (only in 3581)

**Wait:** CL:0020147 corneal superficial epithelial cell is on CL master (PR #3915, merged 2026-12-10) but was not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4.

## Current CL mapping
corneal epithelial cell (CL:0000575), as the authors mapped it. No feedback has been filed on this label (checked 2026-12-17), so this is a new refine, not an edit of an earlier one.

## Proposed CL mapping
corneal superficial epithelial cell (CL:0020147)

## Why
The outer corneal layer: 95% of nuclei from cornea samples, superficial markers high (KRT24 87%, BCAS1 94%, MUC16 100%), basal markers low (COL17A1 17%, LAMA3 6%), and not limbal (KRT15 20%) or conjunctival (KRT13 11%). Distinct from Epi-TDC, which is KRT12/KRT3-high and KRT24/BCAS1-lower (40%, 33%). CL #3914 asked for this term with this label as the example. Evidence: reports/ocular-surface/evidence/132_ocular-surface_corneal-superficial-epi.md

## CAP comment
> CL has added 'corneal superficial epithelial cell' (CL #3914), which fits this label better than corneal epithelial cell. These nuclei have the outer corneal layer profile: KRT24 87%, BCAS1 94% and MUC16 100%, with basal markers low (COL17A1 17%, LAMA3 6%) and little limbal (KRT15 20%) or conjunctival (KRT13 11%) signal.

## Manual action checklist
1. Confirm CL:0020147 is in OLS4 with this label.
2. Open the label link and leave refine feedback changing the ontology term from corneal epithelial cell (CL:0000575) to corneal superficial epithelial cell (CL:0020147), and paste the comment.
3. Read the refine back (`cap feedback … --full`) and check that only the term changed; CAP can rewrite synonyms when a term is picked.
4. Run `just mark-cap-done 132_ocular-surface_corneal-superficial-epi --who "Maria"`, then set the route back to github_issue.
