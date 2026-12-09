# 130_ocular-surface_corneal-basal-ltac: Corneal_basal_lTAC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985750; https://celltype.info/project/1077/dataset/3580/label/985790 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Corneal_basal_lTAC: NEK10, SEMA3C, PTGS2, THBS1, KCNMA1, SPARC, CPVL, HTRA1, TNFAIP8, RYBP \| Corneal_basal_lTAC: NEK10, SEMA3C, PTGS2, THBS1, KCNMA1, SPARC, CPVL, HTRA1, TNFAIP8, RYBP |
| Canonical markers | Corneal_basal_lTAC: S100A2, KRT12 \| Corneal_basal_lTAC: S100A2, KRT12 |
| Synonyms | Corneal_basal_lTAC: epitheliocyte \| Corneal_basal_lTAC: epitheliocyte |
| Rationale | Corneal_basal_lTAC: majorclass annotated by KRT5; 1.7% LEpC from Shi dataset \| Corneal_basal_lTAC: majorclass annotated by KRT5; 1.7% LEpC from Shi dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T003: Corneal basal late transit amplifying cells ('l' = late, accepted by curator). CL:0000575 is the best existing term; CL has no ocular TAC term (only gut ones under CL:0009010). Came from old Epi-PMC. 3580 has 7,301 cells. |

## mapping-check — 2026-12-09

**Read as:** corneal basal late transit amplifying cells ("lTAC" = late TAC; the curator accepted early/late for e/l), datasets 3579/3580. Markers NEK10, SEMA3C, PTGS2, THBS1, HTRA1; canonical S100A2, KRT12. The earlier limbal annotation check found TK1 in 23.5% and MKI67 in 23% of these cells in 3579, far above the other epithelial labels, but this step takes the label at face value. Came from old Epi-PMC (row 022).

**Searches (shared by the corneal rows checked today):** `release` shows
the backends differ: OLS4 serves CL 2026-11-13, Ubergraph CL 2026-06-08.
- `exact` + `stemmed` (one call): "corneal basal cell", "basal cell of
  corneal epithelium", "corneal wing cell", "wing cell", "suprabasal corneal
  epithelial cell", "superficial corneal epithelial cell", "squamous cell of
  cornea", "corneal transit amplifying cell", "post-mitotic cell" and
  "mucin-secreting epithelial cell of ocular surface" → 0 hits each.
  "transit amplifying cell" → CL:0009010 and its five gut subtypes only.
  "terminally differentiated cell" → three T cell terms, irrelevant.
- OLS4 `getDescendants` of CL:0000575 (newest release): none. CL has no
  basal, wing, superficial, TAC or stage subtypes of corneal epithelial cell.
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL), three
  queries on the biology: a basal proliferating KRT12+ corneal cell; a
  suprabasal post-mitotic KRT3+ KRT12+ corneal wing cell; a superficial
  MUC16+ KRT24+ corneal cell facing the tear film. They returned CL:0000575,
  CL:4033093 and basal, stratum spinosum or stratum corneum terms from
  airway, prostate, oesophagus, anal canal and oral mucosa. Nothing corneal
  at layer grain.
- One `oq term` call (Ubergraph) confirmed CL:0000066 epithelial cell,
  CL:0000575 corneal epithelial cell, CL:1000432 conjunctival epithelial
  cell, CL:4033093 limbal epithelial stem cell of cornea, CL:0009010 transit
  amplifying cell, CL:0000240 stratified squamous epithelial cell,
  CL:0000646 basal cell and CL:0000076 squamous epithelial cell. None is
  obsolete. CL:0000575 is `subsumed_by` CL:0000066 and CL:0000076;
  CL:0009010, CL:0000646 and CL:4033093 are not under CL:0000066.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | true but uninformative |
| CL:0000575 | corneal epithelial cell | under current | **chosen**: corneal, under current; says nothing of stage or layer |
| CL:0009010 | transit amplifying cell | other branch (not under epithelial cell) | rejected: closest on stage, but not an epithelial cell in CL and its only subtypes are gut cells; mapping here would drop the cornea |
| CL:0000646 | basal cell | other branch (not under epithelial cell) | rejected: names the layer but drops the cornea; its subtypes are airway and prostate cells |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** CL:0009010 matches the stage and CL:0000646 the layer, but both sit off the epithelial branch and neither says cornea; CL:0000575 keeps the tissue, which matters more for a corneal label.

**Against the tracker:** agree with class `under-specific` and proposal `CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell; CL has no corneal basal or corneal transit amplifying term
confidence: high
confidence_reason: >-
  lexical and semantic searches agree; the only TAC terms are gut ones and CL:0000575 has no subtypes
assumptions: >-
  annotation taken at face value (lTAC read as late transit amplifying cell)
next: stop
next_reason: >-
  the term fits the corneal label and KRT12; CAP edit. A corneal TAC or basal term would be a new-term request, to be weighed with 131 and the 022 new-term items
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
