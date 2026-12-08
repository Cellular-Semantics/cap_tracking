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
