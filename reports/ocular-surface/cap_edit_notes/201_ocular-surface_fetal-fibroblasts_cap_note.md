# CAP edit: Fetal Fibroblasts

- row_id: 201_ocular-surface_fetal-fibroblasts
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578
- labelset: author_cell_type
- label: Fetal Fibroblasts (label 985661, 7,244 cells)
- CAP link: https://celltype.info/project/1077/dataset/3578/label/985661
- evidence dossier: reports/ocular-surface/evidence/201_ocular-surface_fetal-fibroblasts.md

## Current CL mapping
fibroblast (CL:0000057)

## Proposed CL mapping
embryonic fibroblast (CL:2000042)

## Why
- class: under-specific
- evidence: (not recorded)
- notes: reports/triage/2026-12-07_ocular-surface.candidates.tsv T002: Added by hand 2026-12-07 after a full ladder check (mapping, annotation, literature) at Courtney's request; triage gave no signal. Mapped to root fibroblast; embryonic fibroblast (CL:2000042) fits (Uberon fetus = late embryo, an embryo). 97% fetal cells, NR2F1/FOXC1/PITX2/RARB signature resembling periocular mesenchyme, but timing, ALDH1A2 and mixed mural signal argue against a new term from this label. Route: CAP edit.
- section_ref: (none)

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3578 for project 1077.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Optionally add the evidence above as a curator comment on CAP.
6. Come back here and run: `just mark-cap-done 201_ocular-surface_fetal-fibroblasts --who "<your name>"`
