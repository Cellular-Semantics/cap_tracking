# 129_ocular-surface_corneal-suprabasal-pmc: Corneal_suprabasal_PMC

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985749; https://celltype.info/project/1077/dataset/3580/label/985779 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | Corneal_suprabasal_PMC: VIT, ANGPTL7, MMP28, MOXD1, NTRK2, BCAM, CPVL, HTRA1, SPARC, IGFBP6 \| Corneal_suprabasal_PMC: VIT, ANGPTL7, MMP28, MOXD1, NTRK2, BCAM, CPVL, HTRA1, SPARC, IGFBP6 |
| Canonical markers | Corneal_suprabasal_PMC: KRT12, KRT3 \| Corneal_suprabasal_PMC: KRT12, KRT3 |
| Synonyms | Corneal_suprabasal_PMC: epitheliocyte \| Corneal_suprabasal_PMC: epitheliocyte |
| Rationale | Corneal_suprabasal_PMC: majorclass annotated by KRT5; 97% PMC,61.3% TAC from Chen dataset \| Corneal_suprabasal_PMC: majorclass annotated by KRT5; 97% PMC,61.3% TAC from Chen dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T002: Corneal suprabasal post-mitotic cells (HTRA1). CL:0000575 is the best existing term; a suprabasal (wing) corneal term may be wanted. Takes in most of old Epi-PMC. Rationale gives 97% PMC but also 61.3% TAC from Chen: annotation check later. |

## mapping-check — 2026-12-09

**Read as:** corneal suprabasal post-mitotic cells ("PMC" = post-mitotic cell), datasets 3579/3580. Markers HTRA1, VIT, ANGPTL7, MMP28, SPARC; canonical KRT12, KRT3. Rationale 97% PMC and 61.3% TAC from the Chen reference. In 3578 these cells were most of Epi-PMC (row 022).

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
| CL:0000575 | corneal epithelial cell | under current | **chosen**: the finest corneal term; fits KRT3/KRT12 and the corneal label |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva; the label and markers say cornea |
| CL:0009010 | transit amplifying cell | other branch (not under epithelial cell) | rejected: the label says post-mitotic, and CL:0009010 leaves the epithelial branch |
| CL:0000240 | stratified squamous epithelial cell | under current | rejected: true, but coarser than CL:0000575 and silent on the cornea |

**Why this and not the nearest rival:** CL:0000575 is the only corneal term; the suprabasal (wing) layer has no term. CL:0009010 would follow the 61.3% TAC match in the rationale, but the label says post-mitotic.

**Against the tracker:** agree with class `under-specific` and proposal `CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0000575 corneal epithelial cell sits under the current CL:0000066 epithelial cell; CL has no suprabasal (wing) corneal term
confidence: high
confidence_reason: >-
  no corneal layer term exists by lexical, descendant or semantic search; the label and canonical markers say cornea
assumptions: annotation taken at face value (PMC read as post-mitotic cell)
next: stop
next_reason: >-
  the term fits the tissue and markers as recorded; CAP edit. The 97% PMC / 61.3% TAC mix in the rationale is a question for the authors, not for the mapping
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-09

**Question:** is Corneal_suprabasal_PMC (3579/3580, 45,660 cells) suprabasal
(wing) epithelium, as its name says?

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

**What the cells are:** corneal **basal** cells, not suprabasal. COL17A1
99%, LAMA3 81%, ITGA6 91% and ITGB4 61%, the same as Corneal_basal_lTAC and
far above Corneal_superficial_TDC (LAMA3 19%). Only 7% are dividing. The
same cells in 3578 were most of Epi-PMC, whose snRNA counterpart in 3581 is
also basal (LAMA3 88%, NTRK2 82%) and matched the Sanes "K_Epi-Basal"
cluster at 95.3% in the authors' rationale.

**Effect on the mapping:** none; CL:0000575 corneal epithelial cell stays
(CL has no corneal basal term). The label name is worth raising with the
authors: "suprabasal" does not fit the markers.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  not as labelled: these are corneal basal cells (COL17A1 99%, LAMA3 81%, ITGA6 91%), not suprabasal; 7% dividing. CL:0000575 still fits.
confidence: med
confidence_reason: >-
  four basal markers agree, and match the snRNA Epi-PMC (LAMA3 88%) and the authors' Sanes basal match; detection rates only, no in situ data in this atlas
assumptions: >-
  cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: stop
next_reason: >-
  CAP edit to CL:0000575 as drafted; tell the authors the label is basal, not suprabasal. A corneal basal epithelial cell term would be finer (CL has none)
term: CL:0000575 corneal epithelial cell
class: under-specific
data: >-
  reports/ocular-surface/raw/corneal-annotation-check/3580_basal_panel.csv; reports/ocular-surface/raw/corneal-annotation-check/3580_basal_percell.csv; reports/ocular-surface/raw/corneal-annotation-check/3581_muc_basal_panel.csv
versions: >-
  cap-client 0.4.0 (cap expression, 2026-12-09); CAP project 1077 v3.0, datasets 3580 and 3581 (3579 still failed on 2026-12-09, so 3580, which carries the same corneal labels, was used)
```

