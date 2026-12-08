# 136_ocular-surface_limbus-superficial-tdc-like: Limbus_superficial_TDC_like

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985748; https://celltype.info/project/1077/dataset/3580/label/985778 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | Limbus_superficial_TDC_like: HMOX1, TRIB1, IL36G, C11orf96, HS3ST1, SCGB2A1, MGARP, CDKN2B, GPNMB, TNFRSF12A \| Limbus_superficial_TDC_like: HMOX1, TRIB1, IL36G, C11orf96, HS3ST1, SCGB2A1, MGARP, CDKN2B, GPNMB, TNFRSF12A |
| Synonyms | Limbus_superficial_TDC_like: epitheliocyte \| Limbus_superficial_TDC_like: epitheliocyte |
| Rationale | Limbus_superficial_TDC_like: majorclass annotated by KRT5; 92.3% TDC,26.1% Conj,10.1% LPC from Chen dataset \| Limbus_superficial_TDC_like: majorclass annotated by KRT5; 92.3% TDC,26.1% Conj,10.1% LPC from Chen dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T009: Limbal superficial terminally-differentiated-like cells (92.3% TDC from Chen). No limbal term; CL:0000575 would be wrong tissue. Came from old Epi-TDC, which is why row 021's corneal proposal is in doubt. |

## mapping-check — 2026-12-08

**Read as:** superficial limbal epithelial cells resembling terminally
differentiated cells ("TDC_like"), datasets 3579/3580. Markers HMOX1, TRIB1,
IL36G, SCGB2A1, MGARP, GPNMB; rationale 92.3% TDC, 26.1% conjunctival and
10.1% LPC from the Chen reference. About 16k of these cells were part of
Epi-TDC in 3578 (row 021), per the `celltype_legency` obs column.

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
| CL:0000066 | epithelial cell | is current | true but uninformative |
| CL:0000240 | stratified squamous epithelial cell | under current | **best existing term** (interim): superficial cells of a stratified squamous epithelium |
| CL:0000575 | corneal epithelial cell | under current | rejected: limbus, not cornea, although "TDC" is a corneal stage name |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: only 26.1% conjunctival match |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch | rejected: basal stem cells |

**Why this and not the nearest rival:** CL:0000575 would name the stage's
usual tissue, but the label places the cells in the limbus. CL:0000240 is
true without claiming either tissue.

**Against the tracker:** agree with class `new-term-needed`. van Zyl et al.
2022 (PMID:35858321) describe a limbal superficial population, so a
*corneal limbal superficial epithelial cell* term, a sibling of the
requested wing term under the requested corneal limbus epithelial cell, is
the natural request.

```verdict
step: mapping-check
date: 2026-12-08
verdict: >-
  new-term-needed; no limbal superficial term exists. CL:0000240 stratified
  squamous epithelial cell (under the current CL:0000066) is the interim;
  CL:0000575 rejected as the wrong tissue.
confidence: med
confidence_reason: lexical and two semantic models agree; the label's tissue and stage taken from its name and the Chen match
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  confirm the cells are limbal superficial and not corneal superficial
  (row 021's Epi-TDC split) or conjunctival before requesting a term
term: none; proposed new term corneal limbal superficial epithelial cell (interim CL:0000240 stratified squamous epithelial cell)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding models llama-embed-nemotron-8b_pca512, harrier-oss-v1-27b_pca512
```

## annotation-check — 2026-12-08

**Question:** is Limbus_superficial_TDC_like the limbal superficial layer, as
the label and the mapping-check assumed?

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

**What the cells are:** they are **not superficial cells**. Their profile is
van Zyl's limbal wing profile, the strongest of any label in 3579: KRT15 80%,
KRT12 97%, GJB6 85%. The superficial markers are low: BCAS1 14%, KRT24 14%,
WFDC2 14%. For comparison, Conj_superficial is 80/39/68% and
Corneal_superficial_TDC has KRT24 at 51%. The van Zyl limbal superficial
markers are absent or low (ENTPD1 0%, RARRES1 4%, BCAS1 14%). TP63 is in
55% and KRT3 in 38%, which also fits a mid-layer cell. KRT13 is in 56%, so
some conjunctival signal. Almost no cells cycling at capture (MKI67 0.3%, TK1 1.7%).

Sampling is mixed: 46% limbus samples, 24% whole-globe ("tunica fibrosa of
eyeball"), 19% cornea and 11% "ocular surface region". About 16k of these
cells came from Epi-TDC in 3578 (row 021).

**Effect on the mapping:** this overturns the mapping-check's reading. The
cells are best described by the requested *corneal limbal wing epithelial
cell* (KRT15+ KRT12+ GJB6+), not by a limbal superficial term, so no
superficial term should be requested on this label's evidence. The label
name ("superficial", "TDC_like") is worth raising with the authors.

```verdict
step: annotation-check
date: 2026-12-08
verdict: >-
  not as labelled; the cells have the limbal wing profile (KRT15 80%, KRT12
  97%, GJB6 85%) and lack superficial markers (BCAS1, KRT24, WFDC2,
  ENTPD1 low). Fits the requested corneal limbal wing epithelial cell;
  overturns the mapping-check's superficial-term proposal.
confidence: med
confidence_reason: >-
  several wing and superficial markers agree; scRNA detection rates only,
  and the sample mix includes whole-globe and cornea samples
assumptions: cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: stop
next_reason: >-
  map to corneal limbal wing epithelial cell once CL adds it (interim
  CL:0000240); add the label to the wing request as supporting evidence
  and raise the label name with the authors
term: none; covered by requested corneal limbal wing epithelial cell (interim CL:0000240 stratified squamous epithelial cell)
class: new-term-needed
data: reports/ocular-surface/raw/limbal-annotation-check/3579_panel.csv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, dataset 3579
```
