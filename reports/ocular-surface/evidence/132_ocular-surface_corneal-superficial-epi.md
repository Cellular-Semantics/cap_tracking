# 132_ocular-surface_corneal-superficial-epi: Corneal_Superficial_Epi

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986056 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000575` corneal epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | MUC16, MACC1, BCAS1, HOPX, SCEL, ADGRF1, LMO7, FAM3D, MUC20, XDH |
| Synonyms | epithelial cell of cornea |
| Rationale | 30.3% K_Epi-Superficial from Sanes dataset; majorclass annotated by PAX6, different from Epi-TDC, low expression of KRT12, high expression of KRT24 |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T005: Already mapped to CL:0000575, the most specific term CL has. Kept as a candidate because it is a distinct superficial population (MUC16, low KRT12, high KRT24) that may need a new term; if not, dismiss after mapping-check. |

## mapping-check — 2026-12-09

**Read as:** corneal superficial epithelial cells, snRNA dataset 3581. Markers MUC16, MACC1, BCAS1, HOPX, SCEL, MUC20; rationale 30.3% K_Epi-Superficial (Sanes), "different from Epi-TDC, low expression of KRT12, high expression of KRT24". Already mapped to CL:0000575.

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
| CL:0000575 | corneal epithelial cell | is current | the finest existing term; nothing finer |
| CL:0000066 | epithelial cell | above current | rejected: broader |
| CL:1000432 | conjunctival epithelial cell | other branch (sibling under CL:0000066) | rejected on the label; but MUC16 and low KRT12 are also conjunctival traits, so the annotation check should test it |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: a limbal basal stem cell, not a corneal cell |

**Why this and not the nearest rival:** no superficial corneal term exists, so CL:0000575 stays; the rival CL:1000432 is rejected only because the label says cornea.

**Against the tracker:** agree with class `new-term-needed`. Two cautions. BCAS1 is in the top markers, and the 023 literature check cites van Zyl 2022 for BCAS1 as a limbal superficial marker. Only 30.3% of cells match the Sanes corneal superficial type. The annotation check should settle cornea vs limbus vs conjunctiva before any request.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  new-term-needed; no superficial corneal epithelial cell term exists; the current CL:0000575 corneal epithelial cell is the best existing term
confidence: med
confidence_reason: >-
  lexical, descendant and semantic searches agree that no layer term exists; but the markers (MUC16, BCAS1, low KRT12) leave the tissue less certain than the label
assumptions: annotation taken at face value (superficial corneal epithelium)
next: annotation-check
next_reason: >-
  a new-term request needs every step; first test whether the cells are corneal, limbal or conjunctival superficial cells (KRT12, KRT3, KRT13, KRT24, BCAS1, MUC16 by tissue)
term: >-
  none; proposed new term superficial corneal epithelial cell (current CL:0000575 corneal epithelial cell stays meanwhile)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding model llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-09

**Question:** are Corneal_Superficial_Epi nuclei (3581, snRNA, 5,330) corneal
superficial cells, or limbal or conjunctival superficial cells (BCAS1 is in
the top markers; KRT12 is low)?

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

**Where the nuclei come from:** 5,078 (95%) from cornea samples (chen_snrna
3,092, sanes_cornea 2,003), 235 from corneo-scleral junction and 17 from
sclera. The scRNA datasets (3578, 3579, 3580) have no matching label.

**3581, % of nuclei:**

| Label | n | KRT12 | KRT3 | KRT24 | BCAS1 | KRT15 | KRT19 | KRT13 | KRT4 | MUC4 | KRT5 | TP63 | KRT14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Corneal_Superficial_Epi** | 5,330 | 63 | 30 | 87 | 94 | 20 | 62 | 11 | 43 | 31 | 41 | 20 | 7 |
| — cornea samples | 5,078 | 65 | 31 | 87 | 94 | 19 | 61 | 10 | 42 | 29 | 41 | 19 | 7 |
| — corneo-scleral junction | 235 | 28 | 6 | 91 | 97 | 44 | 80 | 18 | 70 | 63 | 45 | 47 | 6 |
| Epi-TDC | 50,366 | 96 | 85 | 40 | 33 | 2 | 5 | 2 | 11 | 3 | 93 | 83 | 8 |
| Epi-PMC | 23,875 | 98 | 62 | 20 | 5 | 4 | 5 | 1 | 4 | 1 | 98 | 95 | 33 |
| Limbus_Epi | 1,719 | 97 | 55 | 15 | 38 | 40 | 37 | 18 | 7 | 3 | 100 | 97 | 31 |
| LPC | 3,111 | 26 | 5 | 3 | 12 | 89 | 75 | 38 | 12 | 15 | 85 | 88 | 74 |
| Conj-Epi | 1,958 | 11 | 3 | 4 | 94 | 74 | 100 | 94 | 92 | 93 | 55 | 15 | 3 |

In scRNA (3579), BCAS1 is in 80% of Conj_superficial and 20% of
Corneal_superficial_TDC, but only 14% of Limbus_superficial_TDC_like.
RARRES1 and ENTPD1 are at 0 to 4% in every corneal and limbal label there,
so they would not have separated these groups.

**What the cells are:**
- **Corneal, not limbal.** 95% come from cornea samples, and KRT15 (20%) is
  far below LPC (89%) and the limbus-sample Limbus_Epi nuclei (58%). BCAS1
  does not point to limbus here: in this atlas it is high in conjunctival and
  corneal superficial cells and low in limbal ones.
- **Not conjunctival.** KRT13 is in 11%, against 94% in Conj-Epi; MUC4 31%
  against 93%.
- **A distinct outer layer.** Against Epi-TDC: KRT24 87% vs 40%, BCAS1 94% vs
  33%, and lower KRT12 (63% vs 96%), KRT3 (30% vs 85%), KRT5 (41% vs 93%)
  and TP63 (20% vs 83%). Losing the basal-type genes KRT5 and TP63 and
  gaining KRT24 fits the outermost, desquamating squamous cells. This is the
  authors' own reading ("different from Epi-TDC, low KRT12, high KRT24").
- **Unexplained:** KRT19 in 62% (Epi-TDC 5%) and KRT4 in 43%, both higher
  than in any other corneal label. These could be a conjunctival or
  peripheral-cornea contribution, or part of the superficial program.
  MUC16, the usual apical marker of the surface, was not checked.

**Effect on the mapping:** the label holds. These are superficial corneal
epithelial cells, distinct from Epi-TDC. CL:0000575 stays as the current
term, and a superficial corneal epithelial cell term would fit. The
mapping-check's concern that the cells might be limbal or conjunctival is
not borne out.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  as labelled; 95% of nuclei come from cornea samples and they are not limbal (KRT15 20%) or conjunctival (KRT13 11%); a distinct KRT24+ BCAS1+ KRT12-low outer corneal layer, set apart from Epi-TDC
confidence: med
confidence_reason: >-
  sample origin and several markers agree; snRNA only, with no scRNA counterpart; KRT19 62% and KRT4 43% are unexplained, and MUC16 was not checked
assumptions: >-
  cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: literature-check
next_reason: >-
  a new-term request needs every step; find published markers for superficial corneal epithelial cells (KRT24, MUC16, BCAS1) and whether KRT19 is expected there
term: >-
  none; proposed new term superficial corneal epithelial cell (current CL:0000575 corneal epithelial cell stays meanwhile)
class: new-term-needed
data: >-
  reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv; reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel2.csv; reports/ocular-surface/raw/limbal-annotation-check/3579_panel.csv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, datasets 3578, 3579, 3581
```

