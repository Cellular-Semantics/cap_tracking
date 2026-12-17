# CAP edit: Epi-TAC (remap after CL release)

- row_id: 131_ocular-surface_epi-tac-new-term
- atlas: Ocular surface; project 1077
- label (author_cell_type): 3581 label 986064, 1,770 nuclei: https://celltype.info/project/1077/dataset/3581/label/986064

**Wait:** CL:0020151 transit amplifying cell of corneal epithelium is on CL master (PR #3918, merged 2026-12-15) but was not in OLS4 on 2026-12-17. Before filing, check the id and label in OLS4.

## Current CL mapping
epithelial cell (CL:0000066) on CAP, with Maria's refine of 2026-12-09 to corneal epithelial cell (CL:0000575). That refine's comment said "until closer matching term is available" and linked CL #3917.

## Proposed CL mapping
transit amplifying cell of corneal epithelium (CL:0020151)

## Why
Epi-TAC is corneal (98% of nuclei from cornea samples, KRT12 96%), basal (COL17A1 95%, LAMA3 72%) and the only dividing epithelial label in 3581 (MKI67 40%). CL #3917 asked for this term with Epi-TAC as the example. Evidence: reports/ocular-surface/evidence/131_ocular-surface_epi-tac.md

## CAP comment
> CL has now added 'transit amplifying cell of corneal epithelium' (CL #3917), so suggest it in place of corneal epithelial cell. These nuclei are corneal (KRT12 96%), basal (COL17A1 95%) and dividing (MKI67 40%, against 0% in Epi-PMC and Epi-TDC).

## Manual action checklist
1. Confirm CL:0020151 is in OLS4 with this label.
2. Open the label link and edit your existing refine (CAP keeps one per person per label): change the ontology term to transit amplifying cell of corneal epithelium (CL:0020151) and add the comment.
3. Read the refine back (`cap feedback … --full`) and check that only the term and comment changed; CAP can rewrite synonyms when a term is picked.
4. Run `just mark-cap-done 131_ocular-surface_epi-tac-new-term --who "Maria"`, then set the route back to github_issue.
