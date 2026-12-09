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

## annotation-check — 2026-12-09

**Question:** are Epi-TAC nuclei (3581, snRNA, 1,770) corneal epithelial
cells that are dividing, as the label says?

**Done:** no new pull (CAP's expression endpoint failed on 2026-12-09). This
reuses the 3581 panel pulled on 2026-12-08 for the 023 check: 20 markers by
`author_cell_type`, cross-tabulated by `tissue` and `study`. Values are the
percentage of nuclei with any detection. No DE against siblings.

**Where the nuclei come from:** 1,736 (98%) from cornea samples (chen_snrna
1,432, sanes_cornea 304); 34 from corneo-scleral junction.

**3581, % of nuclei:**

| Label | n | MKI67 | KRT12 | KRT3 | KRT5 | TP63 | KRT14 | KRT15 | KRT19 | KRT13 | KRT24 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Epi-TAC** | 1,770 | 40 | 96 | 63 | 92 | 86 | 40 | 3 | 3 | 1 | 20 |
| Epi-PMC | 23,875 | 0 | 98 | 62 | 98 | 95 | 33 | 4 | 5 | 1 | 20 |
| Epi-TDC | 50,366 | 0 | 96 | 85 | 93 | 83 | 8 | 2 | 5 | 2 | 40 |
| LPC | 3,111 | 0 | 26 | 5 | 85 | 88 | 74 | 89 | 75 | 38 | 3 |

MKI67 by source: chen_snrna 43%, sanes_cornea 25%.

**What the cells are:**
- **Corneal epithelium:** KRT12 96%, cornea-sample origin 98%; not limbal
  (KRT15 3% against 89% in LPC) and not conjunctival (KRT13 1%).
- **Dividing:** MKI67 in 40% of nuclei, the only epithelial label of 3581
  with any (Epi-PMC and Epi-TDC 0%). The CAP markers are cell-cycle genes
  (TOP2A, ANLN, SMC4, ECT2) and the canonical markers include RRM2.
- **Lower layers:** KRT14 and TP63 are high and KRT3 is at the Epi-PMC level,
  below Epi-TDC, which fits basal or near-basal cells.

**Effect on the mapping:** the label holds: dividing corneal epithelial
cells. CL:0000575 is true; CL:0009010 transit amplifying cell fits the stage
but drops the tissue. A term under both is what is missing.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  as labelled; Epi-TAC is corneal epithelium (98% of nuclei from cornea
  samples, KRT12 96%, KRT15 3%, KRT13 1%) and is the only dividing epithelial
  label of 3581 (MKI67 40%, against 0% in Epi-PMC and Epi-TDC)
confidence: med
confidence_reason: >-
  sample origin, keratins and the cell-cycle signal agree; snRNA detection
  rates only, from a saved panel, with no DE against siblings
assumptions: cap tissue field taken as sampling site
next: literature-check
next_reason: a new-term request (transit amplifying cell of cornea) needs every step
term: CL:0000575 corneal epithelial cell (a term under both CL:0009010 and CL:0000575 is missing)
class: new-term-needed
data: reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv
versions: cap-client 0.4.0 (cap expression, panel of 2026-12-08); CAP project 1077 v3.0, dataset 3581
```

## literature-check — 2026-12-09

**Question:** do published human studies describe transit amplifying cells
in the corneal epithelium clearly enough for a CL term under both CL:0009010
transit amplifying cell and CL:0000575 corneal epithelial cell, as CL already
has for gut (CL:4047017 transit amplifying cell of gut, under CL:0009010 and
CL:0000066)?

**Sources.** Semantic Scholar snippet search (Asta MCP). I read every passage
below myself and confirmed each PMID and DOI in PubMed.

| Claim | Source | What it says |
|---|---|---|
| Corneal transit amplifying cells exist and are the dividing progeny of the stem cells | Schermer et al. 1986, J Cell Biol, PMID:2424919; Cotsarelis et al. 1989, Cell, PMID:2702690 | Schermer (rabbit): corneal basal cells are more differentiated than limbal basal cells, so they "correspond to transient amplifying cells". Cotsarelis (mouse), from its title: "Existence of slow-cycling limbal epithelial basal cells that can be preferentially stimulated to proliferate" (I read the title and abstract summaries, not the full text). |
| A human single-cell atlas separates corneal transit amplifying cells by cell-cycle genes | van Zyl et al. 2022, PNAS, PMID:35858321 | In central cornea, "The transit amplifying cells were distinguished from committed basal cells by selective expression of the cell proliferation marker MKI67 and other genes involved in DNA replication and cell division including BIRC5, UBE2C, and TOP2A". In the corneoscleral wedge they "did not form a distinct cluster". This is the atlas's "Sanes" reference; Epi-TAC matches its corneal TA cluster 77.7%. |
| In human tissue, TK1+ transit amplifying cells sit in the basal layer of the peripheral cornea | Li DQ et al. 2021, Ocul Surf, PMID:33388438 | RNAscope: "TK1+ cells, which we identified as TACs, were sparsely distributed at the basal epithelium of peripheral cornea"; confirmed by immunostaining. This is the atlas's "Chen" reference. |
| A human transit amplifying cluster with signature markers | Li JM et al. 2021, IOVS, PMID:34297801 | In limbal basal epithelium, a cluster (3.21% of cells) "with 98.1% cells in S and G2/M phases"; signature genes RRM2, TK1, CENPF, NUSAP1, UBE2C and CDC20. |
| Where corneal basal cells come from is debated | Majo et al. 2008, Nature, PMID:18830243; West et al. 2015, World J Stem Cells, PMID:25815115; Haddad & Faria-e-Sousa 2014, Braz J Med Biol Res, PMID:24820068 | Majo (mouse and other mammals): oligopotent stem cells throughout the ocular surface. West: reviews the limbal stem cell hypothesis against the corneal stem cell one, and the possibility that the corneal basal layer maintains itself. Haddad: maintenance "by germinative cells of its basal stratum and not by presumed stem cells of the limbus". |

**Our data against the literature.** Epi-TAC is corneal and 40% MKI67+
(annotation-check above), and its markers are the cell-cycle genes van Zyl
and Li JM use (TOP2A, RRM2). In the scRNA datasets, the matching label is
Corneal_basal_lTAC (130), which holds 128 of the 307 cells Chen's own
reference called TAC.

**Conclusion.** The literature supports a transit amplifying cell of the
corneal epithelium: a dividing basal cell of the corneal epithelium, marked
by cell-cycle genes, with in situ support for its basal, peripheral
location in human (Li DQ 2021). CL has the pattern already for gut. A
new-term request is justified, for example "transit amplifying cell of
cornea":

- parents: CL:0009010 transit amplifying cell and CL:0000575 corneal
  epithelial cell
- located in: UBERON:0001772 corneal epithelium (basal layer, mainly
  peripheral)
- definition along the lines of: a transit amplifying cell of the corneal
  epithelium, in its basal layer, mainly in the peripheral cornea; rapidly
  dividing, marked by cell-cycle genes such as MKI67, TK1, TOP2A, UBE2C and
  RRM2, and giving rise to the wing and superficial cells.

Open points for the request:
- **Lineage.** The definition should not say these cells come from limbal
  stem cells. That is the majority view (Schermer, Cotsarelis, Li DQ) but is
  contested (Majo, West, Haddad); put it in the notes.
- **Scope.** Li JM 2021 finds transit amplifying cells in the limbal basal
  epithelium too. The proposed term covers the corneal epithelium; limbal
  ones would fall under the requested corneal limbus epithelial cell (CL
  #3908), or need a term of their own.
- **State or type.** The cells are defined by dividing at capture. The gut
  terms show CL accepts transit amplifying cells as types, but a reviewer
  may ask.
- **"Wing and superficial cells"** as progeny is inferred from position
  and expression gradients, so it belongs in the notes, not the definition.

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  new-term-needed; published human data (van Zyl 2022, Li DQ 2021 with
  RNAscope, Li JM 2021) describe transit amplifying cells of the corneal
  basal epithelium marked by cell-cycle genes, and Epi-TAC matches them.
  Propose transit amplifying cell of cornea under CL:0009010 and CL:0000575,
  as CL has for gut. Interim CAP edit CL:0000575 stands.
confidence: med
confidence_reason: >-
  several human sources agree on the cell and its markers, with in situ
  location; the lineage is contested and the cells are defined by dividing
  at capture, which reviewers may treat as a state
assumptions: annotation per annotation-check of 2026-12-09; cap tissue field taken as sampling site
next: stop
next_reason: all four steps done; ready for a new-term work item and request draft, for a person to post
term: none; proposed new term transit amplifying cell of cornea (interim CL:0000575 corneal epithelial cell)
class: new-term-needed
data: reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv
versions: Semantic Scholar via Asta MCP and PubMed E-utilities, 2026-12-09
```

## annotation-check (follow-up) — 2026-12-09

**Question:** is Epi-TAC in the basal layer, as the CL #3917 definition says?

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

**Answer:** yes. COL17A1 95%, LAMA3 72%, ITGB4 70%, NTRK2 58%, close to
the basal Epi-PMC and well above the wing-type Epi-TDC (LAMA3 17%).

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  Epi-TAC is basal (COL17A1 95%, LAMA3 72%, ITGB4 70%), which supports the basal location in the CL #3917 definition
confidence: med
confidence_reason: >-
  three basal markers agree with the published basal location (PMID:33388438); snRNA detection only
assumptions: cap tissue field taken as sampling site
next: stop
next_reason: nothing changes for CL #3917 or the CAP edit
term: >-
  none; requested transit amplifying cell of corneal epithelium (CL #3917); interim CL:0000575 corneal epithelial cell
class: new-term-needed
data: >-
  reports/ocular-surface/raw/corneal-annotation-check/3581_muc_basal_panel.csv
versions: >-
  cap-client 0.4.0 (cap expression, 2026-12-09); CAP project 1077 v3.0, datasets 3580 and 3581 (3579 still failed on 2026-12-09, so 3580, which carries the same corneal labels, was used)
```
