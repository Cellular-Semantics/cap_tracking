# 022_ocular-surface_epi-tdc-pmc-new-term: Epi-TDC/PMC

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
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | Epi-TDC/PMC: EZR, LYPD3, DSP, CLDN1, APOBEC3A, SFN, TACSTD2, DSC2, MAL2, CLDN4 \| Epi-TDC/PMC: DENND2C, SLC20A1, CDH1, B4GALNT3, ST14, DSG3, DSP, DNAJB6, CLDN4, PHLDB2 |
| Canonical markers | Epi-TDC/PMC: KRT12 |
| Synonyms | Epi-TDC/PMC: epitheliocyte \| Epi-TDC/PMC: epitheliocyte |
| Rationale | Epi-TDC/PMC: all from chen_cornea and chen_limbus, show the status between PMC and TDC; majorclass annotated by KRT5; from Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 and KRT12 expression increase \| Epi-TDC/PMC: only 1 sample from Sanes dataset and only 1 sample from our lab, not sure whether we should keep this cluster; majorclass annotated by PAX6; from Epi-TAC, Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 expression increases |

## mapping-check — 2026-12-09

**Read as:** as for 022_ocular-surface_epi-tdc-pmc: an intermediate PMC-to-TDC corneal state. The question here is whether CL needs a term at this grain.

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
| CL:0000240 | stratified squamous epithelial cell | under current | rejected: true, but coarser than CL:0000575 and silent on the cornea |

**Why this and not the nearest rival:** no corneal stage or layer term exists; CL:0000575 is the best existing term.

**Against the tracker:** agree that CL lacks a term, but disagree that this label needs its own. A transitional state between two stages is not a cell type CL would add, and the authors doubted the cluster and merged it into Corneal_superficial_TDC in v3. If a superficial corneal epithelial cell term is requested (see 132 and 128), this label is supporting evidence for it. Suggest retiring this item in favour of that request.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  new-term-needed only at the superficial-cell grain; no term for a PMC-to-TDC state is warranted; best existing CL:0000575 corneal epithelial cell, under the current CL:0000066
confidence: med
confidence_reason: >-
  no corneal layer term exists by any search; the judgement that a transitional state is not a CL type is mine, supported by the authors' own doubt and v3 merge
assumptions: annotation taken at face value
next: stop
next_reason: >-
  no separate request; fold into the superficial corneal epithelial cell request that 132 leads. A person should decide whether to retire this item
term: >-
  none; supports proposed new term superficial corneal epithelial cell (interim CL:0000575 corneal epithelial cell)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```
