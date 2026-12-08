# 201_ocular-surface_fetal-fibroblasts: Fetal Fibroblasts

Evidence dossier, started 2026-12-07 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985661 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:2000042` embryonic fibroblast |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | MIR99AHG, PDE3A, NR2F1, CASC15, RARB, GMDS, PIEZO2, SULF1, AKAP12, DACH1 |
| Rationale | 33.9% endothelial progenitors+97.4% limbal fibroblasts+77% mesoderm+10.1% proliferating cells from Lako fetal dataset; majorclass annotated by DCN; mainly from chen_fetal and lako_fetal datasets |
| Tracker notes | reports/triage/2026-12-07_ocular-surface.candidates.tsv T002: Added by hand 2026-12-07 after a full ladder check (mapping, annotation, literature) at Courtney's request; triage gave no signal. Mapped to root fibroblast; embryonic fibroblast (CL:2000042) fits (Uberon fetus = late embryo, an embryo). 97% fetal cells, NR2F1/FOXC1/PITX2/RARB signature resembling periocular mesenchyme, but timing, ALDH1A2 and mixed mural signal argue against a new term from this label. Route: CAP edit. |

## mapping-check — 2026-12-07

**Read as:** fibroblasts sampled at a fetal stage in the ocular surface atlas
(limbus, sclera, cornea), from the label and CAP's full name (fibroblast). No
location is in the label; the tissue comes from the atlas and obs. Stage
(fetal) is part of the label, so it can be used to pick a term.

**Searches:** `exact` and `stemmed` (onto-query 0.4.0, OLS4 backend) on
scleral fibroblast, fibroblast of sclera, limbal fibroblast, fibroblast of
the conjunctiva, eye fibroblast, ocular fibroblast, periocular mesenchymal
cell, fetal fibroblast, mesodermal cell, trabecular meshwork cell, corneal
endothelial cell. OLS4 class search for "periocular mesenchyme". Semantic
search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, 3 queries on the
biology: fetal fibroblast of developing eye periocular mesenchyme in limbus
and sclera; fibroblast of the sclera; periocular mesenchyme cell giving rise
to corneal stroma, sclera and trabecular meshwork). The first semantic query
found CL:2000042 embryonic fibroblast. Uberon check: "fetus" is a narrow
synonym of UBERON:0000323 late embryo ("An embryo that is at the late
embryonic stage"), so a fetal fibroblast is part of an embryo. `oq term`
could not run (Ubergraph blocked by the sandbox firewall); subsumption read
from OLS4 parent lists.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:2000042 | embryonic fibroblast | direct child of current | chosen: "Any fibroblast that is part of a embryo"; fits a fetal fibroblast and asserts nothing else |
| CL:0000057 | fibroblast | is current | rejected: true but the stage in the label allows a more specific term |
| CL:0000005 | neural crest derived fibroblast | child of current | rejected: asserts a lineage; the rationale pools a mesoderm cluster |
| CL:0002550 | fibroblast of the conjunctiva | child of current | rejected: cells are from limbus, sclera and cornea, not conjunctiva |
| CL:2000070 | optic choroid fibroblast | under neural crest derived fibroblast | rejected: choroid |
| CL:0002363 | keratocyte | under neural crest derived fibroblast | rejected: corneal stroma; this label is a separate CAP label from Fetal Keratocytes |
| CL:0000222 | mesodermal cell | other branch | rejected: fits only the pooled mesoderm cluster |

No CL term for a scleral, limbal or periocular mesenchyme fibroblast was
found.

**Why this and not the nearest rival:** embryonic fibroblast says exactly what
the label says (a fibroblast, at a prenatal stage). Neural crest derived
fibroblast would assert a lineage the pooled clusters don't support.

**Against the tracker:** agree with class `under-specific` and proposal
`CL:2000042 embryonic fibroblast` (the row was accepted with this proposal
after this check).

```verdict
step: mapping-check
date: 2026-12-07
verdict: >-
  under-specific; CL:2000042 embryonic fibroblast is a direct child of the
  current CL:0000057 fibroblast and fits a fetal fibroblast
confidence: med
confidence_reason: >-
  lexical and semantic search agree; fetus to embryo read from Uberon
  synonyms; oq term (Ubergraph) could not run
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  default would be stop (a CAP edit), but the user asked whether a new term
  is warranted, and the markers hint at a periocular mesenchyme population
term: CL:2000042 embryonic fibroblast
class: under-specific
data: none (ontology queries only)
versions: >-
  onto-mapping 0.5.0 (onto-query 0.4.0, OLS4 backend; Ubergraph blocked);
  OLS4 MCP llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-07

**Question:** is Fetal Fibroblasts one fibroblast population, and is it
something more specific that CL lacks?

