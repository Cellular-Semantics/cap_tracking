# CAP edit: CC_VenEndo

- row_id: 204_ocular-surface_cc-venendo
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578,3581

## Current CL mapping
endothelial cell (CL:0000115)

## Proposed CL mapping
blood vessel endothelial cell (CL:0000071)

## Why
- class: under-specific
- evidence: triage signals: label name; expression; literature
- notes: reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T002: Venous-tree endothelium: van Zyl et al. 2022 (doi:10.1073/pnas.2200914119) define CC_VenEndo as endothelium of collector channels, aqueous veins and scleral venous plexus (AQP1, POSTN, COL15A1, ACKR1, SELE). In 3581 only this cluster has ACKR1/SELP/SELE; vs Vascular Endothelium its top genes are SELE, SELP, POSTN. In 3578 it also holds most of 3580's venules (Venule_Sclera, Venule_postCapillary), so vein endothelial cell (CL:0002543) would misfile the venules; no CL term spans vein and venule. No collector-channel term: not justified while the cluster is mostly ordinary venous endothelium.
- section_ref: (none)

## CAP comment (draft, for the refine)

> Venous-tree endothelium: the source study describes CC_VenEndo as endothelium of collector channels, aqueous veins and scleral venous plexus (van Zyl et al. 2022, doi:10.1073/pnas.2200914119). Only this cluster expresses ACKR1, SELP and SELE; no artery or lymphatic markers. It also holds venules, so blood vessel endothelial cell fits all of it; CL has no collector channel term.

Evidence: `reports/ocular-surface/evidence/204_ocular-surface_cc-venendo.md`.

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3578,3581 for project 1077.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Optionally add the evidence above as a curator comment on CAP.
6. Come back here and run: `just mark-cap-done 204_ocular-surface_cc-venendo --who "<your name>"`
