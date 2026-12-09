# 022_ocular-surface_epi-tdc-pmc: Epi-TDC/PMC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578,3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985645; https://celltype.info/project/1077/dataset/3581/label/986062 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Epi-TDC/PMC: EZR, LYPD3, DSP, CLDN1, APOBEC3A, SFN, TACSTD2, DSC2, MAL2, CLDN4 \| Epi-TDC/PMC: DENND2C, SLC20A1, CDH1, B4GALNT3, ST14, DSG3, DSP, DNAJB6, CLDN4, PHLDB2 |
| Canonical markers | Epi-TDC/PMC: KRT12 |
| Synonyms | Epi-TDC/PMC: epitheliocyte \| Epi-TDC/PMC: epitheliocyte |
| Rationale | Epi-TDC/PMC: all from chen_cornea and chen_limbus, show the status between PMC and TDC; majorclass annotated by KRT5; from Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 and KRT12 expression increase \| Epi-TDC/PMC: only 1 sample from Sanes dataset and only 1 sample from our lab, not sure whether we should keep this cluster; majorclass annotated by PAX6; from Epi-TAC, Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 expression increases |

## mapping-check — 2026-12-09

**Read as:** corneal epithelial cells between the PMC and TDC stages, datasets 3578 (scRNA) and 3581 (snRNA). Markers EZR, LYPD3, CLDN1, CLDN4, DSP, SFN; canonical KRT12. Rationale: "all from chen_cornea and chen_limbus, show the status between PMC and TDC"; the 3581 rationale adds "not sure whether we should keep this cluster". In v3 all of it became Corneal_superficial_TDC (row 128).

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
| CL:0000575 | corneal epithelial cell | under current | **chosen**: corneal, KRT12; matches its v3 successor 128 |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva; the label and markers say cornea |
| CL:0000240 | stratified squamous epithelial cell | under current | rejected: true, but coarser than CL:0000575 and silent on the cornea |

**Why this and not the nearest rival:** CL:0000575 is the only corneal term; the label's stage has no term.

**Against the tracker:** the tracker has no proposed term for this mapping_fix item. I propose CL:0000575. Agree with class `under-specific`. Note the rationale says some cells come from limbus samples, but the authors' v3 relabel calls them all corneal.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell
confidence: med
confidence_reason: >-
  no finer term exists; the rationale mentions limbus samples, but the authors' v3 relabel puts all these cells in Corneal_superficial_TDC
assumptions: annotation taken at face value
next: stop
next_reason: >-
  the term fits the tissue and markers as recorded; CAP edit on 3578 and 3581. Set CL:0000575 as this item's proposal
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
