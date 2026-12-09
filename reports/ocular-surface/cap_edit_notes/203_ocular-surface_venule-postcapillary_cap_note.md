# CAP edit: Venule_postCapillary

- row_id: 203_ocular-surface_venule-postcapillary
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3580

## Current CL mapping
capillary endothelial cell (CL:0002144)

## Proposed CL mapping
endothelial cell of venule (CL:1000414)

## Why
- class: mis-mapping
- evidence: triage signals: label name; expression
- notes: reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T001: Venous side, not capillary: ACKR1 27%, SELE 35%, NR2F2 36%, no arterial markers (GJA5 0%, SEMA3G 0.2%); 98% of its cells sit in 3578's venous cluster CC_VenEndo. Strongly activated (MMP1 72%, SERPINE1 81%). RGCC (the authors' marker) is as common in Artery, so does not argue for capillary; CA4 absent. Sibling Venule_Sclera is already CL:1000414. Expression read from 3578 per cell (CAP services fail for 3580).
- section_ref: (none)

## CAP comment (draft, for the refine)

> Venous, not capillary: venule markers ACKR1 27%, SELE 35%, NR2F2 36%, no artery markers (GJA5 0%, SEMA3G 0.2%), and 98% of these cells cluster with venous endothelium in dataset 3578. ACKR1 marks venular endothelium (Thiriot et al. 2017, doi:10.1186/s12915-017-0381-7). Sibling Venule_Sclera already uses endothelial cell of venule.

Evidence: `reports/ocular-surface/evidence/203_ocular-surface_venule-postcapillary.md`.

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3580 for project 1077.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Optionally add the evidence above as a curator comment on CAP.
6. Come back here and run: `just mark-cap-done 203_ocular-surface_venule-postcapillary --who "<your name>"`
