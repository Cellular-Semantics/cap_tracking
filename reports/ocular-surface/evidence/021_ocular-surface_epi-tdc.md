# 021_ocular-surface_epi-tdc: Epi-TDC

Evidence dossier, started 2026-11-19 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Tracker evidence | KRT12, rising KRT3 |

## mapping-check — 2026-11-19

**Read as:** a differentiated corneal epithelial cell. `Epi` is read as
epithelial. `TDC` is read as terminally differentiated cell, which is an
assumed expansion: the row does not spell it out. The cornea comes from the
tracker evidence (KRT12, rising KRT3), read as a corneal epithelial program.
The atlas, ocular surface, covers both cornea and conjunctiva, so the location
rests on that marker note. The TDC stage does not change the mapping, because
CL has no stage subtypes of corneal epithelial cell (see below).

**Searches:** OLS4 serves CL 2026-11-13 and Ubergraph serves 2026-06-08. The
backend is named below.
- `exact` + `stemmed` (OLS4, one query at a time after OLS4 returned HTTP 500
  errors on batches): `corneal epithelial cell` → CL:0000575 (exact, label);
  `conjunctival epithelial cell` → CL:1000432 (exact, label);
  `limbal epithelial cell` → CL:4033093 (stemmed);
  `superficial corneal epithelial cell` and `corneal wing cell` → 0 hits;
  `terminally differentiated cell` → T cell terms only, irrelevant;
  `transit amplifying cell` → CL:0009010 and gut subtypes only.
- Cohort (Ubergraph): CL:0000575 has no descendants. CL has no basal, wing or
  superficial corneal epithelial subtypes.
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL): "terminally
  differentiated suprabasal corneal epithelial cell of the ocular surface
  expressing keratin 12 and keratin 3". This returned CL:0000575 and CL:4033093,
  plus keratinised cells from other tissues.
- Confirmed in one `term` call (Ubergraph): CL:0000066, CL:0000575,
  CL:1000432, CL:4033093. None is obsolete.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | rejected: correct but far too broad (713 descendants) |
| CL:0000575 | corneal epithelial cell | under current | chosen: `subsumed_by` CL:0000066; `part of` UBERON:0001772 corneal epithelium; no subtypes, so it is the finest grain CL offers |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva, while the KRT12 note points to cornea |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (under epithelial fate stem cell) | rejected: a basal stem cell, the opposite end of the program from a terminally differentiated cell |

**Why this and not the nearest rival:** CL:0000575 and CL:1000432 are both
ocular surface epithelial cells under the current term. The KRT12 and KRT3
evidence on the row decides it for cornea.

**Against the tracker:** agree with class `under-specific` and proposal
`CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-11-19
verdict: under-specific; CL:0000575 corneal epithelial cell sits under the
  current CL:0000066 epithelial cell
confidence: high
confidence_reason: the exact label match and the semantic search agree, and
  CL:0000575 has no subtypes, so no finer term exists. The cornea location
  rests on the tracker's KRT12/KRT3 note.
assumptions: annotation taken at face value; TDC read as terminally
  differentiated cell
next: stop
next_reason: the term fits the tissue and the markers as recorded; CAP edit
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```

## mapping-check — 2026-12-09

**Read as:** as in the 2026-11-19 section: Epi-TDC, a differentiated corneal epithelial cell (3578 scRNA and 3581 snRNA). New since then: the 136 dossier records that about 16k of the 72.5k Epi-TDC cells in 3578 were relabelled Limbus_superficial_TDC_like in v3, per the 3579 `celltype_legency` column, and the rest Corneal_superficial_TDC (row 128). The 3578 rationale also lists 99.5% limbal superficial and 26.1% Conj matches. So the label now spans corneal and limbal superficial cells.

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
| CL:0000575 | corneal epithelial cell | under current | still the best existing term for the corneal majority; but it asserts cornea for about a fifth of cells the authors now call limbal |
| CL:0000240 | stratified squamous epithelial cell | under current | fallback: true of both corneal and limbal cells, if the mix matters |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** CL:0000575 fits the majority; CL:0000240 is the only existing term true of the whole mixed label. The requested CL #3908 (corneal limbus epithelial cell) is not yet in CL, so no limbal term can be offered.

**Against the tracker:** agree with class `under-specific`. Disagree, now, with stopping at CL:0000575 without a look: the term asserts a location that part of the label does not meet.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell (under the current CL:0000066) is still the best term for the corneal majority, but about 16k of 72.5k cells in 3578 are limbal by the authors' v3 labels
confidence: med
confidence_reason: >-
  the ontology answer is unchanged; the doubt is about how much of the label CL:0000575 is true of
assumptions: >-
  annotation taken at face value; the 16k figure comes from the 136 dossier's obs reading
