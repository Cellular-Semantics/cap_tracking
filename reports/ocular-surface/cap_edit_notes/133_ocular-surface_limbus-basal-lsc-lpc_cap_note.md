# CAP edit: Limbus_basal_LSC/LPC

- row_id: 133_ocular-surface_limbus-basal-lsc-lpc
- atlas: Ocular surface
- project_id: 1077
- dataset_ids: 3579,3580

**This label is in two datasets.** Edit both copies:
- dataset 3579 (epithelial subset), label 985753: https://celltype.info/project/1077/dataset/3579/label/985753
- dataset 3580 (all cells), label 985794: https://celltype.info/project/1077/dataset/3580/label/985794

## Current CL mapping
progenitor cell (CL:0011026)

## Proposed CL mapping
limbal epithelial stem cell of cornea (CL:4033093)

## Why
- class: mis-mapping. CL:4033093 sits beside progenitor cell under precursor cell, not under it.
- evidence: the mapping-check and annotation-check (2026-12-08) are in
  `reports/ocular-surface/evidence/133_ocular-surface_limbus-basal-lsc-lpc.md`.
  - The cells are limbal basal epithelium, as labelled: KRT15 97%, KRT19 87%, GJB6 28%, few cells cycling (MKI67 1.8%).
  - A GPHA2+ stem/progenitor subset is about a quarter of the cells (26%).
  - CL:4033093 is the only limbal term in CL, and it matches the label's "LSC/LPC".
- caveat: CL:4033093 names the stem cells, which are only part of this cluster. If CL later adds a limbal basal epithelial cell term, that would fit better.
- notes: same population as LPC in datasets 3578/3581 (row 024), renamed in 3579/3580. Edit both rows the same way.

## Manual action checklist
1. Log into the CAP website.
2. Open each of the two labels above (datasets 3579 and 3580 of project 1077).
3. Change the ontology mapping from progenitor cell (CL:0011026) to limbal epithelial stem cell of cornea (CL:4033093).
4. Optionally add a curator comment: limbal basal epithelium (KRT15+ KRT19+ GJB6-low) with a GPHA2+ stem/progenitor subset.
5. Come back here and run: `just mark-cap-done 133_ocular-surface_limbus-basal-lsc-lpc --who "<your name>"`
