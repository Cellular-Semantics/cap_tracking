# 022_ocular-surface_epi-pmc: Epi-PMC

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
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Epi-PMC: COL17A1, CXCL14, MIR205HG, TKT, TGFBI, GJB6, NQO1, CTSV, ALDH3A1, CLU \| Epi-PMC: COL17A1, NKAIN2, MIR205HG, DST, IVNS1ABP, RASSF6, LAMA3, TENM2, MOXD1, SOX6 |
| Synonyms | Epi-PMC: epitheliocyte \| Epi-PMC: epitheliocyte |
| Rationale | Epi-PMC: majorclass annotated by KRT5; from Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 and KRT12 expression increase; 82.2% limbal neural crest progenitors from Lako adult dataset;59.7% corneal epithelium+59.4% limbal stem/progenitor cells+58.6% proliferating epithelial progenitors from Lako fetal dataset;99.4% PMC+64.5% TAC from Chen dataset \| Epi-PMC: 95.3% K_Epi-Basal+21.3% K_Epi-TA from Sanes datasets; majorclass annotated by PAX6; from Epi-TAC, Epi-PMC, Epi-TDC/PMC, to Epi-TDC, KRT3 expression increases |

## mapping-check — 2026-12-09

**Read as:** corneal epithelial post-mitotic cells ("PMC" = post-mitotic cell), datasets 3578 (scRNA) and 3581 (snRNA). Markers COL17A1, MIR205HG, GJB6, TGFBI, ALDH3A1, KRT12 gradient; rationale 99.4% PMC + 64.5% TAC (Chen) and 95.3% K_Epi-Basal + 21.3% K_Epi-TA (Sanes). It also gives 82.2% "limbal neural crest progenitors" from the Lako adult reference. Per the 3579 `celltype_legency` column, the v3 labels split it into Corneal_suprabasal_PMC (row 129) and Corneal_basal_lTAC (row 130), both corneal.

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
| CL:0000575 | corneal epithelial cell | under current | **chosen**: corneal, covers both the basal and suprabasal parts |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva; the label and markers say cornea |
| CL:0009010 | transit amplifying cell | other branch (not under epithelial cell) | rejected: the label says post-mitotic |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** the label mixes basal and suprabasal corneal cells, so only a term spanning both layers fits; CL:0000575 is that term.

**Against the tracker:** the tracker has no proposed term for this mapping_fix item. I propose CL:0000575, the same as for its successors 129 and 130. Agree with class `under-specific`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell
confidence: med
confidence_reason: >-
  no finer term exists and the authors' v3 relabel puts every part of this label in the cornea; the Lako 'limbal neural crest progenitor' match in the rationale is unexplained
assumptions: annotation taken at face value (PMC read as post-mitotic cell)
next: stop
next_reason: >-
  the term fits the tissue and markers as recorded; CAP edit on 3578 and 3581. Set CL:0000575 as this item's proposal
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-09

**Question:** what layer is Epi-PMC (3578/3581)? The retired new-term
item's annotation-check of 2026-12-09 read it as basal plus wing cells
together; it could not check basal markers then.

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

**What the cells are:** corneal **basal** cells. In 3581, Epi-PMC has
COL17A1 99%, LAMA3 88%, ITGB4 78% and NTRK2 82% (van Zyl's corneal basal
marker), against LAMA3 17% and NTRK2 14% in Epi-TDC. In 3578, its cells
became Corneal_suprabasal_PMC (79%) and Corneal_basal_lTAC (13%) in
3579/3580, and both of those are basal by the 3580 data. This corrects the
"basal plus wing" reading in the retired new-term item's dossier.

**Effect on the mapping:** none; CL:0000575 stays.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  Epi-PMC is corneal basal epithelium (3581: COL17A1 99%, LAMA3 88%, NTRK2 82%; its 3578 cells became two basal labels in 3580), not basal plus wing
confidence: med
confidence_reason: >-
  basal markers agree in both technologies and match the Sanes K_Epi-Basal match in the rationale; detection rates only
assumptions: >-
  cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: stop
next_reason: >-
  CAP edit to CL:0000575 as drafted; a corneal basal epithelial cell term would be finer (CL has none)
term: CL:0000575 corneal epithelial cell
class: under-specific
data: >-
  reports/ocular-surface/raw/corneal-annotation-check/3581_muc_basal_panel.csv; reports/ocular-surface/raw/corneal-annotation-check/3580_basal_panel.csv
versions: >-
  cap-client 0.4.0 (cap expression, 2026-12-09); CAP project 1077 v3.0, datasets 3580 and 3581 (3579 still failed on 2026-12-09, so 3580, which carries the same corneal labels, was used)
```
