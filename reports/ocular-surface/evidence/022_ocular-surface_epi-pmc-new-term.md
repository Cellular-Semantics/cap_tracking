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

## annotation-check — 2026-12-09

**Question:** does Epi-PMC (3578 and 3581) split into the basal (130) and
suprabasal (129) profiles of v3, so that a request could be for corneal
layer terms rather than a "post-mitotic" term?

**Done (shared by the three corneal rows checked today):** `cap-current-dataset`
on 3578 and 3581 (both current, project 1077 v3.0). No new expression could
be pulled: on 2026-12-09 `cap expression` (cap-client 0.4.0) failed for every
gene on 3578, 3579 and 3581, including KRT15 on 3581, which worked on
2026-12-08 (logs in `reports/ocular-surface/raw/corneal-annotation-check/`). So this check reuses the panels pulled on
2026-12-08 for the limbal rows: 12 markers on 3578 by `tissue`, 23 markers and
a cell-cycle panel on 3579, and 20 markers on 3581 by `tissue` and `study`.
It also reads the 3579 obs table (`celltype_legency` links each v3 label to
its 3578 name; `published_annotation` holds the source papers' labels).
Values are the percentage of cells with any detection. There was no DE
against siblings. Not checked because the pull failed: COL17A1, ITGB4 and
MUC16 in any dataset; RARRES1, ENTPD1 and KRT24 in 3578 and 3581.
Marker meanings follow the 023 literature check (van Zyl et al. 2022,
PMID:35858321): limbal basal KRT15+ KRT12− GJB6−, limbal wing KRT15+ KRT12+
GJB6+, limbal superficial BCAS1+ RARRES1+ ENTPD1+; KRT13, KRT4 and MUC4 mark
conjunctiva.

**3579, the v3 labels of the 54,675 Epi-PMC cells it shares with 3578:**
Corneal_suprabasal_PMC 43,065 (79%), Corneal_basal_lTAC 6,952 (13%),
Corneal_superficial_TDC 2,437 (4%), limbal and conjunctival labels 2,221
(4%). 38,840 (71%) come from cornea samples. Of the cells with a published
label, Chen's own reference calls 1,997 of 2,426 PMC.

**3579, the two main successors, % of cells:**

| Label | n | KRT14 | KRT15 | TP63 | KRT19 | GJB6 | KRT12 | KRT3 | KRT24 | MKI67 | TOP2A | TK1 | CDK1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corneal_basal_lTAC | 7,299 | 95 | 45 | 71 | 33 | 96 | 100 | 62 | 16 | 23 | 25 | 24 | 23 |
| Corneal_suprabasal_PMC | 45,660 | 94 | 51 | 50 | 44 | 93 | 99 | 58 | 16 | 2 | 3 | 5 | 3 |
| Corneal_superficial_TDC | 63,553 | 55 | 21 | 31 | 29 | 79 | 99 | 82 | 51 | 0 | 1 | 2 | 1 |

**3578 Epi-PMC (64,378):** KRT14 93%, KRT15 55%, KRT19 48%, GJB6 93%,
KRT12 99%, MKI67 4%, TOP2A 6%. Cornea-sample cells (40,220): KRT15 41%,
KRT19 35%. Limbus-sample (12,064) and Chen limbal (6,592) cells: KRT15 73%
and 93%. **3581 Epi-PMC (23,875 nuclei):** 95% cornea samples; KRT15 4%,
KRT19 5%, KRT12 98%, KRT3 62%, MKI67 0%.

**What the cells are:**
- **The lower corneal epithelium.** Both successors have high KRT14 and GJB6
  and less KRT3 and KRT24 than the superficial label. So Epi-PMC is the
  basal plus wing compartment, under the superficial cells.
- **The v3 split is a cycling split, not a layer split.** lTAC and PMC differ
  mainly in cell-cycle genes (MKI67, TOP2A, TK1, CDK1 around 23% vs 2 to 5%)
  and modestly in TP63 (71% vs 50%). The layer keratins KRT14, KRT15, GJB6,
  KRT12 and KRT3 are the same in both. With these markers I can't tell basal
  from wing cells. COL17A1 and ITGB4, the basal markers that might, could
  not be pulled.
- **Mostly corneal, with a limbal fringe in 3578.** As with Epi-TDC, the
  limbus-sample cells in 3578 are KRT15-high. 3581 Epi-PMC is cleanly
  corneal.

**Effect on the request:** CL does not need a "post-mitotic corneal
epithelial cell"; the label names a stage in one renewal model, not a cell
type. The cells are corneal basal and wing cells together. A request for
corneal basal and corneal wing epithelial cell terms is plausible, but this
atlas cannot yet tell the two apart. That needs COL17A1 and ITGB4 detection,
or literature that defines the layers by markers present here.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  not a distinct post-mitotic type; Epi-PMC is the lower corneal epithelium (basal plus wing, KRT14 and GJB6 high) and the authors' v3 basal/suprabasal split tracks cell cycling (MKI67, TK1 around 23% vs 2-5%), not layer keratins
confidence: med
confidence_reason: >-
  the obs relabel and 3579 profiles are consistent; but COL17A1 and ITGB4, which could separate basal from wing cells, could not be pulled
assumptions: >-
  cap tissue field taken as sampling site; layer markers as in van Zyl 2022
next: annotation-check
next_reason: >-
  finish with basal markers (COL17A1, ITGB4, KRT5) on 3579 corneal labels once CAP expression works again; without them no layer term can be defined from this atlas. Do not request a post-mitotic term
term: >-
  none; possible new terms corneal basal epithelial cell and corneal wing epithelial cell (interim CL:0000575 corneal epithelial cell)
class: new-term-needed
data: >-
  reports/ocular-surface/raw/limbal-annotation-check/3579_panel.csv; reports/ocular-surface/raw/limbal-annotation-check/3579_cellcycle.csv; reports/ocular-surface/raw/limbal-annotation-check/3578_panel.csv; reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv; reports/ocular-surface/raw/epi-stages/3579_obs.tsv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, datasets 3578, 3579, 3581
```

## Retired — 2026-12-09

Maria retired this work item on 2026-12-09 (`just retire`; the reason is the
`retire` decision in `data/decisions.jsonl`). Why:

- The annotation-check above found that Epi-PMC is not a cell type CL should
  add. "PMC" (post-mitotic cell) is a stage in one model of corneal renewal.
  The label holds the lower corneal epithelium, basal and wing cells together.
- In datasets 3579/3580 the authors split the same cells into
  Corneal_basal_lTAC (row 130) and Corneal_suprabasal_PMC (row 129). That
  split follows cell cycling (MKI67, TK1 around 23% against 2 to 5%), not
  layer keratins.
- Corneal basal or wing epithelial cell terms may still be worth requesting.
  If so, base the request on 129 and 130, the cleaner labels, after checking
  COL17A1 and ITGB4 (CAP's expression endpoint failed on 2026-12-09). Those
  rows are mapping fixes, so a request would need new-term items for them
  (through triage and `just accept`).
- The mapping fix for the same label, `022_ocular-surface_epi-pmc` (CAP edit
  to CL:0000575), stays.

## Correction — 2026-12-09

The annotation-check above, and the retirement note, say Epi-PMC holds basal
and wing cells together. Basal markers pulled later the same day show it is
the corneal **basal** layer (3581: COL17A1 99%, LAMA3 88%, NTRK2 82%; its
3578 cells became two basal labels in 3580). See the 2026-12-09
annotation-check in `022_ocular-surface_epi-pmc.md`. The retirement still
stands: no "post-mitotic" term is warranted. But a **corneal basal epithelial
cell** term is now better supported than the retirement note suggested,
with Epi-PMC (3581) as a clean example.
