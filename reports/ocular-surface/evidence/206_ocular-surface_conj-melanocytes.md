# 206_ocular-surface_conj-melanocytes: Conj_Melanocytes

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986072 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000148` melanocyte |
| Tracker's proposed mapping | `CL:0019057` conjunctival melanocyte |
| Tracker class | under-specific |
| Action route | blocked |
| Markers | TRPM1, FMN1, DCT, SOX5, PLXNC1, MYO5A, NAV3, TYR, BCL2, GCNT2 |
| Canonical markers | MLANA, TYR, LEF1, KIT, PLPPR4 |
| Synonyms | melanophore |
| Rationale | 98.3% Conj_Melanocyte from Sanes datasets; majorclass annotated by MLANA, celltype annotated by LEF1, KIT, PLPPR4 |
| Tracker evidence | triage signals: label name; expression; literature |
| Tracker notes | reports/triage/2026-12-09_ocular-surface-conj-melanocytes.candidates.tsv T001: Conjunctival (basal epithelial) melanocytes per van Zyl et al. 2022 (PMID:35858321), who placed this cluster by histology among the basal cells of the conjunctival epithelium (LEF1, PLPPR4, KIT). In 3581 vs Uveal_Melanocytes: KIT 83% vs 17%, LEF1 75% vs 6%, TFAP2B 63% vs 5%; ERBB4/NRG3/MET 4-6% vs 76-83%. CL:0019057 conjunctival melanocyte exists on CL master (PR #3881) but is not yet released; wait for the release, then one CAP refine. Interim CL:0002484 epithelial melanocyte would also fit. May include some limbal epithelial melanocytes (also KIT+). |

## triage — 2026-12-09

From the coverage sweep (judged 2026-12-08: need_new_term, type, "No
conjunctival melanocyte term"). Datasets 3578, 3580 and 3581 are the
current published copies (cap-current-dataset). CAP feedback: none on this
label or on its sibling Uveal_Melanocytes. In 3581 the authors split
melanocytes into Conj_Melanocytes (1,677) and Uveal_Melanocytes (334), both
mapped to melanocyte; 3578 and 3580 have one Melanocytes label each.

```verdict
step: triage
date: 2026-12-09
verdict: >-
  mapped to plain melanocyte; the name gives a location (conjunctiva) the term
  lacks; links current; no feedback
confidence: high
confidence_reason: CAP's version check and feedback read both succeeded
assumptions: none
next: mapping-check
next_reason: test whether CL has a conjunctival melanocyte term before any new-term request
data: reports/ocular-surface/raw/206_ocular-surface_conj-melanocytes/feedback_3581_2026-12-09.json
versions: cap-current-dataset skill; cap-client 0.4.0 (cap feedback, cap labelsets)
```

## mapping-check — 2026-12-09

OLS4 (released CL) has no conjunctival melanocyte. CL master
(`src/ontology/cl-edit.owl`, read 2026-12-09) does: CL:0019057
*conjunctival melanocyte*, "A melanocyte located in the basal layer of the
conjunctival epithelium" (ref. PMID:26556007), defined as melanocyte and
part of `UBERON:0006763` epithelium of conjunctiva. It came with the
melanocyte terms of CL PR obophenotype/cell-ontology#3881 (merged
2026-12-02), the same batch as item 015's choroidal melanocyte. It is not
yet in a CL release, so this result is provisional.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0019057 | conjunctival melanocyte | under current (via epithelial melanocyte, by its definition) | chosen; unreleased |
| CL:0002484 | epithelial melanocyte | under current; melanocyte part of an epithelium | correct, broader; usable now |
| CL:0019053 | ocular melanocyte | under current; part of eyeball | rejected: the conjunctiva is not part of the eyeball in this sense |
| CL:4030000 | uveal melanocyte | under current | rejected: this is the sibling label's cell |
| CL:0000148 | melanocyte | is current | correct but broad |

No new-term request is needed: the term exists.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  under-specific; CL:0019057 conjunctival melanocyte (CL master, unreleased)
  fits the label taken at face value; CL:0002484 epithelial melanocyte is the
  released term above it; no new term needed
confidence: med
confidence_reason: the exact term exists but is not released and could still change
assumptions: annotation taken at face value
next: annotation-check
next_reason: confirm the cells are conjunctival epithelial melanocytes, not uveal or mixed
term: CL:0019057 conjunctival melanocyte
class: under-specific
data: none (ontology queries only)
versions: OLS4 MCP (CL release); CL master cl-edit.owl via cap_tracking.verify (2026-12-09)
```

