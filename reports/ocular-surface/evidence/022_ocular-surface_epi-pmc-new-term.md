# 022_ocular-surface_epi-pmc-new-term: Epi-PMC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578,3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985644; https://celltype.info/project/1077/dataset/3581/label/986057 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | Epi-PMC: COL17A1, CXCL14, MIR205HG, TKT, TGFBI, GJB6, NQO1, CTSV, ALDH3A1, CLU \| Epi-PMC: COL17A1, NKAIN2, MIR205HG, DST, IVNS1ABP, RASSF6, LAMA3, TENM2, MOXD1, SOX6 |
| Synonyms | Epi-PMC: epitheliocyte \| Epi-PMC: epitheliocyte |
| Rationale | Epi-PMC: majorclass annotated by KRT5; from Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 and KRT12 expression increase; 82.2% limbal neural crest progenitors from Lako adult dataset;59.7% corneal epithelium+59.4% limbal stem/progenitor cells+58.6% proliferating epithelial progenitors from Lako fetal dataset;99.4% PMC+64.5% TAC from Chen dataset \| Epi-PMC: 95.3% K_Epi-Basal+21.3% K_Epi-TA from Sanes datasets; majorclass annotated by PAX6; from Epi-TAC, Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 expression increases |

## mapping-check — 2026-12-09

**Read as:** as for 022_ocular-surface_epi-pmc: the corneal post-mitotic label in 3578/3581. The question here is whether CL needs a term at this grain.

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
| CL:0000575 | corneal epithelial cell | under current | best existing term; nothing finer |
| CL:0009010 | transit amplifying cell | other branch (not under epithelial cell) | rejected: the label says post-mitotic |
| CL:0000646 | basal cell | other branch (not under epithelial cell) | rejected: names the layer but drops the cornea; its subtypes are airway and prostate cells |

**Why this and not the nearest rival:** no corneal post-mitotic, wing or basal term exists; CL:0000575 is the best existing term.

**Against the tracker:** agree that CL lacks a term. But this label is a poor anchor for a request. The authors split it in v3 into basal (130) and suprabasal (129) cells, so it spans two layers. A request would be for a corneal suprabasal (wing) cell or a corneal basal cell, with 129 and 130 as the main examples and this label as support. Suggest folding this item into one corneal layer request rather than requesting a 'post-mitotic' term.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  new-term-needed; no corneal post-mitotic or layer term exists; best existing CL:0000575 corneal epithelial cell, under the current CL:0000066
confidence: med
confidence_reason: >-
  lexical, descendant and semantic searches agree; but the label spans two layers, so which new term it supports is open
assumptions: annotation taken at face value (PMC read as post-mitotic cell)
next: annotation-check
next_reason: >-
  a new-term request needs every step; check whether Epi-PMC splits cleanly into the basal (130) and suprabasal (129) profiles, and request layer terms rather than a stage term
term: >-
  none; proposed new term corneal suprabasal (wing) epithelial cell or corneal basal epithelial cell (interim CL:0000575 corneal epithelial cell)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
