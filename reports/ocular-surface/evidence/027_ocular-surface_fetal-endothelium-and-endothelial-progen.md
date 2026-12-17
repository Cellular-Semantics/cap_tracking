# 027_ocular-surface_fetal-endothelium-and-endothelial-progen: Fetal Endothelium and Endothelial Progenitors

Evidence dossier, started 2026-12-16 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985666 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0011026` progenitor cell |
| Tracker's proposed mapping | — |
| Tracker class | annotation-defect |
| Action route | cap_comment |
| Markers | PLCB4, PCDH7, TPM1, TPM2, PDE3A, FBN2, MYL9, CASC15, SORBS1, TAGLN |
| Rationale | mainly from chen_fetal and lako fetal datasets; 41.8% corneal endothelium+23.7% endothelial progenitors+99.8% fibroblastic corneal endothelial cells from Lako fetal dataset; unsure majorclass |
| Tracker evidence | TPM1, TPM2, MYL9, TAGLN, SORBS1 are mural/myofibroblast markers, not endothelial; rationale admits 'unsure majorclass' |

## triage — 2026-12-16

- **Current version:** `cap-current-dataset` on
  https://celltype.info/project/1077/dataset/3578/label/985666 says CURRENT:
  dataset 3578 (project 1077, v3.0). Label 985666, CL:0011026 progenitor
  cell, 7,313 cells.
- **Where the cells come from** (CAP obs for 3578, saved for work item 200):
  chen_fetal 5,203 (10x multiome nuclei) and lako_fetal_GSE155683 2,021;
  only 89 cells from adult or newborn studies. Fetal ages 13–23 weeks
  post-fertilisation; 28 donors, 31 samples. Tissue: corneo-scleral
  junction 4,738, ocular surface region 2,036, cornea 521.
- **What the source study called them** (Lako fetal, `published_annotation`):
  fibroblastic corneal endothelial cells 859, corneal endothelium 373,
  endothelial progenitors 361, proliferating cells and progenitors 89, a
  few others. 859 of Lako's 861 "fibroblastic corneal endothelial cells"
  are in this label (the rationale's "99.8%"). Lako's "corneal endothelium"
  cluster split: 373 here, 274 Corneal Stromal Keratocytes, 185 Schwann_N.
  Its "endothelial progenitors" split mostly to Fetal Keratocytes (536) and
  Fetal Fibroblasts (516); 361 here.
- **"Endothelium" in the label means corneal endothelium**, not blood
  vessel: the source clusters are all corneal endothelial or their
  progenitors.
- **Quality:** median 2,692 genes, 3.7% mitochondrial reads, doublet score
  (pANN) 0.15; nothing unusual.
- **CAP feedback:** none recorded on this label in the tracker.

```verdict
step: triage
date: 2026-12-16
verdict: >-
  link current; fetal cells from two studies, assembled from source clusters
  called corneal endothelium, its progenitors and fibroblastic corneal
  endothelial cells; mapped only to progenitor cell, and the authors say
  "unsure majorclass"
confidence: high
confidence_reason: CAP's version check and the saved obs both read cleanly
assumptions: none
next: annotation-check
next_reason: >-
  the tracker's markers (TPM1, TAGLN, MYL9) look mural, not endothelial;
  check what the cells are before choosing a term
