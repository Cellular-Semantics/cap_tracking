# 132_ocular-surface_corneal-superficial-epi: Corneal_Superficial_Epi

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986056 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000575` corneal epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | MUC16, MACC1, BCAS1, HOPX, SCEL, ADGRF1, LMO7, FAM3D, MUC20, XDH |
| Synonyms | epithelial cell of cornea |
| Rationale | 30.3% K_Epi-Superficial from Sanes dataset; majorclass annotated by PAX6, different from Epi-TDC, low expression of KRT12, high expression of KRT24 |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T005: Already mapped to CL:0000575, the most specific term CL has. Kept as a candidate because it is a distinct superficial population (MUC16, low KRT12, high KRT24) that may need a new term; if not, dismiss after mapping-check. |

## mapping-check — 2026-12-09

**Read as:** corneal superficial epithelial cells, snRNA dataset 3581. Markers MUC16, MACC1, BCAS1, HOPX, SCEL, MUC20; rationale 30.3% K_Epi-Superficial (Sanes), "different from Epi-TDC, low expression of KRT12, high expression of KRT24". Already mapped to CL:0000575.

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
| CL:0000575 | corneal epithelial cell | is current | the finest existing term; nothing finer |
| CL:0000066 | epithelial cell | above current | rejected: broader |
| CL:1000432 | conjunctival epithelial cell | other branch (sibling under CL:0000066) | rejected on the label; but MUC16 and low KRT12 are also conjunctival traits, so the annotation check should test it |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** no superficial corneal term exists, so CL:0000575 stays; the rival CL:1000432 is rejected only because the label says cornea.

**Against the tracker:** agree with class `new-term-needed`. Two cautions. BCAS1 is in the top markers, and the 023 literature check cites van Zyl 2022 for BCAS1 as a limbal superficial marker. Only 30.3% of cells match the Sanes corneal superficial type. The annotation check should settle cornea vs limbus vs conjunctiva before any request.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  new-term-needed; no superficial corneal epithelial cell term exists; the current CL:0000575 corneal epithelial cell is the best existing term
confidence: med
confidence_reason: >-
  lexical, descendant and semantic searches agree that no layer term exists; but the markers (MUC16, BCAS1, low KRT12) leave the tissue less certain than the label
assumptions: annotation taken at face value (superficial corneal epithelium)
next: annotation-check
next_reason: >-
  a new-term request needs every step; first test whether the cells are corneal, limbal or conjunctival superficial cells (KRT12, KRT3, KRT13, KRT24, BCAS1, MUC16 by tissue)
term: >-
  none; proposed new term superficial corneal epithelial cell (current CL:0000575 corneal epithelial cell stays meanwhile)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