next: annotation-check
next_reason: >-
  CL:0000575 asserts cornea and about a fifth of the cells are limbal; check the tissue split in 3578 and 3581 and decide between CL:0000575 (majority) and CL:0000240 (true of all)
term: >-
  CL:0000575 corneal epithelial cell (alternative CL:0000240 stratified squamous epithelial cell)
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-09

**Question:** the mapping-check proposes CL:0000575 corneal epithelial cell,
but about 16k Epi-TDC cells were relabelled as limbal in v3. How much of
Epi-TDC is corneal, in each dataset?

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

**3578 (scRNA, 72,541 cells), Epi-TDC by sample tissue, % of cells:**

| Tissue | n | KRT15 | KRT19 | KRT13 | KRT14 | GJB6 | KRT12 | IGFBP3 |
|---|---|---|---|---|---|---|---|---|
| cornea | 41,607 | 12 | 19 | 19 | 49 | 78 | 98 | 15 |
| corneal epithelium | 1,059 | 10 | 9 | 22 | 32 | 80 | 99 | 14 |
| corneo-scleral junction (limbus) | 15,977 | 75 | 72 | 58 | 76 | 83 | 97 | 31 |
| ocular surface region (Lako) | 9,344 | 51 | 65 | 58 | 49 | 75 | 99 | 29 |
| tunica fibrosa of eyeball (Chen GSE153515, limbal) | 4,260 | 78 | 49 | 49 | 95 | 93 | 98 | 54 |
| all | 72,541 | 35 | 39 | 35 | 57 | 79 | 98 | 23 |

For comparison in 3579: Corneal_superficial_TDC KRT15 21, KRT19 29;
Limbus_superficial_TDC_like KRT15 80, KRT19 67, GJB6 85 (the 136 dossier).

**3579, the v3 labels of the 62,169 Epi-TDC cells it shares with 3578:**
44,327 (71%) went to corneal labels, nearly all Corneal_superficial_TDC
(43,757). 16,339 (26%) went to Limbus_superficial_TDC_like, and about 1,500
to limbal basal, eTAC and conjunctival labels. By tissue, 34,883 of 38,439
cornea-sample cells got corneal labels, but only 7,262 of 15,274
corneo-scleral junction cells and 94 of 4,228 Chen limbal cells did. Of the
Lako cells with a published label, 1,357 of 2,323 were "limbal suprabasal
epithelial cells" there.

**3581 (snRNA, 50,366 nuclei):** 47,800 (95%) from cornea samples; KRT15 2%,
KRT19 5%, KRT13 2%, KRT12 96%, KRT3 85%. Cleanly corneal.

**What the cells are:**
- **3581 Epi-TDC is corneal epithelium**, matching CL:0000575 fully.
- **3578 Epi-TDC is mixed.** The cornea-sample cells (about 60%) have the
  corneal profile (KRT15 and KRT19 low). The limbus-sample and Chen limbal
  cells (about 28%) have the limbal wing profile, like 136. The Lako
  whole-surface cells sit between the two. The authors' own v3 split puts
  71% in corneal and 26% in limbal superficial labels, which agrees.
- Not conjunctival in bulk: conjunctival labels got under 1% of the cells.
- Side finding for row 128: Corneal_superficial_TDC itself has 15,148 of its
  63,553 cells from corneo-scleral junction samples (24%).

**Effect on the mapping:** CL:0000575 is right for 3581 and for the large
majority of 3578. The limbal minority in 3578 belongs under the requested
corneal limbus epithelial cell (CL #3908), not under any existing corneal
term. The authors have already split it out in v3, so the 3578 label is a
legacy name. CL:0000240 stratified squamous epithelial cell would be true of
all of it, but it throws away the cornea for about 70% of cells. I recommend
CL:0000575 on both datasets, with a note to the authors about the limbal
part of the 3578 label.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  as labelled for 3581 (corneal, KRT15 2%, KRT19 5%); mixed for 3578, where about 70% of cells are corneal and about 26% are limbal wing-like cells the authors moved to Limbus_superficial_TDC_like in v3
confidence: med
confidence_reason: >-
  sample tissue, marker profiles and the authors' v3 relabel agree on the split; detection rates only, no DE, and the Lako cells are of mixed origin
assumptions: >-
  cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: stop
next_reason: >-
  CAP edit to CL:0000575 on both datasets, which fits the corneal majority; add a note to the authors that part of the 3578 label is limbal. A curator may prefer CL:0000240 for 3578
term: CL:0000575 corneal epithelial cell
class: under-specific
data: >-
  reports/ocular-surface/raw/limbal-annotation-check/3578_panel.csv; reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv; reports/ocular-surface/raw/limbal-annotation-check/3579_panel.csv; reports/ocular-surface/raw/epi-stages/3579_obs.tsv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, datasets 3578, 3579, 3581
```