**Version:** dataset 3578 (project 1077, v3.0) confirmed current by
`cap-current-dataset` earlier the same day (work item 200).

### obs context (full obs, via `remote-h5ad-obs`, pulled for work item 200)

- 7,244 cells. Studies: chen_fetal 4,683, lako_fetal 2,400, adult and child
  studies 161.
- Stage: 7,130 fetal (11–23 weeks post-fertilization); 114 postnatal
  (newborn to 86 years).
- Tissue: corneo-scleral junction 4,459; ocular surface region 2,417;
  cornea 293; sclera 75.
- Original Lako clusters: 4,926 cells (68%) have none. Of the 2,318 that do:
  limbal fibroblasts 1,030, mesoderm 631, endothelial progenitors 516,
  proliferating 99, other 42. Most of Lako's limbal fibroblast and mesoderm
  clusters came here; endothelial progenitors split between this label,
  Fetal Keratocytes and Fetal Endothelium.

### Per-gene detection (`cap-gene-expression`, % of cells)

| Label | NR2F1 | ALDH1A2 | CYP26A1 | FOXC1 | PITX2 | KERA | DCN | PDGFRA | PECAM1 | RGS5 | ACTA2 | MKI67 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fetal Fibroblasts | 87.2 | 43.1 | 18.4 | 86.0 | 74.7 | 37.6 | 95.5 | 76.8 | 1.1 | 29.0 | 30.1 | 6.3 |
| Fetal Keratocytes | 2.9 | 1.9 | 0.3 | 48.8 | 61.3 | 87.0 | 97.3 | 53.1 | 0.6 | 11.1 | 13.6 | 6.4 |
| Limbus/Sclera Fibroblasts - C1 | 10.4 | 4.8 | 0.7 | 53.1 | 51.8 | 29.9 | 98.3 | 51.0 | 2.0 | 6.4 | 9.6 | 1.1 |
| Fetal Endothelium and Endothelial Progenitors | 56.6 | 11.8 | 3.2 | 73.5 | 73.1 | 44.6 | 82.5 | 21.7 | 0.7 | 64.2 | 88.7 | 7.5 |
| Pericytes | 8.8 | 3.2 | 0.1 | 47.5 | 21.5 | 3.9 | 74.9 | 2.3 | 2.7 | 48.0 | 64.1 | 0.3 |

### DE (`cap-degs`, on-demand)

- **vs rest** (score): PDE3A, NR2F1, RARB, SULF1, AKAP12, PIEZO2, DACH1,
  COL3A1, IGFBP5, FOXF2.
- **vs Limbus/Sclera Fibroblasts - C1** (score): PDE3A, NR2F1, RARB, PLCB4,
  GUCY1A1, FOXF2, BMP5; by logFC also GATA3.
- **vs Fetal Endothelium and Endothelial Progenitors** (score): IGFBP5,
  VCAN, PDGFRA, EYA2, EDN3, SCARA5, SFRP1.
- **Fetal Keratocytes vs this label** (from work item 200): this label's side
  is NR2F1, ALDH1A2, CYP26A1, GATA3, HEY1/2, BMP5, SCARA5.

### Reading

1. **Fibroblast lineage, not endothelium.** DCN 95.5%, COL3A1 99%, PDGFRA
   76.8%; PECAM1 1.1%, CDH5 0.7%. The pooled "endothelial progenitors" are
   not endothelial cells.
2. **A distinct fetal fibroblast state.** NR2F1 in 87% against ≤10% in every
   other fibroblast label; retinoic-acid genes (ALDH1A2, CYP26A1, RARB) and
   FOXC1/PITX2 high. This is the label's identity, and it fits "fetal
   fibroblast".
3. **Some mixture.** RGS5 29% and ACTA2 30% point to some mural-like cells.
   114 postnatal cells (1.6%) sit in a label called Fetal.
4. **Possibly periocular mesenchyme.** FOXC1, PITX2, RARB and EYA2 are genes
   linked to the periocular mesenchyme; checked at the literature step.

