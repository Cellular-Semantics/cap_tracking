# 023_ocular-surface_limbus-epi: Limbus_Epi

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986066 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:4033093` limbal epithelium; limbal epithelial stem cell of cornea (KRT15-high one) |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | KAZN, EGFR, FOXP2, MEIS1, CSRP2, L3MBTL4, ARHGEF3, KRT5, SH3RF1, RASAL2 |
| Synonyms | epitheliocyte |
| Rationale | 16.6% Conj_Epi-Wing+73.9% Limbal_Epi-Wing from Sanes datasets; majorclass annotated by PAX6 |

## mapping-check — 2026-12-08

**Read as:** epithelial cells of the corneoscleral limbus, mostly the
suprabasal (wing) layer. "Limbus_Epi" is expanded to "limbal epithelial cell";
the wing reading comes from the rationale (73.9% match to Limbal_Epi-Wing and
16.6% to Conj_Epi-Wing in the Sanes reference). Markers (KAZN, EGFR, FOXP2,
MEIS1, CSRP2, KRT5) are general stratified-epithelial ones; KRT15, the
limbal basal marker, is absent. The basal stem/progenitor cells of the same
dataset (3581) are labelled separately as LPC (row 024).

**Searches:** `exact` and `stemmed` lexical probes in CL for "limbal
epithelial cell", "epithelial cell of limbus", "corneal limbus epithelial
cell", "ocular surface epithelial cell" and "limbal suprabasal cell": the only
hit is CL:4033093 (stemmed). Semantic search (OLS4,
llama-embed-nemotron-8b_pca512 and harrier-oss-v1-27b_pca512) on the biology
(stratified squamous epithelium of the corneoscleral limbus, suprabasal,
KRT5+ PAX6+): CL:4033093, CL:0000575, CL:1000432 and unrelated oesophageal
and anal terms. Uberon has UBERON:0006761 corneo-scleral junction but no
limbal epithelium term, so no "epithelial cell of X" term can exist yet.
Shortlist confirmed in one `oq term` call. OLS4 serves CL 2026-11-13,
Ubergraph 2026-06-08; `subsumed_by` below is from Ubergraph.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | true but uninformative |
| CL:0000240 | stratified squamous epithelial cell | under current | **chosen as best existing term**: its definition (stratified, basal layer on basement membrane, flattened apical cells) fits the limbal epithelium; says nothing about the limbus |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (under epithelial fate stem cell, not under epithelial cell, in both OLS4 and Ubergraph) | rejected: defined as basal-layer stem cells; this label is mainly suprabasal wing cells, and the stem cells are the separate LPC label |
| CL:0000575 | corneal epithelial cell | under current | rejected: the limbus is the corneoscleral junction, not the cornea, and 16.6% of the cells match conjunctival wing cells |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: the conjunctival match is a minority |
| CL:0000076 | squamous epithelial cell | under current, above CL:0000240 | rejected: less specific than CL:0000240 |

**Why this and not the nearest rival:** CL:0000240 is the most specific
existing term that is true of limbal wing cells. CL:4033093 is more
specific, but it names the basal stem cells, not this population.

**Against the tracker:** I agree with class `under-specific`, but not with
proposal `CL:4033093`. That proposal was copied from the spreadsheet by the
2026-12-03 migration. The spreadsheet's note ("limbal epithelium; limbal
epithelial stem cell of cornea (KRT15-high one)") pointed at the stem-cell
term for the KRT15-high cluster only, not for this label. CL:0000240 would be
an honest interim CAP edit. What the label really needs is a new term, a
limbal epithelial cell, or per-layer terms in the corneal and limbal grid
(see the 022 new-term items and work items 134 to 136). That needs every
step, so the next step is an annotation check.

```verdict
step: mapping-check
date: 2026-12-08
verdict: >-
  under-specific; CL:0000240 stratified squamous epithelial cell sits under
  the current CL:0000066 epithelial cell and is the best existing term.
  The tracker's CL:4033093 is rejected (basal stem cells, other branch).
  A limbal epithelial cell term is needed for a real fix.
