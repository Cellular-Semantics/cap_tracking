# 500_ocular-surface_uveal-melanocytes: Uveal_Melanocytes

Evidence dossier, started 2026-12-16 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3581 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3581/label/986081 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000148` melanocyte |
| Tracker's proposed mapping | `CL:4030000` uveal melanocyte |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | MIR99AHG, CASC15, DYNC1I1, RBMS3, TTC28, ADAMTSL3, PTPRG, BMP5, BICC1, EYA1 |
| Canonical markers | MLANA, TYR, ERBB4, NRG3, MET |
| Synonyms | melanophore |
| Rationale | 99.1% Uveal_Melanocyte from Sanes datasets; majorclass annotated by MLANA, celltype annotated by ERBB4, NRG3, MET |
| Tracker evidence | triage signals: label name; expression |
| Tracker notes | reports/triage/2026-12-16_ocular-surface-uveal-melanocytes.candidates.tsv T001: Uveal melanocytes, the sibling of Conj_Melanocytes (item 206). In 3581 they express ERBB4 76%, NRG3 81%, MET 83% vs 5-6% in Conj_Melanocytes, and KIT 17%, LEF1 6% vs 83%, 75%. van Zyl et al. 2022 (PMID:35858321): iris and ciliary body melanocytes co-cluster with these MET+ uveal melanocytes. CL:4030000 uveal melanocyte (iris, ciliary body, choroid) is released. CL master has choroidal, iris stromal and ciliary body stromal melanocyte (unreleased). The same label in the trabecular meshwork atlas (item 006) was remapped to CL:4030000. Not tracked before because it was already mapped to melanocyte. |

## mapping-check — 2026-12-16

**Read as:** melanocytes of the uvea, from the label name and the source
labels (rationale: 99.1% Sanes Uveal_Melanocyte). Mapped to plain melanocyte.

**Searches:** `exact` and `stemmed` on "uveal melanocyte", "iris
melanocyte", "ciliary body melanocyte", "choroidal melanocyte", "ocular
melanocyte" (OLS4, CL 2026-11-13). Only CL:4030000 hit, on its label and on
the exact synonym "choroidal melanocyte". Semantic search not run: the exact
hit and the sibling dossier (206) already cover the eye melanocyte terms.
Hierarchy from Ubergraph (CL 2026-06-08), which still labels CL:4030000
"choroidal melanocyte"; OLS4 labels it "uveal melanocyte", defined as "A
melanocyte located in the vascular uvea (iris, ciliary body, and choroid)".

| Candidate | Label (OLS4) | Relation to current | Outcome |
|---|---|---|---|
| CL:4030000 | uveal melanocyte | under current | chosen |
| CL:0000148 | melanocyte | is current | rejected: correct but under-specific |
| CL:0002484 | epithelial melanocyte | under current | rejected: that is the conjunctival sibling's kind (item 206), not uveal stroma |
| CL:0019055, CL:0019056, CL:0019054 | iris stromal, ciliary body stromal, choroidal melanocyte | (CL master only, not released; not in OLS4) | not usable yet; see annotation-check on whether the data could choose between them |

**Why this and not the nearest rival:** uveal melanocyte names the tissue the
label names; epithelial melanocyte is the conjunctival cell.

**Against the tracker:** agrees with the accepted proposal CL:4030000 and
class under-specific. It is also what the same label in the trabecular
meshwork atlas (item 006) was remapped to.

```verdict
step: mapping-check
date: 2026-12-16
verdict: under-specific; CL:4030000 uveal melanocyte sits under the current CL:0000148 melanocyte
confidence: high
confidence_reason: exact label match; definition fits the label; same mapping as the sister atlas
assumptions: annotation taken at face value
next: annotation-check
next_reason: confirm the cells are uveal, not conjunctival, and whether the data could support a finer iris or ciliary body term
term: CL:4030000 uveal melanocyte
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0)
```

## annotation-check — 2026-12-16

**Dataset.** `cap-current-dataset` on 2026-12-16: dataset 3581 (project
1077, v3.0) is current; label 986081, 334 nuclei.

**Uveal, not conjunctival** (`cap-gene-expression`, % of nuclei detected):

| Gene | Uveal_Melanocytes (334) | Conj_Melanocytes (1,677) |
|---|---|---|
| TYR | 91.9 | 93.9 |
| PMEL | 92.2 | 81.4 |
| MLANA | 75.4 | 76.9 |
| MET | 82.9 | 6.4 |
| ERBB4 | 76.4 | 4.9 |
| NRG3 | 80.8 | 6.0 |
| KIT | 16.8 | 82.5 |
| LEF1 | 6.3 | 74.9 |
| TFAP2B | 4.8 | 62.8 |
| PLPPR4 | 5.4 | 77.3 |

Both are melanocytes (TYR, PMEL, MLANA). This label carries the MET+
ERBB4+ NRG3+ programme and lacks the conjunctival one (KIT, LEF1, TFAP2B,
PLPPR4). This repeats the comparison in the item 206 dossier from the other
side. That dossier's literature check cites van Zyl et al. 2022
(PMID:35858321): iris and ciliary body melanocytes co-cluster with the MET+
uveal melanocytes of the corneoscleral wedge.

**Where the cells come from** (`--group-by tissue study`): 254 nuclei from
the Sanes corneoscleral wedge (tissue: corneo-scleral junction), 80 from the
Chen dataset (58 sclera, 22 cornea). All samples are anterior; no choroid was
sampled. So the cells are most likely from the iris root and ciliary body
next to the limbus.

**Finer terms.** CL master has iris stromal (CL:0019055) and ciliary body
stromal melanocyte (CL:0019056). The data cannot choose between them: the
obs has no finer location than corneo-scleral junction, and per van Zyl the
iris and ciliary body melanocytes co-cluster. Choroidal melanocyte
(CL:0019054) does not fit anterior samples. So uveal melanocyte is the right
grain, and nothing needs to wait for the CL release.

**Note.** The label's CAP marker list was swapped with Uveal/TM Fibroblasts;
refine feedback to swap it back was filed on 2026-12-16 (item 018). The
canonical markers (MLANA, TYR, ERBB4, NRG3, MET) are correct.

```verdict
step: annotation-check
date: 2026-12-16
verdict: uveal melanocytes as labelled; MET, ERBB4, NRG3 high and the conjunctival KIT, LEF1, TFAP2B, PLPPR4 programme absent; anterior samples only, so iris or ciliary body cannot be separated
confidence: high
confidence_reason: per-cell detection on all 334 nuclei; clean separation from the conjunctival sibling in both directions
assumptions: CAP normalised expression with detection threshold > 0; van Zyl co-clustering claim taken from the item 206 literature check
next: stop
next_reason: CAP refine from melanocyte CL:0000148 to uveal melanocyte CL:4030000
term: CL:4030000 uveal melanocyte
class: under-specific
data: reports/ocular-surface/raw/500_ocular-surface_uveal-melanocytes/expr_3581.csv
versions: cap-client 0.4.0 (cap-tools 0.4.1); onto-query 0.4.0
```
