# 131_ocular-surface_epi-tac: Epi-TAC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986064 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | ANLN, DIAPH3, CIT, SMC4, CENPP, MIR924HG, COL17A1, POLQ, TOP2A, ECT2 |
| Canonical markers | KRT12, MKI67, RRM2 |
| Synonyms | epitheliocyte |
| Rationale | 77.7% K_Epi-TA from Sanes datasets; majorclass annotated by PAX6; from Epi-TAC, Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 expression increases; high expression of MKI67, RRM2 |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T004: Corneal epithelial transit amplifying cells, snRNA (MKI67, TOP2A; 77.7% K_Epi-TA from Sanes). CL:0000575 is the best existing term; a corneal TAC term may be wanted. |

## mapping-check — 2026-12-09

**Read as:** corneal epithelial transit amplifying cells, snRNA dataset 3581. "Epi" = epithelial, "TAC" = transit amplifying cell. Markers ANLN, DIAPH3, TOP2A, SMC4, COL17A1; canonical KRT12, MKI67, RRM2. Rationale 77.7% K_Epi-TA ("K" = cornea) from the Sanes reference and the corneal KRT3 gradient Epi-TAC → Epi-PMC → Epi-TDC/PMC → Epi-TDC. The cornea comes from the Sanes match and the gradient; the label itself does not name a tissue.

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
| CL:0000575 | corneal epithelial cell | under current | **chosen**: corneal (K_Epi-TA match, KRT12), under current |
| CL:0009010 | transit amplifying cell | other branch (not under epithelial cell) | rejected: fits the stage (MKI67, TOP2A), but leaves the epithelial branch and drops the cornea |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva; the label and markers say cornea |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** CL:0009010 is the honest stage term but would lose the tissue and the epithelial parent; CL:0000575 is under the current term and matches the rationale's corneal reference.

**Against the tracker:** agree with class `under-specific` and proposal `CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell; CL has no corneal transit amplifying term
confidence: med
confidence_reason: >-
  no finer term exists, but the corneal location rests on the rationale's Sanes match (K_Epi-TA) and KRT12, not on the label name
assumptions: >-
  annotation taken at face value (Epi-TAC read as corneal epithelial transit amplifying cell)
next: stop
next_reason: >-
  the term fits the rationale's tissue and markers; CAP edit. A corneal TAC term would be a new-term request, to be weighed with 130
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