## literature-check — 2026-12-09

**Question:** do published human studies describe a superficial corneal
epithelial cell with the profile the annotation check found (KRT24 and BCAS1
high, KRT12 and KRT3 lower than the layers beneath, KRT5 and TP63 low)? Do
they explain the KRT4 (43%) and KRT19 (62%) seen in these nuclei? And is
the cell described clearly enough for a new CL term?

**Sources.** Semantic Scholar snippet search (Asta MCP). I read every passage
quoted below myself and confirmed each PMID and DOI in PubMed.

| Claim | Source | What it says |
|---|---|---|
| The "Sanes" reference in the rationale defines a corneal superficial cell type, with these markers | van Zyl et al. 2022, PNAS, PMID:35858321, doi:10.1073/pnas.2200914119 | Corneal epithelium splits into basal, transit amplifying, wing and superficial cells. "The superficial-most squamous epithelial cells were characterized by the expression of multiple keratins (KRT4, KRT24, KRT78) and mucins (MUC4, MUC16, MUC21, MUC22), as well as BCAS1". "BCAS1 expression was limited to the superficial epithelial layer in the cornea". "MUC16 was the predominant mucin expressed by superficial corneal cells, whereas MUC4 was the predominant mucin expressed by the limbal and conjunctival counterparts". "superficial cells of all three regions expressed KRT4 and BCAS1". Wing cells have "higher levels of KRT3". This is the atlas behind the label's "30.3% K_Epi-Superficial". |
| KRT24 marks the outermost corneal layer in situ, and not the limbus | Ligocki et al. 2021, Sci Rep, PMID:34381080, doi:10.1038/s41598-021-94933-8 | RNAscope: KRT24 is "expressed within the superficial-most epithelial layers", with "a few positive cells in the superficial layer of the peripheral cornea, but no staining in the limbus". |
| K24 protein is a corneal epithelial keratin | Ehrlich et al. 2019, Sci Rep, PMID:31358806, doi:10.1038/s41598-019-47422-y | RT-PCR, western blot and immunofluorescence: "K24 is highly expressed in the epithelium of the cornea whereas its expression levels are significantly lower in other stratified epithelia". |
| An independent human atlas finds the same superficial cell, in both scRNA and snRNA | Zhao et al. 2025, IOVS, PMID:41060151, doi:10.1167/iovs.66.13.11 | Central corneal epithelium splits into "corneal superficial cells (CSfC, KRT24+, MUC16+, and MUC4+), corneal suprabasal cells ... and corneal basal cells". KRT24 and MUC16 were higher in snRNA-seq than in scRNA-seq. |
| KRT19 reaches into the peripheral cornea, but rarely the centre | Ramírez-Miranda et al. 2011, Mol Vis, PMID:21738394 | Immunostaining: "K19 was observed in all layers of the epithelium in the limbus, and the expression extended to the mid-peripheral cornea, although the intensity ... toward the center of the cornea decreased. Only occasionally, the central corneal epithelial cells expressed K19." K13, not K19, is the specific conjunctival marker. |

