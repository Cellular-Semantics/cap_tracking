# 024_ocular-surface_lpc: LPC

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578,3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985654; https://celltype.info/project/1077/dataset/3581/label/986068 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0011026` progenitor cell |
| Tracker's proposed mapping | `CL:4033093` limbal epithelial stem cell of cornea |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | LPC: KRT15, KRT14, S100A2, CXCL14, RPLP1, MIR205HG, DST, AQP3, MT1X, SLC6A6 \| LPC: KRT15, ANK3, ARHGAP24, SLC6A6, RPLP1, RPL13, NTNG1, EEF1A1, TXNIP, CCSER1 |
| Canonical markers | LPC: KRT15 \| LPC: KRT15 |
| Rationale | LPC: 81.5% limbal progenitor cells+50.8% melanocytes from Lako adult dataset;9.1% corneal epithelium from Lako fetal dataset;34.8% LPC from Chen dataset; majorclass annotated by KRT5, high expression of KRT15 \| LPC: 99.6% Conj_Epi-Basal+47.8% Conj_Epi-Wing+97.7% Limbal_Epi-Basal from Sanes datasets; majorclass annotated by PAX6, celltype annotated by KRT15 |

## mapping-check — 2026-12-08

**Read as:** limbal progenitor cells ("LPC"), datasets 3578 and 3581. Markers KRT15, KRT14, S100A2, CXCL14 (3578) and KRT15, SLC6A6, TXNIP (3581). Renamed Limbus_basal_LSC/LPC in 3579/3580 (row 133). The 3581 rationale matches 97.7% limbal basal and 99.6% conjunctival basal cells (Sanes); the 3578 rationale cites 50.8% melanocytes from the Lako reference, which is odd for an epithelial label.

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

## annotation-check — 2026-12-08

**Question:** is LPC (3578, 3581) a limbal stem/progenitor population, as CL:4033093 would claim, or the whole limbal basal layer? Its 3581 rationale also matches conjunctival basal cells.

**Done (shared by the limbal rows checked today):** `cap-current-dataset` on
3578 to 3581 (all current, project 1077 v3.0). `cap expression` (cap-client
0.4.0) by `author_cell_type`, cross-tabulated by `tissue`: 23 markers on
3579 (scRNA, epithelial subset) and 12 on 3578 (scRNA with fetal). The
3581 (snRNA) numbers come from the 023 annotation check. Values are the
percentage of cells with any detection. The obs column `celltype_legency`
in 3579 links each 3579 label to its 3578 name. Marker meanings follow the
023 literature check: van Zyl et al. 2022 (PMID:35858321) define limbal
basal cells as KRT15+ KRT12− GJB6−, limbal wing cells as KRT15+ KRT12+
GJB6+, limbal superficial cells as BCAS1+ RARRES1+ ENTPD1+, and IGFBP3 as
conjunctival; GPHA2, CDH19 and FRZB mark the limbal stem/progenitor lobe.
There was no DE against siblings.

**Reference profiles, 3579, % of cells:**

| Label | n | KRT15 | TP63 | KRT19 | GPHA2 | MKI67 | KRT12 | GJB6 | KRT13 | IGFBP3 | BCAS1 | KRT24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limbus_basal_LSC/LPC | 27,508 | 97 | 48 | 87 | 26 | 2 | 51 | 28 | 24 | 45 | 1 | 3 |
| Limbus_suprabasal_eTAC_CorFate | 28,791 | 36 | 5 | 46 | 1 | 0 | 75 | 39 | 36 | 67 | 14 | 42 |
| Limbus_suprabasal_eTAC_ConjFate | 29,438 | 59 | 25 | 59 | 13 | 0 | 25 | 34 | 20 | 78 | 2 | 6 |
| Limbus_superficial_TDC_like | 18,530 | 80 | 55 | 67 | 14 | 0 | 97 | 85 | 56 | 34 | 14 | 14 |
| Corneal_basal_lTAC | 7,299 | 45 | 71 | 33 | 3 | 23 | 100 | 96 | 13 | 12 | 3 | 16 |
| Corneal_suprabasal_PMC | 45,660 | 51 | 50 | 44 | 2 | 2 | 99 | 93 | 12 | 16 | 2 | 16 |
| Corneal_superficial_TDC | 63,553 | 21 | 31 | 29 | 2 | 0 | 99 | 79 | 30 | 26 | 20 | 51 |
| Conj_basal | 18,732 | 71 | 25 | 97 | 3 | 1 | 50 | 16 | 96 | 65 | 49 | 27 |
| Conj_superficial | 3,546 | 46 | 9 | 85 | 0 | 0 | 15 | 20 | 86 | 73 | 80 | 39 |

**3578, % of cells:**

