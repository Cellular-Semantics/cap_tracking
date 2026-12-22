# CAP edit: Villus Tip Enterocytes

**Status: already filed.** Maria filed this refine on 2026-11-18, before
this note was drafted. Read back on 2026-12-22 with `cap feedback --full`:
CL:0000584 → CL:1000334, comment "updating ontology mapping to new term",
synonyms unchanged. Nothing more to do.

- work item: none yet (found through the CL scan, issue #110)
- atlas: Gut (HGCA v5.0)
- project_id: 1070
- dataset: 3546 (Epithelial), label id 951572, 62,858 cells, labelset `hgca_celltype_v1`
  - https://celltype.info/project/1070/dataset/3546/label/951572
- not filed on 3548 (All Cells): same cells, as for the other gut labels
- existing feedback on this label: Maria's refine of 2026-11-18 (see
  status above). The 2026-12-22 check that found none was wrong.

## Current CL mapping
CL:0000584, which CL now calls *mature enterocyte*. CAP still shows the old
name, "enterocyte".

## Proposed CL mapping
CL:1000334 *villus tip enterocyte* (checked in OLS4, CL 2026-11-13: not
obsolete; parents CL:0000584 mature enterocyte, CL:1000335 enterocyte of
epithelium of intestinal villus).

## Why
The label names the cell type exactly, and CL has an exact term for it,
under the current mapping. Ontology check only; the annotation was taken
at face value.

## Comment for the refine
> CL now has an exact term for this population: CL:1000334 villus tip
> enterocyte, a subtype of the current CL:0000584 (now named "mature
> enterocyte").

## Manual action checklist
1. Log in to CAP and open the link above.
2. Refine the ontology term: CL:0000584 → CL:1000334, with the comment above.
3. Read it back with `cap feedback https://celltype.info/project/1070/dataset/3546 --full`:
   picking a term can rewrite the synonyms field.
4. There is no work item to mark done yet; record it in the tracker once
   one exists.