**Our data against the literature** (3581, percentage of nuclei, from the
annotation check): KRT24 87% and BCAS1 94%, against 40% and 33% in Epi-TDC.
KRT3 30% against 85%; KRT5 41% against 93%. KRT4 43%, KRT13 11%, MUC4 31%.
- **KRT24, BCAS1 and KRT4** match van Zyl's superficial-most corneal cells.
  KRT4 is a superficial marker in all three regions, so it doesn't point to
  conjunctiva; KRT13 (11%) and the cornea-sample origin (95%) rule that out.
- **Lower KRT3** fits: van Zyl puts KRT3's peak in the wing cells, below.
- **Lower KRT5 and TP63** fit cells further from the basal layer.
- **KRT19 (62%)** is not explained by a central-cornea superficial cell.
  Ramírez-Miranda finds K19 in peripheral corneal epithelium, so these
  nuclei probably include peripheral cornea. The snRNA rationale does not
  say where on the cornea the samples were taken.
- **MUC4 (31%)** is the limbal and conjunctival superficial mucin in van
  Zyl. With KRT19, it suggests some limbus-adjacent cells. MUC16, the
  corneal one, was not measured (CAP's expression endpoint failed on
  2026-12-09).

**Conclusion.** The literature supports a distinct superficial corneal
epithelial cell. Two independent human single-cell atlases describe it, one
of them the authors' own reference, with in situ support for KRT24. CL has
no term for it (mapping-check). That justifies a new-term request, for
example "superficial corneal epithelial cell" (synonym "corneal superficial
squamous cell"):

- parent: CL:0000575 corneal epithelial cell
- located in: UBERON:0001772 corneal epithelium (Uberon has no term for
  its superficial layer)
- definition along the lines of: a corneal epithelial cell of the outermost
  layers of the corneal epithelium, facing the tear film; flattened, and
  expressing KRT24, BCAS1 and the membrane mucin MUC16, with less KRT3 than
  the wing cells below (PMID:35858321, PMID:34381080, PMID:41060151)

The request should name two open points. First, 132 is snRNA only and its
KRT19 and MUC4 suggest some peripheral or limbus-adjacent nuclei. Second, it
would be the third corneal-surface request, beside CL #3908 and #3909, and
should link to them. 128 Corneal_superficial_TDC is not a clean example:
its KRT24 (51%) and BCAS1 (20%) suggest it mixes wing and superficial cells.

Until a term exists, the current CL:0000575 corneal epithelial cell stays.

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  new-term-needed; two human single-cell atlases (van Zyl 2022, Zhao 2025)
  and in situ data (Ligocki 2021) define a superficial corneal epithelial
  cell (KRT24+ BCAS1+ MUC16+ KRT4+, less KRT3), and Corneal_Superficial_Epi
  matches it. Keep CL:0000575 meanwhile.
confidence: med
confidence_reason: >-
  peer-reviewed human sources agree on the markers and one is the authors'
  own reference; our match uses snRNA detection rates only, MUC16 was not
  measured, and KRT19 and MUC4 point to some peripheral or limbus-adjacent
  nuclei
assumptions: annotation per annotation-check of 2026-12-09; cap tissue field taken as sampling site
next: stop
next_reason: >-
  all four steps done; ready for a new-term request draft (parent
  CL:0000575, part of UBERON:0001772) for a person to post
term: none; proposed new term superficial corneal epithelial cell (current CL:0000575 corneal epithelial cell stays meanwhile)
class: new-term-needed
data: >-
  reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv; reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel2.csv
versions: Semantic Scholar via Asta MCP and PubMed E-utilities, 2026-12-09; cap-client 0.4.0 panels from 2026-12-08
```

## annotation-check (follow-up) — 2026-12-09

**Question:** MUC16, the corneal superficial mucin, could not be checked
earlier. Is it there?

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

**Answer:** yes. MUC16 100% and MUC20 89%, with MUC4 (the limbal and
conjunctival superficial mucin in van Zyl) at 31% against 93% in Conj-Epi.
Basal markers are low (COL17A1 17%, LAMA3 6%). This closes the open point
in the CL #3914 request; KRT19 (62%) remains the one unexplained marker.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  MUC16 100% (Conj-Epi 54%), MUC4 31% (Conj-Epi 93%), basal markers under 20%: confirms the corneal superficial reading behind CL #3914
confidence: med
confidence_reason: >-
  the missing marker now agrees with the others; snRNA detection only, KRT19 62% still unexplained
assumptions: >-
  cap tissue field taken as sampling site; van Zyl marker definitions apply to this atlas
next: stop
next_reason: nothing changes; could be added to CL #3914 as a comment
term: >-
  none; requested corneal superficial epithelial cell (CL #3914); current CL:0000575 corneal epithelial cell
class: new-term-needed
data: >-
  reports/ocular-surface/raw/corneal-annotation-check/3581_muc_basal_panel.csv
versions: >-
  cap-client 0.4.0 (cap expression, 2026-12-09); CAP project 1077 v3.0, datasets 3580 and 3581 (3579 still failed on 2026-12-09, so 3580, which carries the same corneal labels, was used)
```
