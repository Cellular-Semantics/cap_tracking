# 133_ocular-surface_limbus-basal-lsc-lpc: Limbus_basal_LSC/LPC

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985753; https://celltype.info/project/1077/dataset/3580/label/985794 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0011026` progenitor cell |
| Tracker's proposed mapping | `CL:4033093` limbal epithelial stem cell of cornea |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Limbus_basal_LSC/LPC: SLC6A6, DCN, SERPINF1, ARL4A, KRT15, CREB5, TXNIP, TSC22D1, TIMP1, KRT19 \| Limbus_basal_LSC/LPC: SLC6A6, DCN, SERPINF1, ARL4A, KRT15, CREB5, TXNIP, TSC22D1, TIMP1, KRT19 |
| Canonical markers | Limbus_basal_LSC/LPC: KRT15 \| Limbus_basal_LSC/LPC: KRT15 |
| Rationale | Limbus_basal_LSC/LPC: majorclass annotated by KRT5; 88.9% LPC,14.4% Conj,29.4% TAC,2.7% TDC from Chen dataset \| Limbus_basal_LSC/LPC: majorclass annotated by KRT5; 88.9% LPC,14.4% Conj,29.4% TAC,2.7% TDC from Chen dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T006: Limbal basal stem and progenitor cells (KRT15, KRT19). Same population as old LPC (row 024, which proposes the same term), under a new name in 3579/3580. |

## mapping-check — 2026-12-08

**Read as:** limbal basal stem and progenitor cells ("LSC/LPC" expanded to limbal stem cell / limbal progenitor cell), datasets 3579/3580. Markers KRT15, KRT19, SLC6A6, TXNIP; rationale 88.9% LPC and 29.4% TAC from the Chen reference. The same cells were labelled LPC in 3578/3581 (row 024), per the `celltype_legency` obs column. Rationale also matches 14.4% conjunctival cells (Chen).

**Searches (shared by the seven limbal rows checked today):** `exact` and
`stemmed` lexical probes in CL for "limbal progenitor cell", "limbal stem
cell", "corneal epithelial progenitor cell", "corneal stem cell", "transit
amplifying cell of cornea", "limbal transit amplifying cell", "superficial
limbal epithelial cell", "corneal basal cell", "superficial corneal epithelial
cell" and "conjunctival basal cell". Only "limbal stem cell" hits
(CL:4033093, exact). Semantic search (OLS4, llama-embed-nemotron-8b_pca512 and
harrier-oss-v1-27b_pca512) on the biology of limbal transit amplifying,
basal progenitor and superficial cells: CL:4033093, CL:0000575,
CL:1000432, CL:0000034 stem cell and unrelated gut, kidney, oesophageal and
skin terms. One `oq term` call confirmed the shortlist. Ubergraph (CL
2026-06-08) gives `subsumed_by`; OLS4 serves CL 2026-11-13. The earlier
check on 023 (this folder) found no limbal epithelial cell term, and
"corneal limbus epithelial cell" and "corneal limbal wing epithelial cell"
are drafted as new-term requests in `reports/ocular-surface/cl_term_requests/`.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0011026 | progenitor cell | is current | true of the LPC part, but says nothing about tissue |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch: under epithelial fate stem cell (CL:0000036); it and progenitor cell meet only at precursor cell | **chosen**: the only limbal term, located in the limbal basal layer as the label says |
| CL:0000357 | stratified epithelial stem cell | other branch, above CL:4033093's parent line | rejected: less specific than CL:4033093 |
| CL:0009010 | transit amplifying cell | other branch (under cell only) | rejected: the label names stem and progenitor cells, not TACs |
| CL:0000240 | stratified squamous epithelial cell | other branch (under epithelial cell) | rejected as the answer: true, but drops the stem/progenitor identity |

**Why this and not the nearest rival:** CL:4033093 names the cells the label
says these are (limbal basal stem cells) and where they are; progenitor cell
keeps the progenitor half but loses the limbus.

**Against the tracker:** agree with proposal CL:4033093; disagree with class
`under-specific`. CL:4033093 is not under progenitor cell, so the move is
across branches. In this table's terms that is a mis-mapping, although both
terms sit under precursor cell. CL:4033093 is defined as stem cells, which
are a small fraction of limbal basal cells (under 1 to 2% of proliferating
basal cells, per van Zyl et al. 2022, PMID:35858321). A cluster of this size
is the limbal basal compartment, so the stem-cell term may over-claim. That
is for the annotation check.

```verdict
step: mapping-check
date: 2026-12-08
verdict: >-
  mis-mapping (across branches); CL:4033093 limbal epithelial stem cell of
  cornea is the best existing term. It sits beside, not under, the current
  CL:0011026 progenitor cell. The tracker's proposal stands.
confidence: med
confidence_reason: >-
  only one limbal term exists and lexical and semantic searches agree; but
  the term asserts stemness for what may be the whole limbal basal layer
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  check how stem-like the cluster is (e.g. GPHA2, CDH19, FRZB, TP63) and how
  much conjunctival basal epithelium it holds before a CAP edit to a stem
  cell term
term: CL:4033093 limbal epithelial stem cell of cornea
class: mis-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding models llama-embed-nemotron-8b_pca512, harrier-oss-v1-27b_pca512
```