confidence: med
confidence_reason: >-
  lexical, two semantic models and the Uberon check agree that CL has no
  limbal epithelial term; the stratified squamous reading of the limbus
  is from standard histology, not from this row's data
assumptions: annotation taken at face value (wing layer per the Sanes match)
next: annotation-check
next_reason: >-
  a new-term request needs every step, and the label mixes limbal (73.9%)
  and conjunctival (16.6%) wing cells, so check what the cells are first
term: CL:0000240 stratified squamous epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding models llama-embed-nemotron-8b_pca512, harrier-oss-v1-27b_pca512
```

## annotation-check — 2026-12-08

**Question:** is Limbus_Epi (dataset 3581, snRNA, 1,719 nuclei) the limbal
wing-layer epithelium that the mapping-check assumed? And does it hold any
basal stem cells (the tracker's old CL:4033093) or conjunctival cells (the
16.6% Conj_Epi-Wing match in the rationale)?

**Done:** `cap-current-dataset` on 3581 (current, project 1077 v3.0). CAP
expression for 15 markers across every label of 3581, by `author_cell_type`
and cross-tabulated by `tissue` and `study` (`cap expression`, cap-client
0.4.0). Values are the percentage of nuclei with any detection. I ran no
separate DE against siblings; CAP's own markers for the label (in the header)
are DE against all other labels.

**Where the nuclei come from (obs):** 1,176 (68%) are from corneo-scleral
junction samples (sanes_csw_GSE199013) and 543 (32%) from cornea samples
(chen_snrna 519, sanes_cornea 24).

**Marker detection, % of nuclei** (epithelial labels of 3581):

| Label | n | KRT15 | KRT14 | KRT19 | TP63 | MKI67 | KRT12 | KRT3 | KRT13 | KRT4 | MUC4 | PAX6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Limbus_Epi** | 1,719 | 40 | 31 | 37 | 97 | 0 | 97 | 55 | 18 | 7 | 3 | 99 |
| Limbus_Epi, limbus samples | 1,176 | 58 | 29 | 52 | 98 | 0 | 97 | 42 | 21 | 8 | 3 | 100 |
| Limbus_Epi, cornea samples | 543 | 1 | 36 | 4 | 95 | 0 | 98 | 82 | 12 | 6 | 3 | 96 |
| LPC | 3,111 | 89 | 74 | 75 | 88 | 0 | 26 | 5 | 38 | 12 | 15 | 88 |
| Epi-TAC | 1,770 | 3 | 40 | 3 | 86 | 40 | 96 | 63 | 1 | 3 | 1 | 91 |
| Epi-PMC | 23,875 | 4 | 33 | 5 | 95 | 0 | 98 | 62 | 1 | 4 | 1 | 94 |
| Epi-TDC | 50,366 | 2 | 8 | 5 | 83 | 0 | 96 | 85 | 2 | 11 | 3 | 96 |
| Conj-Epi | 1,958 | 74 | 3 | 100 | 15 | 0 | 11 | 3 | 94 | 92 | 93 | 98 |

**What the cells are:**
- **Corneal-lineage epithelium, not conjunctival.** KRT12 is in 97% of
  nuclei, as in the corneal labels; conjunctival markers are low (KRT13 18%,
  KRT4 7%, MUC4 3%, against 92 to 94% in Conj-Epi). The 16.6% conjunctival
  match in the rationale is not borne out.
- **Not stem or progenitor cells.** KRT15 (40%) and KRT14 (31%) are about
  half their LPC levels, and KRT12 is high (LPC 26%), so these are
  differentiating cells. No proliferation either (MKI67 0%; Epi-TAC 40%).
  CL:4033093 does not fit.
- **A mixed label.** The two-thirds from limbus samples are intermediate
  between LPC and corneal cells (KRT15 58%, KRT19 52%, KRT3 42%), which fits
  limbal suprabasal epithelium. The third from cornea samples is
  indistinguishable from corneal post-mitotic cells (KRT15 1%, KRT19 4%,
  KRT3 82%; compare Epi-PMC). Those nuclei are probably corneal cells that
  clustered with the limbal ones, or peripheral cornea next to the limbus.

**Effect on the mapping:** the mapping-check's reading holds for the
majority: limbal, suprabasal, corneal-committed, non-proliferating.
CL:0000240 stratified squamous epithelial cell is true of every nucleus.
CL:0000575 corneal epithelial cell would fit the cornea-sample third but not
the limbal majority. A new term for a limbal (suprabasal) epithelial cell
fits the majority, and the KRT15+/KRT19+/KRT12+ profile is a usable
definition. The cornea-sample third is worth raising with the authors.

```verdict
step: annotation-check
date: 2026-12-08
verdict: >-
  mostly as labelled; 68% of nuclei are limbal suprabasal epithelium
  (KRT12+, KRT15/KRT19 intermediate, MKI67-), not stem cells and not
  conjunctival; 32% from cornea samples look like corneal post-mitotic
  cells. CL:0000240 stands as the interim term; a limbal epithelial cell
  term is needed.
