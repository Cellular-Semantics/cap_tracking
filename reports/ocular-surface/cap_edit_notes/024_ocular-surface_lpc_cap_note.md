# CAP edit: LPC

- row_id: 024_ocular-surface_lpc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3578,3581

**This label is in two datasets.** Edit both copies:
- dataset 3578 (scRNA, fetal included), label 985654: https://celltype.info/project/1077/dataset/3578/label/985654
- dataset 3581 (snRNA), label 986068: https://celltype.info/project/1077/dataset/3581/label/986068

## Current CL mapping
progenitor cell (CL:0011026)

## Proposed CL mapping
limbal epithelial stem cell of cornea (CL:4033093)

## Why
- class: mis-mapping. CL:4033093 sits beside progenitor cell under precursor cell, not under it.
- evidence: the mapping-check and annotation-check (2026-12-08) are in
  `reports/ocular-surface/evidence/024_ocular-surface_lpc.md`.
  - The cells are limbal basal epithelium, as labelled.
    - 3578: KRT15 94%, KRT19 85%, GJB6 25%, MKI67 2.5%.
    - 3581: KRT15 89%, GJB6 8%.
  - A GPHA2+ stem/progenitor subset is about a quarter of the cells in 3578.
  - The 3581 rationale's 99.6% match to conjunctival basal cells is a similarity score. The markers don't make these conjunctival (KRT13 25 to 38%).
- caveat: CL:4033093 names the stem cells, which are only part of this cluster. If CL later adds a limbal basal epithelial cell term, that would fit better.
- notes: same population as Limbus_basal_LSC/LPC in datasets 3579/3580 (row 133). Edit both rows the same way.

## Manual action checklist
1. Log into the CAP website.
2. Open each of the two labels above (datasets 3578 and 3581 of project 1077).
3. Change the ontology mapping from progenitor cell (CL:0011026) to limbal epithelial stem cell of cornea (CL:4033093).
4. Optionally add a curator comment: limbal basal epithelium (KRT15+ KRT19+ GJB6-low) with a GPHA2+ stem/progenitor subset.
5. Come back here and run: `just mark-cap-done 024_ocular-surface_lpc --who "<your name>"`