```verdict
step: annotation-check
date: 2026-12-07
verdict: >-
  label sound as a fetal fibroblast population (DCN, COL3A1, PDGFRA; no
  endothelial markers) with a distinct NR2F1+ FOXC1+ PITX2+ retinoic-acid
  signature; some mural-like cells and 114 postnatal cells mixed in
confidence: med
confidence_reason: >-
  expression, DE and obs agree; 68% of cells have no published cluster
assumptions: none
next: literature-check
next_reason: >-
  embryonic fibroblast fits; the literature must say whether the signature
  marks a recognised cell type (periocular mesenchyme) that warrants a new term
term: CL:2000042 embryonic fibroblast
class: under-specific
data: >-
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/obs_3578.parquet,
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/expression.csv,
  reports/ocular-surface/raw/201_ocular-surface_fetal-fibroblasts/expression.csv,
  reports/ocular-surface/raw/201_ocular-surface_fetal-fibroblasts/degs_FF_vs_rest.csv,
  reports/ocular-surface/raw/201_ocular-surface_fetal-fibroblasts/degs_FF_vs_Limbus_Sclera_Fibroblasts___C1_.csv,
  reports/ocular-surface/raw/201_ocular-surface_fetal-fibroblasts/degs_FF_vs_Fetal_Endothelium_and_Endothelial_Progenitors_.csv
versions: >-
  cap-client 0.4.0 (cap-tools 0.4.1); h5ad-obs 0.3.1 (remote-h5ad-obs 0.3.3);
  CAP dataset 3578 v3.0
```

## literature-check — 2026-12-07

**Question:** does the NR2F1/FOXC1/PITX2/retinoic-acid signature mark a
recognised cell type that CL lacks, and would this label support a new term
for it?

**Searches:** Asta (Semantic Scholar) failed (connection refused). Europe PMC
REST search on periocular mesenchyme with PITX2/FOXC1 and retinoic acid;
periocular mesenchyme with neural crest, mesoderm and sclera; NR2F1/COUP-TFI
with periocular, sclera or ocular mesenchyme (no relevant hits). Collin et
al. 2021 full text (PMC8343164), read for work item 200. OLS4: no CL term for
a periocular mesenchyme cell.

### Findings

1. **Periocular mesenchyme has both neural crest and mesoderm origins.**
   Pitx2 "is expressed in both the neural crest and the mesoderm-derived
   precursors of the periocular mesenchyme" (mouse; Evans & Gage 2005, Hum
   Mol Genet, doi:10.1093/hmg/ddi365, PMID 16203745). This fits the label
   pooling a mesoderm cluster, and argues against neural crest derived
   fibroblast as the term.
2. **Retinoic acid acts on the periocular mesenchyme through RARβ, and
   controls Eya2-related remodelling** (mouse; Matt et al. 2005,
   Development, doi:10.1242/dev.02031, PMID 16207763). This fits RARB and
   EYA2 in the DE. But the same paper describes the periocular mesenchyme as
   "devoid of RALDH". ALDH1A2 (RALDH2) is detected in 43% of these cells.
3. **Timing does not fit an early periocular mesenchyme.** In the Lako fetal
   data, neural crest and mesoderm clusters dominate at 10 PCW and are gone by
   16 PCW, as cells move into the stroma and endothelium. Limbal stroma and
   fibroblasts appear only at 20–21 PCW (Collin et al. 2021, Ocul Surf,
   doi:10.1016/j.jtos.2021.03.010, PMID 33865984). Most of these cells are
   13–22 weeks.
4. NR2F1 in the periocular or scleral mesenchyme: no relevant paper found.

### Reading

- The label is a fetal fibroblast population of the limbus/sclera with a
  periocular-mesenchyme-like signature. CL has no periocular mesenchyme cell
  or scleral/limbal fibroblast term.
- **A new-term request from this label is not the right action.** The best
  candidate type (periocular mesenchyme cell) is defined by its early
  developmental role, but these cells are mostly later. One key gene
  (ALDH1A2) conflicts with the mouse description. The label also mixes in
  mural-like cells and three different Lako clusters. The new term would
  rest on inference from this atlas (rank 3), not on direct evidence.
- **The right action is a CAP edit** to CL:2000042 embryonic fibroblast,
  which is true of the whole label and claims nothing it can't support.
- A periocular mesenchyme cell term is a genuine CL gap. If wanted, it should
  be a separate request built from the developmental literature, not from
  this label.
- CAP note: 114 postnatal cells in a label called Fetal Fibroblasts.

```verdict
step: literature-check
date: 2026-12-07
verdict: >-
  no new-term request from this label; CAP edit fibroblast to CL:2000042
  embryonic fibroblast. The signature resembles periocular mesenchyme (a CL
  gap), but timing, ALDH1A2 and mixed cells make this label weak evidence
  for that term
confidence: med
confidence_reason: >-
  periocular mesenchyme evidence is mouse; Asta unavailable, so searched
  Europe PMC only; no paper on NR2F1 in ocular mesenchyme found
assumptions: >-
  mouse periocular mesenchyme biology applies to human; Lako timing applies to
  the Chen fetal cells
next: stop
next_reason: >-
  draft the CAP edit (draft-cap-comment); a periocular mesenchyme cell term,
  if wanted, is a separate literature-led request
term: CL:2000042 embryonic fibroblast
class: under-specific
data: none (literature only)
versions: Europe PMC REST search and full text; OLS4 MCP
```
