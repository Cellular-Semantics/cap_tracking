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

## annotation-check — 2026-12-09

**Question:** is Corneal_basal_lTAC (3579/3580, scRNA, 7,299 cells) a
population of dividing corneal basal cells, as the label says?

**Done:** no new pull (CAP's expression endpoint failed on 2026-12-09). This
reuses the 3579 marker panel and cell-cycle panel pulled on 2026-12-08 for
the limbal checks, and the 3579 obs table. Values are the percentage of
cells with any detection. No DE against siblings.

**Where the cells come from:** cornea 5,079 (70%), corneal epithelium 295,
corneo-scleral junction 1,318 (18%), Lako whole-surface samples 371, Chen
limbal reference 143, other 93. Of the 307 cells Chen's reference called TAC,
128 are in this label (72 in Corneal_suprabasal_PMC, 56 in
Limbus_basal_LSC/LPC).

**3579, % of cells:**

| Label | n | MKI67 | TOP2A | TK1 | UBE2C | BIRC5 | CENPF | RRM2 | TP63 | KRT14 | KRT15 | KRT12 | KRT3 | GJB6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Corneal_basal_lTAC** | 7,299 | 23 | 25 | 24 | 25 | 25 | 24 | 19 | 71 | 95 | 45 | 100 | 62 | 96 |
| Corneal_suprabasal_PMC | 45,660 | 2 | 3 | 5 | 2 | 3 | 3 | 2 | 50 | 94 | 51 | 99 | 58 | 93 |
| Corneal_superficial_TDC | 63,553 | 0 | 1 | 2 | 1 | 1 | 1 | 1 | 31 | 55 | 21 | 99 | 82 | 79 |
| Limbus_basal_LSC/LPC | 27,508 | 2 | 3 | 4 | 3 | 3 | 4 | 3 | 48 | 99 | 97 | 51 | 3 | 28 |

**What the cells are:**
- **Corneal:** KRT12 100%, mostly cornea samples, KRT15 45% (limbal basal 97%).
- **The dividing corneal cells of the scRNA data:** every cell-cycle gene is
  at 19 to 25%, about ten times Corneal_suprabasal_PMC. The genes include the
  transit amplifying signature of Li JM et al. 2021 (TK1, UBE2C, CENPF, RRM2).
- **A mixed label:** about three quarters of the cells show no cell-cycle
  genes, and the layer keratins match Corneal_suprabasal_PMC. "Basal" rests
  mainly on TP63 (71% against 50%). So the label is dividing corneal cells
  plus non-dividing neighbours, less clean than 131 Epi-TAC (MKI67 40% in
  snRNA).

**Effect on the mapping:** CL:0000575 stays right. The label supports, but is
not the clearest example of, a corneal transit amplifying cell term; 131
should lead.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  partly as labelled; corneal (KRT12 100%, 70% cornea samples) and the
  scRNA label holding the dividing corneal cells (cell-cycle genes 19-25%,
  about ten times the suprabasal label, 128 of Chen's 307 TAC cells), but
  about three quarters of cells show no cell-cycle signal and the basal
  claim rests mainly on TP63
confidence: med
confidence_reason: >-
  cell-cycle genes and the Chen reference cells agree; detection rates from
  saved panels only, no DE, and the label mixes dividing and non-dividing cells
assumptions: cap tissue field taken as sampling site
next: literature-check
next_reason: shared with 131, which leads the corneal transit amplifying cell request
term: CL:0000575 corneal epithelial cell
class: new-term-needed
data: >-
  reports/ocular-surface/raw/limbal-annotation-check/3579_panel.csv; reports/ocular-surface/raw/limbal-annotation-check/3579_cellcycle.csv; reports/ocular-surface/raw/epi-stages/3579_obs.tsv
versions: cap-client 0.4.0 (cap expression, panels of 2026-12-08); CAP project 1077 v3.0, dataset 3579
```

## literature-check — 2026-12-09

The sources and reasoning are in the 2026-12-09 literature-check of
`131_ocular-surface_epi-tac.md` (same folder): van Zyl et al. 2022
(PMID:35858321), Li DQ et al. 2021 (PMID:33388438, RNAscope of TK1+ cells in
the basal layer of the peripheral cornea), Li JM et al. 2021 (PMID:34297801,
transit amplifying signature genes), and the lineage debate (Majo 2008
PMID:18830243; West 2015 PMID:25815115; Haddad 2014 PMID:24820068).

For this label: Li DQ 2021 is the atlas's "Chen" reference, and 128 of its
307 TAC cells are here. Its dividing cells carry the Li JM signature (TK1,
UBE2C, CENPF, RRM2 at 19 to 25%). So it is supporting evidence for a
"transit amplifying cell of cornea" term. It is not the lead example,
because about three quarters of its cells show no cell-cycle signal. The
"late" in lTAC is the curator's reading of "l", not the authors'.

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  new-term-needed; supporting label for the proposed transit amplifying cell
  of cornea (lead example 131 Epi-TAC). Its dividing cells match published
  human corneal transit amplifying cells (Li DQ 2021, Li JM 2021). Interim
  CAP edit CL:0000575 stands.
confidence: med
confidence_reason: >-
  the literature and Chen's own TAC cells support it; the label mixes
  dividing and non-dividing cells
assumptions: annotation per annotation-check of 2026-12-09
next: stop
next_reason: cite as supporting evidence in the request led by 131; keep the CAP edit to CL:0000575
term: none; supports proposed new term transit amplifying cell of cornea (interim CL:0000575 corneal epithelial cell)
class: new-term-needed
data: none (literature only; data in the annotation-check above)
versions: Semantic Scholar via Asta MCP and PubMed E-utilities, 2026-12-09
```