data: >-
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/obs_3578.parquet
versions: cap-current-dataset skill; CAP obs for 3578 read 2026-12-16
```

## annotation-check — 2026-12-16

Per-gene detection in dataset 3578 (`cap-gene-expression`, cap-client
0.4.0), % of cells with the gene detected. Columns: this label, then the
atlas's own Corneal Endothelium, Pericytes and Smooth Muscle Cells, and the
neighbouring fetal and adult stromal labels. Rows marked * are from the
same tool's run for work item 201 (2026-12-09).

| Gene | This label (7,313) | Corneal Endothelium (1,083) | Pericytes (40,779) | Smooth Muscle (3,233) | Fetal Fibroblasts (7,244) | Fetal Keratocytes (82,178) | Corneal Stromal Keratocytes (116,942) |
|---|---|---|---|---|---|---|---|
| SLC4A11 | 0.2 | 82.0 | 0.2 | 0.1 | 0.3 | 0.3 | 11.1 |
| POU6F2 | 7.1 | 92.6 | 0.6 | 1.2 | 11.3 | 2.0 | 0.3 |
| COL4A3 | 1.7 | 92.2 | 1.1 | 18.2 | 1.8 | 6.8 | 46.5 |
| CA12 | 22.9 | 91.2 | 3.0 | 10.8 | 20.5 | 9.4 | 15.0 |
| PECAM1* | 0.7 | 0.6 | 2.7 | 0.7 | 1.1 | 0.6 | 1.0 |
| CDH5* | 0.7 | 0.1 | 0.5 | 0.1 | 0.7 | 0.5 | 7.5 |
| ACTA2* | 88.7 | 1.7 | 64.1 | 97.5 | 30.1 | 13.6 | 2.6 |
| MYH11 | 78.7 | 2.2 | 49.0 | 98.3 | 11.5 | 5.1 | 1.8 |
| DES | 56.4 | 0.4 | 7.2 | 79.2 | 5.6 | 1.4 | 0.1 |
| CNN1 | 60.5 | 2.7 | 31.4 | 76.0 | 9.6 | 2.6 | 0.7 |
| ABCC9 | 47.9 | 0.1 | 40.8 | 56.9 | 17.3 | 6.1 | 0.2 |
| KCNJ8 | 12.9 | 0.0 | 23.3 | 46.5 | 7.3 | 1.4 | 0.1 |
| NOTCH3 | 24.6 | 0.5 | 51.0 | 1.8 | 37.7 | 11.6 | 0.8 |
| COL3A1* | 97.3 | 2.5 | 34.9 | 19.4 | 99.0 | 97.2 | 14.3 |
| DCN* | 82.5 | 25.6 | 74.9 | 14.9 | 95.5 | 97.3 | 99.7 |
| PITX2 | 73.1 | 58.1 | 21.5 | 79.5 | 74.7 | 61.3 | 42.4 |
| FOXC1 | 73.5 | 35.7 | 47.5 | 57.4 | 86.0 | 48.8 | 33.8 |
| NR2F1* | 56.6 | 0.1 | 8.8 | 34.6 | 87.2 | 2.9 | 0.1 |
| TFAP2B | 14.3 | 62.5 | 3.3 | 1.7 | 15.2 | 56.0 | 47.3 |
| MKI67 | 7.5 | 0.0 | 0.3 | 2.3 | 6.3 | 6.4 | 0.1 |

By study, within this label (chen_fetal 5,203 / lako_fetal 2,021):
SLC4A11 0.2 / 0.2, POU6F2 7.6 / 6.0, COL4A3 1.7 / 1.6, MYH11 75.2 / 87.9,
DES 50.6 / 71.4, CNN1 53.0 / 80.6, PITX2 67.1 / 89.7.

**Reading.**

1. **Not corneal endothelium.** The atlas's own corneal endothelial
   markers (the authors' POU6F2, COL4A3, CA12, plus SLC4A11) are in over
   80% of Corneal Endothelium and almost absent here, in both studies.
   Despite the source cluster names, these cells don't carry the
   endothelial programme.
2. **Not vascular endothelium.** PECAM1 and CDH5 under 1%.
3. **A smooth-muscle programme on a fibroblast background, in the same
   cells.** MYH11 79%, DES 56%, CNN1 61%, ACTA2 89%, close to the Smooth
   Muscle label. But COL3A1 97% and DCN 83%, which Smooth Muscle lacks
   (19%, 15%). With MYH11 at 79% and COL3A1 at 97%, at least 76% of cells
   carry both, so this is one myofibroblast-like population, not two cell
   types pooled. Both studies agree, so it is not one study's artefact.
4. **Periocular mesenchyme transcription factors:** PITX2 73%, FOXC1 74%,
   NR2F1 57%, like Fetal Fibroblasts. Only 7.5% MKI67, so "progenitor" is
   not supported by proliferation.
5. **Not pericytes:** NOTCH3 25% vs 51%, KCNJ8 13% vs 23%, with a much
   stronger smooth-muscle and collagen programme than Pericytes.

Not checked: whether these are developing smooth muscle of a specific
structure (most cells come from corneo-scleral junction samples, near the
ciliary muscle and trabecular meshwork), and what the Lako study meant by
"fibroblastic corneal endothelial cells". Both are for the literature
check.

```verdict
step: annotation-check
date: 2026-12-16
verdict: >-
  annotation-defect; not corneal or vascular endothelium (SLC4A11 0.2%,
  POU6F2 7%, COL4A3 2%, PECAM1 0.7%) and little proliferation (MKI67 7.5%);
  a fetal periocular-mesenchyme myofibroblast-like population (MYH11 79%,
  DES 56%, CNN1 61%, COL3A1 97%, PITX2 73%, FOXC1 74%), the same in both
  source studies
confidence: med
confidence_reason: >-
  clear, consistent detection against the atlas's own reference labels in
  two studies; which structure the cells belong to, and the source authors'
  reading, are not checked
assumptions: >-
  detection percentages comparable across labels; per-cell co-expression
  inferred from percentages, not read per cell
next: mapping-check
next_reason: >-
  choose the CL term for a fetal ocular myofibroblast-like cell; OLS4 was
  down on 2026-12-16, so the search and hierarchy checks are still to do
data: >-
  reports/ocular-surface/raw/027_ocular-surface_fetal-endothelium-and-endothelial-progen/expression_3578.csv,
  reports/ocular-surface/raw/201_ocular-surface_fetal-fibroblasts/expression.csv
