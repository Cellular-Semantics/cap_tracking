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

## annotation-check (follow-up) — 2026-12-09

**Question:** the 2026-12-09 annotation-check found about three quarters of
these cells show no cell-cycle signal. Are those non-dividing cells basal
(so the label is basal cells enriched for dividing ones) or suprabasal?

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

**Answer:** basal. The 5,015 non-dividing cells have COL17A1 99%, LAMA3
84%, ITGB4 64%, ITGA6 92%, the same as the dividing cells (99, 78, 77, 93)
and as Corneal_suprabasal_PMC, which is also basal. So lTAC and PMC are one
basal layer split by how many cells are dividing (31% against 7%). In the
classic model, where corneal basal cells are the transit amplifying cells
(Schermer 1986, PMID:2424919), both labels are transit amplifying cells; in
the narrow sense used by van Zyl and Li JM (cells caught dividing), about a
third of lTAC is.

**Effect:** unchanged for the mapping (CL:0000575) and for CL #3917: 130 is
supporting evidence; its dividing cells are basal, which fits the request's
"basal layer".

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  the non-dividing cells are basal too (COL17A1 99%, LAMA3 84%); lTAC is basal cells enriched for dividing ones (31% against 7% in the PMC label), not a separate layer
confidence: med
confidence_reason: >-
  per-cell detection on 7,301 cells with four basal markers; scRNA detection only
assumptions: >-
  cap tissue field taken as sampling site; a cell counts as dividing if MKI67, TOP2A or TK1 is detected
next: stop
next_reason: CAP edit to CL:0000575 as drafted; supporting label for CL #3917
term: CL:0000575 corneal epithelial cell (supports requested transit amplifying cell of corneal epithelium, CL #3917, led by 131)
class: under-specific
data: >-
  reports/ocular-surface/raw/corneal-annotation-check/3580_basal_panel.csv; reports/ocular-surface/raw/corneal-annotation-check/3580_basal_percell.csv
versions: >-
  cap-client 0.4.0 (cap expression, 2026-12-09); CAP project 1077 v3.0, datasets 3580 and 3581 (3579 still failed on 2026-12-09, so 3580, which carries the same corneal labels, was used)
```

## mapping-check (new CL terms) — 2026-12-15

**Why again:** the 2026-12-09 mapping-check chose CL:0000575 because CL had
no corneal layer or transit amplifying terms. CL has since added both (PRs
#3918 and #3920, merged 2026-12-15).

**Read as:** what the cells are, per the annotation-checks of 2026-12-09:
corneal basal cells (COL17A1 99%, LAMA3 82%, ITGA6 92% in 3580), enriched
for dividing cells: 31% show MKI67, TOP2A or TK1, against 7% in
Corneal_suprabasal_PMC (129). The non-dividing 69% carry the same basal
markers. The label says "basal late transit amplifying cells".

**Searches:** shared with 129 today (same folder). `release`: OLS4 CL
2026-11-13, Ubergraph CL 2026-06-08. No released term for corneal basal or
corneal transit amplifying cells (`exact` + `stemmed`, 0 hits). `oq term`
(Ubergraph) confirmed CL:0000066, CL:0000575 (under CL:0000066) and
CL:0009010 transit amplifying cell (not under CL:0000066); it found nothing
for CL:0020151 or CL:0020152, which are not released. Both read from CL
master `cl-edit.owl` at commit 3b4c8f8 (2026-12-15):
- CL:0020152 corneal basal epithelial cell: defined by location, "forms the
  single innermost layer of the corneal epithelium", with LAMA3 and NTRK2
  separating it from wing and superficial cells. `SubClassOf CL:0000575`.
- CL:0020151 transit amplifying cell of corneal epithelium: `CL:0009010 and
  part_of UBERON:0001772`, `SubClassOf CL:0000575`. Defined as "sparsely
  distributed among the basal cells"; its comment separates it from "the
  committed basal cells" by proliferation genes (MKI67, TOP2A, BIRC5, UBE2C,
  TK1).
The two are siblings under CL:0000575; CL does not make transit amplifying
cells a kind of corneal basal cell (team decision 2026-12-15 not to ask for
that).

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | true but uninformative |
| CL:0000575 | corneal epithelial cell | under current | rejected now: the interim term; true but coarser |
| CL:0020152 | corneal basal epithelial cell | under current (via CL:0000575; CL master only) | **chosen**: true of every cell in the label by its basal markers, dividing or not |
| CL:0020151 | transit amplifying cell of corneal epithelium | under current (via CL:0000575; CL master only) | close rival: matches the authors' label and the dividing third; rejected because its own definition uses the narrow sense (cells with proliferation genes) and about two thirds of cells show none |

**Why this and not the nearest rival:** CL:0020152 is true of the whole
label; CL:0020151 fits only the dividing third under its own definition, so
mapping the label there would claim more than the cells show. Detection
underestimates dividing cells (scRNA dropout, and cells between divisions
show no cell-cycle genes), so the true fraction is higher than 31%, but
nothing shows it is most of the label.

**Against the tracker:** agree with class `under-specific`; the proposal
`CL:0000575` (feedback filed 2026-12-09) should move to CL:0020152 once
released. This differs from the 2026-12-09 checks, which treated 130 as
supporting the transit amplifying term: it still supports that term's
request, but the label as a whole is better mapped to the basal term. If the
curator prefers to follow the authors' label, CL:0020151 is the alternative.

```verdict
step: mapping-check
date: 2026-12-15
verdict: >-
  under-specific; CL:0020152 corneal basal epithelial cell (CL master, not yet released) sits under the current CL:0000066 epithelial cell, via the interim CL:0000575; close rival CL:0020151 transit amplifying cell of corneal epithelium
confidence: low
confidence_reason: >-
  the two candidates are siblings and the label sits between them (31% dividing by detection, which undercounts); the choice rests on the transit amplifying term's narrow definition; neither term is in OLS4 yet
assumptions: annotation per annotation-checks of 2026-12-09 (basal, enriched for dividing cells)
next: stop
next_reason: >-
  a person decides between CL:0020152 and CL:0020151 before the second round of CAP feedback, once the terms are in a CL release and in OLS4
term: CL:0020152 corneal basal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; CL master cl-edit.owl at 3b4c8f8 for CL:0020151, CL:0020152; semantic search not rerun
```