## mapping-check (new CL terms) — 2026-12-15

**Why again:** the 2026-12-09 mapping-check chose CL:0000575 because CL had
no corneal layer terms. CL has since added corneal basal, transit amplifying
and superficial terms (PRs #3915, #3918, #3920, merged 2026-12-10 to
2026-12-15).

**Read as:** what the cells are, per the annotation-check of 2026-12-09, not
the label name: corneal **basal** cells (COL17A1 99%, LAMA3 81%, ITGA6 91% in
3580), mostly not dividing (7%). The label says "suprabasal post-mitotic".

**Searches:** `release`: OLS4 serves CL 2026-11-13, Ubergraph CL 2026-06-08
(backends disagree). `exact` + `stemmed` on "corneal basal epithelial cell",
"transit amplifying cell of corneal epithelium" and "corneal superficial
epithelial cell": 0 hits in the released CL. `oq term` (Ubergraph) confirmed
CL:0000066 epithelial cell, CL:0000575 corneal epithelial cell (subsumed_by
CL:0000066) and CL:0009010 transit amplifying cell (not under CL:0000066);
none obsolete. It found nothing for CL:0020151 or CL:0020152: they are not
in a release yet. Their labels, definitions and axioms were read from CL
master `src/ontology/cl-edit.owl` at commit 3b4c8f8 (2026-12-15):
- CL:0020152 corneal basal epithelial cell: "A corneal epithelial cell that
  forms the single innermost layer of the corneal epithelium ... distinguished
  from wing and superficial corneal epithelial cells by expression of LAMA3
  and NTRK2". `SubClassOf CL:0000575`; no logical definition.
- CL:0020151 transit amplifying cell of corneal epithelium: `CL:0009010 and
  part_of UBERON:0001772`, plus `SubClassOf CL:0000575`. Its comment
  separates it from "committed basal cells" by proliferation genes.
- CL:0020147 corneal superficial epithelial cell: superficial layer; not a
  candidate for basal cells.
Semantic search not rerun: OLS4 does not hold the new terms, and the
2026-12-09 semantic searches found no other corneal layer term.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | true but uninformative |
| CL:0000575 | corneal epithelial cell | under current | rejected now: the interim term; true but coarser than CL:0020152 |
| CL:0020152 | corneal basal epithelial cell | under current (via CL:0000575; CL master only) | **chosen**: the cells' basal markers are the ones its definition names (LAMA3; NTRK2 82% in the matching 3581 Epi-PMC) |
| CL:0020151 | transit amplifying cell of corneal epithelium | under current (via CL:0000575; CL master only) | rejected: only 7% of cells show cell-cycle genes; these are the non-dividing basal cells |
| CL:0020147 | corneal superficial epithelial cell | under current (CL master only) | rejected: superficial layer; LAMA3 81% says basal |

**Why this and not the nearest rival:** CL:0020152 against CL:0020151: both
are basal-layer terms, but 93% of these cells show no cell-cycle genes, so
they are the committed basal cells, not the transit amplifying ones.

**Against the tracker:** agree with class `under-specific`; the proposal
`CL:0000575 corneal epithelial cell` (feedback filed 2026-12-09) should move
to CL:0020152 once it is released. The label name "suprabasal" does not fit;
the mapping follows the cells.

```verdict
step: mapping-check
date: 2026-12-15
verdict: >-
  under-specific; CL:0020152 corneal basal epithelial cell (CL master, not yet released) sits under the current CL:0000066 epithelial cell, via the interim CL:0000575
confidence: med
confidence_reason: >-
  the term's own distinguishing markers fit the cells; rests on the 2026-12-09 annotation-check (med), and the term can't be checked in OLS4 until the next CL release
assumptions: annotation per annotation-check of 2026-12-09 (basal, not suprabasal)
next: stop
next_reason: >-
  second round of CAP feedback, from CL:0000575 to CL:0020152, once the term is in a CL release and in OLS4
term: CL:0020152 corneal basal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; CL master cl-edit.owl at 3b4c8f8 for CL:0020147, CL:0020151, CL:0020152; semantic search not rerun
```
