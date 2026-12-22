# CAP edit: Fibro_arachnoid

- row_id: 009_optic-nerve_fibro-arachnoid
- atlas: Optic nerve
- project_id: 1080
- dataset_ids: 3591 (current, v2.0, checked 2026-12-22)
- label: Fibro_arachnoid (label id 990274, labelset author_cell_type, 32,368 cells)
- link: https://celltype.info/project/1080/dataset/3591/label/990274

## Current CL mapping
fibroblast (CL:0000057)

## Proposed CL mapping
mesothelial fibroblast of the leptomeninx (CL:4023058)

## Why
- class: under-specific
- evidence: CEMIP, PKP2, BICC1
- markers on CAP: CEMIP, PKP2, BICC1; synonym: arachnoid fibroblast cell
- rationale on CAP: A fibroblast sub cluster that expresses CEMIP and PKP2
- evidence dossier: reports/optic-nerve/evidence/009_optic-nerve_fibro-arachnoid.md
  (mapping check, annotation check, per-cell check, and the review on #110)
- notes: the cells look barrier-like, but CL:4023097 arachnoid barrier cell
  was not chosen: CDH1 and DPP4 are barely detected and the data cannot
  place the cells in the barrier layer. Revisit if the atlas authors'
  tissue images place them there.

## Comment for the refine
> Suggest CL:4023058 mesothelial fibroblast of the leptomeninx in place of
> the generic fibroblast term. Against the dura and pia fibroblasts in this
> dataset, Fibro_arachnoid is the only group with SLC22A6 and SLC22A2 and
> carries TRPM3, CLDN11 and PTGDS, a barrier-like arachnoid profile. We
> did not choose CL:4023097 arachnoid barrier cell because CDH1 and DPP4
> are barely detected and the data cannot place the cells in the barrier
> layer. If tissue images show these cells at the arachnoid barrier,
> CL:4023097 would be the closer term.

## Manual action checklist
1. Log into the CAP website.
2. Locate dataset(s) 3591 for project 1080.
3. Locate the label(s) described above.
4. Change the ontology mapping from the current term to the proposed term (or
   apply whatever fix the notes/evidence describe, if this isn't a simple
   relabel).
5. Paste the comment above into the refine. Then read back with
   `cap feedback https://celltype.info/project/1080/dataset/3591 --full`:
   picking a term can rewrite the synonyms field.
6. Come back here and run: `just mark-cap-done 009_optic-nerve_fibro-arachnoid --who "<your name>"`