versions: cap-client 0.4.0 (cap-gene-expression)
```

## mapping-check — 2026-12-17

**Read as:** what the cells are, per the annotation-check of 2026-12-16,
not what the label says. A fetal periocular-mesenchyme cell carrying a
smooth-muscle programme (MYH11 79%, DES 56%, CNN1 61%, ACTA2 89%) and a
fibroblast programme (COL3A1 97%, DCN 83%) in the same cells, with PITX2
and FOXC1, low proliferation (MKI67 7.5%), from corneo-scleral junction and
ocular surface samples at 13–23 weeks post-fertilisation. Not corneal or
vascular endothelium.

**Searches:** `stemmed` (onto-query 0.4.0 `lexical`, OLS4 backend) on
"myofibroblast", "smooth muscle cell of eye", "ocular smooth muscle",
"periocular mesenchyme" and "fibroblast of eye": only "myofibroblast"
returned hits (myofibroblast cell and three organ-specific subtypes).
`alt-names` by semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`,
`cl`, 8 results each) on three descriptions of the biology: a fetal eye
mesenchymal myofibroblast expressing MYH11, desmin and collagen III; smooth
muscle of the ciliary body or trabecular meshwork; a contractile
fibroblast with smooth muscle features in developing ocular stroma. These
added embryonic fibroblast, ciliary muscle cell and smooth muscle cell
neural crest derived. **Ubergraph was unreachable** (the sandbox firewall
blocked it pending approval), so `oq release` and `oq term` could not run.
Labels, definitions, obsolete status and ancestors were read from the OLS4
API instead (CL 2026-11-13, loaded 2026-12-16), and the subsumption below
comes from OLS4 hierarchical ancestors, not from `subsumed_by`.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000186 | myofibroblast cell | other branch (contractile cell, connective tissue cell) | **chosen**: defined as "An animal cell that has characteristics of both a fibroblast cell and a smooth muscle cell", which is what the annotation check found in the same cells; its children (fibroblastic reticular cell, kidney interstitial myofibroblast, secondary crest myofibroblast) are all other organs |
| CL:0011026 | progenitor cell | is current | rejected: says nothing about the cell type, and progenitor status is not supported (MKI67 7.5%) |
| CL:2000042 | embryonic fibroblast | other branch (under fibroblast) | rejected: covers the fibroblast half only; CL:0000057 fibroblast, its parent, notes fibroblasts are alpha-SMA-negative, and ACTA2 is 89% here. It is the term for the neighbouring Fetal Fibroblasts label (201), which lacks the smooth-muscle programme |
| CL:1000443 | ciliary muscle cell | other branch (under smooth muscle cell) | rejected for now: asserts a location (ciliary body) that the record does not show, and covers the smooth-muscle half only. The corneo-scleral junction samples make it possible; for the literature check |
| CL:0000027 | smooth muscle cell neural crest derived | other branch (under smooth muscle cell) | rejected: asserts a lineage not shown, and misses the collagen programme |
| CL:0000192 | smooth muscle cell | other branch | rejected: the Smooth Muscle Cells label lacks COL3A1 and DCN (19%, 15%); these cells have them |
| CL:0008019 | mesenchymal cell | other branch (motile cell) | rejected: true but vaguer than myofibroblast cell, and defined as a precursor |

**Why this and not the nearest rival:** myofibroblast cell names both
programmes the cells carry, where embryonic fibroblast names only one and
contradicts the alpha-SMA note on its parent.

**Against the tracker:** agree with class `annotation-defect` (the label
says endothelium; the cells are not). The tracker has no proposal; this
proposes CL:0000186 myofibroblast cell. As a mapping change from
CL:0011026 progenitor cell it is a mis-mapping (other branch), but one
caused by the annotation, not a lookup error.

```verdict
step: mapping-check
date: 2026-12-17
verdict: >-
  mis-mapping; CL:0000186 myofibroblast cell, on a different branch from the
  current CL:0011026 progenitor cell, fits the cells the annotation check
  found (smooth-muscle and fibroblast programmes in the same fetal
  periocular cells)
confidence: med
confidence_reason: >-
  lexical and semantic search agree and the definition fits the expression;
  Ubergraph was blocked, so subsumption is from OLS4 ancestors, and a more
  specific ocular term (ciliary muscle cell) is not ruled out
assumptions: annotation per annotation-check of 2026-12-16
next: stop
next_reason: >-
  CAP edit from progenitor cell to myofibroblast cell, noting the label is
  not endothelium; a literature check could later decide whether these
  cells are developing ciliary muscle or trabecular meshwork
term: CL:0000186 myofibroblast cell
class: mis-mapping
data: none (ontology queries only)
versions: >-
  onto-mapping 0.5.0 (onto-query 0.4.0, lexical via OLS4; release and term
  not run, Ubergraph blocked); OLS4 MCP llama-embed-nemotron-8b_pca512; OLS4
  API, CL 2026-11-13
```
