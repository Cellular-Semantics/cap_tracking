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

## annotation-check — 2026-12-09

**Question:** what layers does Corneal_superficial_TDC (3579/3580, 63,553
cells) hold?

**Done (shared by the corneal follow-up checks of 2026-12-09):** CAP's
expression endpoint worked again by the afternoon for 3580 and 3581, but
not for 3579. `cap-current-dataset`: 3579, 3580 and 3581 current (v3.0).
`cap expression` (cap-client 0.4.0):
- 3580 (scRNA, all cells; carries the same corneal labels as 3579), 12
  genes for the four corneal and limbal basal-to-superficial labels, with
  per-cell values (`reports/ocular-surface/raw/corneal-annotation-check/3580_basal_percell.csv`). A cell counts as dividing if MKI67, TOP2A or
  TK1 is detected at all.
- 3581 (snRNA), 10 genes, by `tissue` and `study` (`reports/ocular-surface/raw/corneal-annotation-check/3581_muc_basal_panel.csv`).
Values are the percentage of cells with any detection. Basal markers: LAMA3
(van Zyl et al. 2022, PMID:35858321: "basal cells of all three regions
expressed LAMA3"; corneal basal cells "strongly NTRK2 positive"), COL17A1,
ITGB4, ITGA6.

**3580, % of cells:**

| Label | n | dividing | COL17A1 | LAMA3 | ITGB4 | ITGA6 | TP63 | KRT14 | KRT3 | GJB6 |
|---|---|---|---|---|---|---|---|---|---|---|
| Corneal_basal_lTAC | 7,301 | 31 | 99 | 82 | 68 | 92 | 71 | 95 | 62 | 96 |
| — not dividing | 5,015 | 0 | 99 | 84 | 64 | 92 | 70 | 95 | 59 | 96 |
| Corneal_suprabasal_PMC | 45,660 | 7 | 99 | 81 | 61 | 91 | 50 | 94 | 58 | 93 |
| — not dividing | 42,501 | 0 | 99 | 80 | 60 | 90 | 49 | 94 | 57 | 93 |
| Corneal_superficial_TDC | 63,553 | 2 | 74 | 19 | 29 | 48 | 31 | 55 | 82 | 79 |
| Limbus_basal_LSC/LPC | 27,508 | 5 | 90 | 59 | 50 | 58 | 48 | 99 | 3 | 28 |

**3581, % of nuclei** (NTRK2 from the 2026-12-08 panel):

| Label | n | COL17A1 | LAMA3 | ITGB4 | NTRK2 | MUC16 | MUC4 | MUC20 | KRT24 | BCAS1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Epi-TAC | 1,770 | 95 | 72 | 70 | 58 | 15 | 1 | 13 | 20 | 5 |
| Epi-PMC | 23,875 | 99 | 88 | 78 | 82 | 12 | 1 | 13 | 20 | 5 |
| Epi-TDC | 50,366 | 65 | 17 | 36 | 14 | 65 | 3 | 38 | 40 | 33 |
| Corneal_Superficial_Epi | 5,330 | 17 | 6 | 10 | 5 | 100 | 31 | 89 | 87 | 94 |
| Conj-Epi | 1,958 | 4 | 5 | 27 | 2 | 54 | 93 | 91 | 4 | 94 |

**Layers this shows:**
- scRNA (3579/3580): Corneal_basal_lTAC and Corneal_suprabasal_PMC are both
  the corneal basal layer (COL17A1 99%, LAMA3 about 80%). They differ in how
  many cells are dividing (31% against 7%), not in basal markers, even among
  their non-dividing cells. Corneal_superficial_TDC holds the wing and
  superficial cells (LAMA3 19%, KRT3 82%).
- snRNA (3581): Epi-TAC (basal, dividing), Epi-PMC (basal, not dividing;
  NTRK2 82%), Epi-TDC (mostly wing, with some superficial cells: MUC16 65%,
  KRT24 40%), Corneal_Superficial_Epi (superficial: MUC16 100%, basal
  markers under 20%).

**What the cells are:** the suprabasal corneal layers, wing and superficial
together: basal markers low (LAMA3 19%, ITGB4 29%), KRT3 highest of the
corneal labels (82%), and from the 2026-12-08 panel KRT24 51% and BCAS1 20%
(superficial cells in the snRNA data: 87% and 94%). 2% dividing.

**Effect on the mapping:** none; CL:0000575 stays. This is also where the
wing cells of the scRNA data are, since the label named suprabasal (129)
turns out to be basal.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  wing and superficial corneal cells together (LAMA3 19%, KRT3 82%, KRT24 51%, BCAS1 20%); the scRNA data's only suprabasal corneal label
confidence: med
confidence_reason: basal and superficial markers agree; scRNA detection only
assumptions: >-
  cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: stop
next_reason: >-
  CAP edit to CL:0000575 as drafted; note to authors about the layer names
term: CL:0000575 corneal epithelial cell
class: under-specific
data: >-
  reports/ocular-surface/raw/corneal-annotation-check/3580_basal_panel.csv
versions: >-
  cap-client 0.4.0 (cap expression, 2026-12-09); CAP project 1077 v3.0, datasets 3580 and 3581 (3579 still failed on 2026-12-09, so 3580, which carries the same corneal labels, was used)
```
