# 135_ocular-surface_limbus-suprabasal-etac-conjfate: Limbus_suprabasal_eTAC_ConjFate

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985747; https://celltype.info/project/1077/dataset/3580/label/985773 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | Limbus_suprabasal_eTAC_ConjFate: PTPRG, MSN, MMP10, SERPINE2, OSMR, FGF13, EMP3, AKR1C1, AKR1C2, ANXA3 \| Limbus_suprabasal_eTAC_ConjFate: PTPRG, MSN, MMP10, SERPINE2, OSMR, FGF13, EMP3, AKR1C1, AKR1C2, ANXA3 |
| Canonical markers | Limbus_suprabasal_eTAC_ConjFate: KRT15, S100A2 \| Limbus_suprabasal_eTAC_ConjFate: KRT15, S100A2 |
| Synonyms | Limbus_suprabasal_eTAC_ConjFate: epitheliocyte \| Limbus_suprabasal_eTAC_ConjFate: epitheliocyte |
| Rationale | Limbus_suprabasal_eTAC_ConjFate: majorclass annotated by KRT5; 46.4% LEpC from Shi dataset \| Limbus_suprabasal_eTAC_ConjFate: majorclass annotated by KRT5; 46.4% LEpC from Shi dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T008: Limbal suprabasal early transit amplifying cells, conjunctival fate. No CL term. Was old Limbus_Epi-C1 (row 023-c1-c2). |

## mapping-check — 2026-12-08

**Read as:** limbal suprabasal early transit amplifying cells committed to the conjunctival fate, datasets 3579/3580. Markers PTPRG, MSN, MMP10, SERPINE2, OSMR; rationale 46.4% LEpC from the Shi reference. Successor of Limbus_Epi-C1 (row 137). The dataset also has Conj_superficial, which shares the markers and rationale of the CorFate label (likely an author error, raised separately).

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
| CL:0000240 | stratified squamous epithelial cell | under current | **best existing term** (interim): true of limbal epithelium, says nothing of stage or limbus |
| CL:0009010 | transit amplifying cell | other branch (under cell only; not an epithelial cell in CL) | rejected: matches the stage but drops the epithelial tissue; its gut subtypes are the only specific ones |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: basal stem cells; these are labelled suprabasal transit amplifying cells |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctival fate is not conjunctival location |

**Why this and not the nearest rival:** CL:0000240 is true of every reading of
the label. CL:0009010 is closer on stage, but it would move the label off
the epithelial branch, and a suprabasal location is unusual for transit
amplifying cells.

**Against the tracker:** agree with class `new-term-needed`. The term
needed is either a limbal transit amplifying cell or the requested corneal
limbal wing epithelial cell, depending on what the cells are. The label puts
them suprabasal, where wing cells sit and TACs usually don't.

```verdict
step: mapping-check
date: 2026-12-08
verdict: >-
  new-term-needed; no limbal transit amplifying or suprabasal limbal term
  exists. CL:0000240 stratified squamous epithelial cell (under the current
  CL:0000066) is the interim; CL:0009010 and CL:4033093 are rejected.
confidence: med
confidence_reason: >-
  lexical and two semantic models agree there is no limbal TAC term; the
  label itself mixes a TAC stage with a suprabasal location
assumptions: annotation taken at face value (eTAC read as early transit amplifying cell)
next: annotation-check
next_reason: >-
  decide whether these are proliferating TACs or limbal wing cells (MKI67,
  KRT12, GJB6, KRT13), which settles whether the requested corneal limbal
  wing epithelial cell covers them
term: none; proposed new term limbal transit amplifying cell or corneal limbal wing epithelial cell (interim CL:0000240 stratified squamous epithelial cell)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding models llama-embed-nemotron-8b_pca512, harrier-oss-v1-27b_pca512
```