| Label | n | KRT15 | TP63 | KRT19 | GPHA2 | MKI67 | KRT12 | GJB6 | KRT13 | IGFBP3 |
|---|---|---|---|---|---|---|---|---|---|---|
| LPC | 28,208 | 94 | 51 | 85 | 25 | 2 | 50 | 25 | 25 | 39 |
| Limbus_Epi-C1 | 37,332 | 61 | 25 | 63 | 11 | 1 | 31 | 40 | 21 | 77 |
| Limbus_Epi-C2 | 30,817 | 37 | 5 | 52 | 1 | 0 | 68 | 37 | 44 | 71 |
| Epi-PMC | 64,378 | 55 | 54 | 48 | 2 | 4 | 99 | 93 | 13 | 21 |
| Conj-Epi | 23,171 | 70 | 26 | 98 | 2 | 1 | 47 | 17 | 95 | 63 |

**Label lineage (3579 obs):** Limbus_Epi-C1 → 28,169 Limbus_suprabasal_eTAC_ConjFate, 2,840 LSC/LPC; Limbus_Epi-C2 → 25,770 Limbus_suprabasal_eTAC_CorFate, 2,514 Conj_superficial; LPC → 23,141 Limbus_basal_LSC/LPC.

**What the cells are:** limbal basal epithelium, as labelled. KRT15 (94 to 97%) and KRT19 (85 to 87%) are the highest of any label. GJB6 is low (25 to 28%, against 79 to 96% in the corneal labels), the van Zyl limbal basal profile, although KRT12 is in half the cells. Little proliferation (MKI67 2%). GPHA2, a stem/progenitor-lobe marker, is in a quarter of the cells (25 to 26%, the most of any label), so stem and progenitor cells are a subset, not the whole. About two-thirds come from limbus samples and a fifth from cornea samples. Some conjunctival basal signal (KRT13 24 to 25%, IGFBP3 39 to 45%).

**Effect on the mapping:** the cluster is the limbal basal compartment, which holds the stem cells; it is not a pure stem cell population. CL:4033093 limbal epithelial stem cell of cornea is still the closest existing term and matches the label, so a CAP edit to it is reasonable. A *corneal limbal basal epithelial cell* term, alongside the requested wing term, would fit better, and could be added to the corneal limbus requests.

In 3581 (snRNA) LPC shows the same profile (KRT15 89%, KRT19 75%, GJB6 8%, KRT12 26%, MKI67 0%, GPHA2 12%), 86% from limbus samples; conjunctival markers are moderate (KRT13 38%, MUC4 15%), so the 99.6% conjunctival basal match in the rationale is a reference-similarity score, not a conjunctival identity.

```verdict
step: annotation-check
date: 2026-12-08
verdict: >-
  as labelled; limbal basal epithelium (KRT15+ KRT19+ GJB6-low, little
  proliferation) with a GPHA2+ stem/progenitor subset. CL:4033093 stands as
  the closest term, though it names only the stem cells.
confidence: med
confidence_reason: consistent across 3578, 3579 and 3581; detection rates only; the stem-cell share is a marker estimate
assumptions: cap tissue field taken as sampling site
next: stop
next_reason: >-
  a CAP edit to CL:4033093 is defensible now; a corneal limbal basal
  epithelial cell term could join the corneal limbus requests later
term: CL:4033093 limbal epithelial stem cell of cornea
class: mis-mapping
data: reports/ocular-surface/raw/limbal-annotation-check/3578_panel.csv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, datasets 3578, 3579 (and 3581 via the 023 check)
```

## Retired — 2026-12-09

Maria retired this work item on 2026-12-09 (`just retire`; the reason is the
`retire` decision in `data/decisions.jsonl`). Why:

- The annotation-check above found that this cluster is the whole limbal
  basal layer (KRT15+ KRT19+ GJB6-low, few dividing cells). The GPHA2+
  stem/progenitor subset is only a minority (GPHA2 25% in 3578, 12% in 3581). CL:4033093 limbal epithelial stem
  cell of cornea names only that subset.
- Maria decided to map the label to **corneal limbus epithelial cell**
  instead: CL #3908, added with a temporary id in CL PR #3912. That
  is the same term the limbal eTAC labels (134, 135, 137, 138) wait for, and
  #3912 places CL:4033093 under it.
- The request is now tracked on `024_ocular-surface_lpc-new-term`, a new-term item with #3908 and PR
  #3912 recorded, so it shows as waiting on CL.
- The CAP edit (from progenitor cell, CL:0011026) waits for the term's
  definitive id. The CAP note drafted for CL:4033093 was removed.
- An earlier `set_route both` on this item had no effect (a mapping fix's
  route comes from its kind) and was corrected with `set_route cap_comment`
  before retiring.