## annotation-check — 2026-12-09

**Data.** 3581 (snRNA) only, the one dataset with the split. Full obs read
with h5ad-obs; CAP DE (`cap degs`, on-demand) against all other cells and
against Uveal_Melanocytes in both directions; `cap expression` for a
marker panel.

**Melanocytes, not a mix.** Against all other cells the top genes by score
are FMN1, TRPM1, MYO5A, DCT, SOX5, TYR, BCL2, MITF, PAX3, EDNRB. PTPRC is
detected in 1% of cells.

**Distinct from the uveal melanocytes** (% of cells expressing):

| Gene | Conj_Melanocytes (1,677) | Uveal_Melanocytes (334) |
|---|---|---|
| TYR / MITF / PMEL / MLANA | 94 / 94 / 81 / 77 | 92 / 81 / 92 / 75 |
| DCT | 97 | 73 |
| KIT | 83 | 17 |
| LEF1 | 75 | 6 |
| PLPPR4 | 77 | 5 |
| TFAP2B | 63 | 5 |
| ERBB4 | 5 | 76 |
| NRG3 | 6 | 81 |
| MET | 6 | 83 |
| PDGFD | 4 | 78 |
| ABCB5 | 32 | 88 |
| KRT5 / KRT14 / KRT13 | 18 / 9 / 14 | 8 / 2 / 18 |

DE Conj vs Uveal (by score): CYTH3, INPP4B, ITPR2, GCNT2, HPSE2, KIT,
PLPPR4, LEF1. Uveal vs Conj (by score): MET, STK32A, ABCB5, NRG3, KCNQ5,
PDGFD, ERBB4. These match the authors' markers (LEF1, PLPPR4, KIT against
ERBB4, NRG3, MET).

**Where the cells come from.** 1,547 of 1,677 (92%) are from the Sanes
corneoscleral wedge study (sanes_csw_GSE199013), tissue
"corneo-scleral junction"; 130 from chen_snrna (65 cornea, 65 sclera). The
obs has no conjunctiva tissue value: the conjunctiva comes with the wedge
dissection. Four Sanes donors give 1,547 cells (Hu0220 710). 1,492 cells
are Conj_Melanocyte in the authors' public_label.

**Reading.** An epithelial-type melanocyte population (KIT, LEF1, TFAP2B,
DCT) distinct from uveal melanocytes. Location cannot be read from obs; it
rests on the source paper's histology (literature-check). Basal
epithelial melanocytes of the limbus would land in the same wedge samples
and cannot be separated here.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  as labelled; true melanocytes with an epithelial-type profile (KIT, LEF1,
  TFAP2B) clearly distinct from uveal melanocytes (ERBB4, NRG3, MET); location
  not in obs, from corneoscleral wedge samples
confidence: med
confidence_reason: the expression split is clean, but conjunctival location rests on the source paper
assumptions: obs tissue "corneo-scleral junction" covers the wedge dissection including bulbar conjunctiva
next: literature-check
next_reason: confirm the conjunctival location and whether limbal melanocytes could be included
term: CL:0019057 conjunctival melanocyte
class: under-specific
data: >-
  reports/ocular-surface/raw/206_ocular-surface_conj-melanocytes/obs_3581_full.parquet,
  reports/ocular-surface/raw/206_ocular-surface_conj-melanocytes/de_3581_Conj_vs_Uveal.csv,
  reports/ocular-surface/raw/206_ocular-surface_conj-melanocytes/de_3581_Uveal_vs_Conj.csv,
  reports/ocular-surface/raw/206_ocular-surface_conj-melanocytes/de_3581_Conj_vs_rest.csv,
  reports/ocular-surface/raw/206_ocular-surface_conj-melanocytes/expr_3581_melanocytes.csv