confidence: med
confidence_reason: >-
  clear marker contrasts against LPC, Epi-PMC and Conj-Epi in the same
  dataset; but single-nucleus data, detection-only percentages, no DE
  against siblings, and no reference for the limbal profile yet
assumptions: cap tissue field taken as the sampling site; KRT12, KRT15, KRT19, KRT13 and KRT4 taken as standard lineage markers (to be cited in literature-check)
next: literature-check
next_reason: a new-term request needs every step; cite the limbal suprabasal marker profile and the stage model
term: CL:0000240 stratified squamous epithelial cell
class: under-specific
data: reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel.csv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, dataset 3581
```

## literature-check — 2026-12-08

**Question:** do published studies support the annotation-check's reading of
Limbus_Epi as limbal suprabasal (wing) epithelium, defined by KRT15 and KRT12
together and distinct from limbal basal stem cells, corneal cells and
conjunctival cells? And do they describe that cell clearly enough for a new
CL term?

**Sources.** I started from the curator's Asta report ("Corneal Epithelium
Cell States", 2026-12-03, raw folder) and checked each paper below in
Semantic Scholar. I read the cited passages myself; none is taken from the
Asta summary.

| Claim | Source | What it says |
|---|---|---|
| The "Sanes" reference in the rationale is the van Zyl atlas | van Zyl et al. 2022, PNAS, doi:10.1073/pnas.2200914119 | Single-nucleus atlas of the human anterior segment from the Sanes lab, with the corneoscleral wedge (CSW) processed separately. This matches the study tag `sanes_csw_GSE199013` in 3581. I did not read the GEO accession in the paper. |
| Limbal wing cells are a distinct, defined population | van Zyl et al. 2022 | Three limbal epithelial clusters (basal, wing, superficial). "Limbal basal cells were KRT15+KRT12−GJB6−, whereas limbal wing cells were KRT15+KRT12+GJB6+", validated by in situ hybridisation. Limbal wing cells are "more transcriptionally similar to their corneal counterparts". IGFBP3 marks conjunctival epithelium. |
| The limbus is the transition zone where corneal and conjunctival epithelia meet; limbal stem cells sit in its basal layer | van Zyl et al. 2022; Schermer et al. 1986, J Cell Biol, doi:10.1083/jcb.103.1.49 | Schermer (rabbit): the corneal 64K keratin (K3, antibody AE5) stains limbal epithelium only suprabasally but central cornea in every layer. Limbal basal cells are less differentiated, which places the stem cells in the limbal basal layer. |
| Suprabasal limbal cells are KRT12+ corneal-type cells, apart from KRT13+ conjunctival cells; KRT15 reaches some limbal suprabasal cells | Sasamoto et al. 2026, Research Square preprint, doi:10.21203/rs.3.rs-9948733/v1 | Spatial and CITE-seq: "KRT12-positive suprabasal corneal/limbal epithelium" against "KRT13-positive suprabasal conjunctival epithelium". "KRT15 expression was confined to basal epithelial cells of conjunctiva and limbus, with additional labeling in a subset of limbal suprabasal cells". Not peer reviewed. |
| KRT15 and KRT14 are higher in limbal than central corneal epithelium | Nieto-Miguel et al. 2011, Mol Vis 17:2102, PMID 21850186 | qPCR: KRT15 29.5-fold and KRT14 5.6-fold higher in limbal than corneal epithelium. |
| The stage model behind the atlas labels (LSC, LPC, TAC, PMC, TDC) | Li DQ et al. 2021, Ocul Surf 20:20, doi:10.1016/j.jtos.2020.12.004 | The "Chen" reference of the atlas. Defines the trajectory of limbal basal epithelium. It is about basal cells and does not describe limbal wing cells. |

**Our data against the literature** (3581, percentage of nuclei from limbus
samples, n = 1,176; second panel in the raw folder): KRT15 58%, KRT12 97%,
GJB6 68%, IGFBP3 7%. LPC, the limbal basal stem and progenitor label in the
same dataset, has GJB6 8% and KRT12 26%. This is van Zyl's limbal wing
profile (KRT15+ KRT12+ GJB6+), and not their limbal basal one (KRT12−
GJB6−). The low IGFBP3 and KRT13 rule out conjunctival wing cells.

**Conclusion.** The literature supports a distinct limbal wing epithelial
cell. It has a published marker definition (KRT15+ KRT12+ GJB6+) from a human
atlas, and that atlas is the one the authors used as their reference. CL has
no term for it (mapping-check). That justifies a new-term request, for
example "limbal wing epithelial cell" (synonym "suprabasal limbal epithelial
cell"):

- parent: CL:0000240 stratified squamous epithelial cell
- located in: UBERON:0006761 corneo-scleral junction
- definition along the lines of: a suprabasal epithelial cell of the
  corneal limbus, KRT15+ KRT12+ GJB6+, derived from limbal basal progenitors

The name and parentage are for the curator and CL editors to settle. The
request should list two things as open: the cornea-sample third of the label,
which looks like corneal post-mitotic cells, and the fact that the Sasamoto
paper is a preprint.

Until a term exists, the CAP edit is CL:0000240. The tracker's CL:4033093 is
wrong for this label: it is defined as basal stem cells, which are KRT12−
in van Zyl and which this atlas labels separately as LPC.

```verdict
step: literature-check
date: 2026-12-08
verdict: >-
  new-term-needed; published human data define a limbal wing epithelial cell
  (KRT15+ KRT12+ GJB6+, van Zyl et al. 2022), and Limbus_Epi's limbus-sample
  nuclei match it. Interim CAP edit CL:0000240; CL:4033093 rejected.
confidence: med
confidence_reason: >-
  one peer-reviewed human atlas gives the marker definition, and two others
  support it, one of them a rabbit study; our match uses detection rates only,
  and a third of the label's nuclei come from cornea samples
assumptions: annotation per annotation-check of 2026-12-08; cap tissue field taken as sampling site
next: stop
next_reason: >-
  all four steps done; ready for a new-term request draft and an interim CAP
  edit, both for a person to post
term: none; proposed new term limbal wing epithelial cell (interim CL:0000240 stratified squamous epithelial cell)
class: new-term-needed
data: reports/ocular-surface/raw/023_ocular-surface_limbus-epi/3581_expression_panel2.csv
versions: cap-client 0.4.0 (cap expression); Semantic Scholar via Asta MCP, 2026-12-08
```
