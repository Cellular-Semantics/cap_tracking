# 129_ocular-surface_corneal-suprabasal-pmc: Corneal_suprabasal_PMC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985749; https://celltype.info/project/1077/dataset/3580/label/985779 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Corneal_suprabasal_PMC: VIT, ANGPTL7, MMP28, MOXD1, NTRK2, BCAM, CPVL, HTRA1, SPARC, IGFBP6 \| Corneal_suprabasal_PMC: VIT, ANGPTL7, MMP28, MOXD1, NTRK2, BCAM, CPVL, HTRA1, SPARC, IGFBP6 |
| Canonical markers | Corneal_suprabasal_PMC: KRT12, KRT3 \| Corneal_suprabasal_PMC: KRT12, KRT3 |
| Synonyms | Corneal_suprabasal_PMC: epitheliocyte \| Corneal_suprabasal_PMC: epitheliocyte |
| Rationale | Corneal_suprabasal_PMC: majorclass annotated by KRT5; 97% PMC,61.3% TAC from Chen dataset \| Corneal_suprabasal_PMC: majorclass annotated by KRT5; 97% PMC,61.3% TAC from Chen dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T002: Corneal suprabasal post-mitotic cells (HTRA1). CL:0000575 is the best existing term; a suprabasal (wing) corneal term may be wanted. Takes in most of old Epi-PMC. Rationale gives 97% PMC but also 61.3% TAC from Chen: annotation check later. |

## mapping-check — 2026-12-09

**Read as:** corneal suprabasal post-mitotic cells ("PMC" = post-mitotic cell), datasets 3579/3580. Markers HTRA1, VIT, ANGPTL7, MMP28, SPARC; canonical KRT12, KRT3. Rationale 97% PMC and 61.3% TAC from the Chen reference. In 3578 these cells were most of Epi-PMC (row 022).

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
| CL:0000575 | corneal epithelial cell | under current | **chosen**: the finest corneal term; fits KRT3/KRT12 and the corneal label |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva; the label and markers say cornea |
| CL:0009010 | transit amplifying cell | other branch (not under epithelial cell) | rejected: the label says post-mitotic, and CL:0009010 leaves the epithelial branch |
| CL:0000240 | stratified squamous epithelial cell | under current | rejected: true, but coarser than CL:0000575 and silent on the cornea |

**Why this and not the nearest rival:** CL:0000575 is the only corneal term; the suprabasal (wing) layer has no term. CL:0009010 would follow the 61.3% TAC match in the rationale, but the label says post-mitotic.

**Against the tracker:** agree with class `under-specific` and proposal `CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell; CL has no suprabasal (wing) corneal term
confidence: high
confidence_reason: >-
  no corneal layer term exists by lexical, descendant or semantic search; the label and canonical markers say cornea
assumptions: annotation taken at face value (PMC read as post-mitotic cell)
next: stop
next_reason: >-
  the term fits the tissue and markers as recorded; CAP edit. The 97% PMC / 61.3% TAC mix in the rationale is a question for the authors, not for the mapping
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
