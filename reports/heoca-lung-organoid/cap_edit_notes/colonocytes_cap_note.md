# CAP edit: colonocytes (HEOCA organoids)

- work item: none yet (found through the CL scan, issue #110)
- atlas: HEOCA organoid atlases (marked as an organoid atlas in the tracker)
- project_id: 604, labelset `level_2`
- existing feedback: one anonymous `idk` on 1373's label (2025-12-28)
  questioning the markers (asks about BEST4, OTOP2, CA7, GUCA2A/B, SPIB,
  APOA1, APOA4). Not about the term. None on 1374's.

| Dataset | Title | Label id | Cells | Link |
|---|---|---|---|---|
| 1373 | human intestine organoid cell atlas | 296530 | 17,041 | https://celltype.info/project/604/dataset/1373/label/296530 |
| 1374 | human endoderm organoid cell atlas | 297348 | 14,094 | https://celltype.info/project/604/dataset/1374/label/297348 |

File on **both**. 1374 includes 1373's intestinal samples (identical tissue
counts), but its `level_2` labels have different cell counts, so the two
labels are not the same set of cells.

## Current CL mapping
CL:1000347, which CL now calls *crypt top colonocyte*. CAP still shows the
old name, "colonocyte".

## Proposed CL mapping
CL:0019036 *colonocyte* (checked in OLS4, CL 2026-11-13: not obsolete;
"An enterocyte that is part of the colonic epithelium"; CL:1000347 now sits
under it).

## Why
CL relabelled CL:1000347 in place to mean crypt-top cells only. The label
is the general "colonocytes", so the current id now claims a zone the label
doesn't. CL:0019036 is the new general term. Ontology check only; the
annotation was taken at face value.

## Comment for the refine
> CL:1000347 has been renamed "crypt top colonocyte" (CL release
> 2026-11-13) and now covers crypt-top cells only. The general term for
> colonocytes is now CL:0019036 colonocyte.

## Manual action checklist
1. Log in to CAP; open each link above.
2. Refine the ontology term on each: CL:1000347 → CL:0019036, with the comment above.
3. Read back with `cap feedback <dataset URL> --full`: picking a term can
   rewrite the synonyms field.
4. No work item to mark done yet.

`level_2_original` in 1373 also has a "colonocytes" label (296147). It is
not the labelset the coverage sweep uses; leave it unless you decide otherwise.