versions: cap-client 0.4.0 (cap degs on-demand, cap expression); h5ad-obs 0.3.1
```

## literature-check — 2026-12-09

**Question:** where are these cells in the tissue, does CL:0019057 describe
them, and could limbal melanocytes be part of the cluster?

**Sources.** Semantic Scholar snippet search (Asta MCP). I read every
passage below; identifiers confirmed through Semantic Scholar's records
(PMID and DOI). Passages, not full texts, were read.

| Claim | Source | What it says |
|---|---|---|
| The source atlas placed this cluster in the basal conjunctival epithelium by histology | van Zyl et al. 2022, PNAS, PMID:35858321, doi:10.1073/pnas.2200914119 | "Histology supported the presence of two distinct cell types, which we annotate as uveal and conjunctival, corresponding to their locations ... the conjunctival type, derived exclusively from the CSW, represented melanocytes nestled among the basal epithelial cells of the conjunctiva and selectively expressed LEF1, PLPPR4, and KIT." |
| The uveal type is a different cell, shared with iris and ciliary body | van Zyl et al. 2022 | "melanocytes derived from the iris and CB coclustered with the uveal melanocytes (MET+) identified in the CSW, and these cells remained distinct from the conjunctival melanocytes (KIT+ and LEF1+)". |
| Normal conjunctiva has resident melanocytes in the basal epithelium | Bresler et al. 2021, Arch Pathol Lab Med, PMID:34424954, doi:10.5858/arpa.2021-0006-RA | "Like the skin, there are normal resident melanocytes along the basal layer of the conjunctival epithelium ... approximately 5 to 15 basal epithelial cells are present for every 1 melanocyte." |
| CL's own reference for the term | PMID:26556007, Am J Ophthalmol 2016, doi:10.1016/j.ajo.2015.11.003, "Conjunctival Primary Acquired Melanosis: Is It Time for a New Terminology?" | Title and record only checked; a clinical paper on a pigmented lesion of conjunctival melanocytes. |
| The limbal epithelium also has basal melanocytes | Dziasko et al. 2014, PLoS One, PMID:24714106, doi:10.1371/journal.pone.0094283; Polisetti et al. 2021, Ocul Surf, PMID:34425298, doi:10.1016/j.jtos.2021.08.006 | Dziasko: MelanA+ melanocytes "within the epithelial basal layer of the limbal crypts where LESCs are concentrated". Polisetti (title read): melanocytes as niche cells of limbal epithelial stem cells. |
| Limbal epithelial melanocytes are KIT+ too | Li S et al. 2022, Int J Mol Sci, PMID:35409129, doi:10.3390/ijms23073756 | Cultured limbal epithelial and stromal melanocytes "were positive for Melan-A (MART-1), CD117/c-Kit, ... MiTF ... and Sox10". |
| Limbal basal single-cell data contain melanocytes | Li DQ et al. 2021, Ocul Surf, PMID:33388438, doi:10.1016/j.jtos.2020.12.004 | "C9/C11 as melanocyte" in limbal basal epithelium (TYR, TYRP1, MLANA). |

**Our data against the literature.** The KIT+ LEF1+ PLPPR4+ cluster in
3581 is van Zyl's conjunctival type (92% of its cells come from their
wedge study, and 1,492 carry their Conj_Melanocyte label). Their
histology puts it in the basal conjunctival epithelium, which is CL:0019057's
definition. KIT does not separate conjunctival from limbal epithelial
melanocytes (Li S 2022), and the wedge includes limbus, so some limbal
epithelial melanocytes are probably in the cluster.

**Conclusion.** CL:0019057 conjunctival melanocyte is the right term; no
new-term request. Open points:
- **Limbal melanocytes.** Probably a minority in the cluster; not separable
  here. CL has no limbal melanocyte term; a request would need a dataset
  with a separate limbal melanocyte population.
- **CL:0019057's evidence.** Its one reference is clinical. van Zyl 2022
  and the markers (KIT, LEF1, PLPPR4 vs uveal ERBB4, NRG3, MET) could be
  offered to CL as additions (an add-cl-change issue, if wanted).

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  under-specific; the source atlas placed this cluster in the basal
  conjunctival epithelium by histology, matching CL:0019057 conjunctival
  melanocyte; some limbal epithelial melanocytes may be included; no new term
confidence: med
confidence_reason: >-
  direct histology in the source paper; limbal melanocytes are KIT+ too and
  cannot be ruled out; the term is not yet released
assumptions: Conj_Melanocytes in 3581 is van Zyl's conjunctival melanocyte cluster
next: stop
next_reason: >-
  blocked until CL:0019057 is in a CL release and OLS4; then set the route
  back to cap_comment and file one CAP refine
term: CL:0019057 conjunctival melanocyte
class: under-specific
data: >-
  none (literature search: Semantic Scholar via Asta)
versions: Asta Semantic Scholar MCP, 2026-12-09
```
