# 128_ocular-surface_corneal-superficial-tdc: Corneal_superficial_TDC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985751; https://celltype.info/project/1077/dataset/3580/label/985792 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Corneal_superficial_TDC: HES5, AC092902.4, MAL, KRT3, SCGB2A1, ERICH5, MGARP, SLC20A1, KRT12, DAPL1 \| Corneal_superficial_TDC: HES5, AC092902.4, MAL, KRT3, SCGB2A1, ERICH5, MGARP, SLC20A1, KRT12, DAPL1 |
| Canonical markers | Corneal_superficial_TDC: KRT12, KRT3 \| Corneal_superficial_TDC: KRT12, KRT3 |
| Synonyms | Corneal_superficial_TDC: epitheliocyte \| Corneal_superficial_TDC: epitheliocyte |
| Rationale | Corneal_superficial_TDC: majorclass annotated by KRT5; 2.8% TDC from Chen dataset \| Corneal_superficial_TDC: majorclass annotated by KRT5; 2.8% TDC from Chen dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T001: Corneal superficial terminally differentiated cells (KRT3, KRT12). CL:0000575 has no subtypes, so it is the best existing term; a superficial corneal epithelial cell term may still be wanted (see 022 new-term items). Takes in old Epi-TDC and Epi-TDC/PMC cells. |

## mapping-check — 2026-12-09

**Read as:** corneal superficial terminally differentiated cells ("TDC" = terminally differentiated cell, from the corneal renewal model LSC → TAC → PMC → TDC), datasets 3579/3580. Markers KRT3, KRT12, MAL, HES5, DAPL1; canonical KRT12 and KRT3. Rationale: only 2.8% TDC from the Chen reference, an oddity for the annotation check. In 3578 these cells were Epi-TDC (row 021) and Epi-TDC/PMC (row 022).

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
| CL:0000575 | corneal epithelial cell | under current | **chosen**: the finest corneal term CL has; definition "an epithelial cell of the cornea" fits KRT3/KRT12 |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva; the label and markers say cornea |
| CL:0000240 | stratified squamous epithelial cell | under current | rejected: true, but coarser than CL:0000575 and silent on the cornea |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** CL:0000575 and CL:1000432 are the two ocular surface epithelial terms under the current mapping; KRT3/KRT12 and the corneal label decide for cornea. The superficial layer has no term, so it is lost.

**Against the tracker:** agree with class `under-specific` and proposal `CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell; CL has no superficial corneal term
confidence: high
confidence_reason: >-
  lexical, descendant and semantic searches agree that CL:0000575 has no subtypes, and the label, markers and canonical markers all say cornea
assumptions: >-
  annotation taken at face value (TDC read as terminally differentiated cell)
next: stop
next_reason: >-
  the term fits the label's tissue and markers; CAP edit. A superficial corneal epithelial cell term would be finer; that question sits with 132 and the 022 new-term items
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
