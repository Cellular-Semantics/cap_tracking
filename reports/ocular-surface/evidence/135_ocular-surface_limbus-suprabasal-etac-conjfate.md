# 135_ocular-surface_limbus-suprabasal-etac-conjfate: Limbus_suprabasal_eTAC_ConjFate

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3579,3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3579/label/985747; https://celltype.info/project/1077/dataset/3580/label/985773 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | Limbus_suprabasal_eTAC_ConjFate: PTPRG, MSN, MMP10, SERPINE2, OSMR, FGF13, EMP3, AKR1C1, AKR1C2, ANXA3 \| Limbus_suprabasal_eTAC_ConjFate: PTPRG, MSN, MMP10, SERPINE2, OSMR, FGF13, EMP3, AKR1C1, AKR1C2, ANXA3 |
| Canonical markers | Limbus_suprabasal_eTAC_ConjFate: KRT15, S100A2 \| Limbus_suprabasal_eTAC_ConjFate: KRT15, S100A2 |
| Synonyms | Limbus_suprabasal_eTAC_ConjFate: epitheliocyte \| Limbus_suprabasal_eTAC_ConjFate: epitheliocyte |
| Rationale | Limbus_suprabasal_eTAC_ConjFate: majorclass annotated by KRT5; 46.4% LEpC from Shi dataset \| Limbus_suprabasal_eTAC_ConjFate: majorclass annotated by KRT5; 46.4% LEpC from Shi dataset |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-epithelium.candidates.tsv T008: Limbal suprabasal early transit amplifying cells, conjunctival fate. No CL term. Was old Limbus_Epi-C1 (row 023-c1-c2). |

## mapping-check — 2026-12-08

**Read as:** limbal suprabasal early transit amplifying cells committed to the conjunctival fate, datasets 3579/3580. Markers PTPRG, MSN, MMP10, SERPINE2, OSMR; rationale 46.4% LEpC from the Shi reference. Successor of Limbus_Epi-C1 (row 137). The dataset also has Conj_superficial, which shares the markers and rationale of the CorFate label (likely an author error, raised separately).

**Searches (shared by the seven limbal rows checked today):** `exact` and
`stemmed` lexical probes in CL for "limbal progenitor cell", "limbal stem
cell", "corneal epithelial progenitor cell", "corneal stem cell", "transit
amplifying cell of cornea", "limbal transit amplifying cell", "superficial
limbal epithelial cell", "corneal basal cell", "superficial corneal epithelial
cell" and "conjunctival basal cell". Only "limbal stem cell" hits
(CL:4033093, exact). Semantic search (OLS4, llama-embed-nemotron-8b_pca512 and
harrier-oss-v1-27b_pca512) on the biology of limbal transit amplifying,
basal progenitor and superficial cells: CL:4033093, CL:0000575,
CL:1000432, CL:0000034 stem cell and unrelated gut, kidney, oesophageal and
skin terms. One `oq term` call confirmed the shortlist. Ubergraph (CL
2026-06-08) gives `subsumed_by`; OLS4 serves CL 2026-11-13. The earlier
check on 023 (this folder) found no limbal epithelial cell term, and
"corneal limbus epithelial cell" and "corneal limbal wing epithelial cell"
are drafted as new-term requests in `reports/ocular-surface/cl_term_requests/`.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | true but uninformative |
| CL:0000240 | stratified squamous epithelial cell | under current | **best existing term** (interim): true of limbal epithelium, says nothing of stage or limbus |
| CL:0009010 | transit amplifying cell | other branch (under cell only; not an epithelial cell in CL) | rejected: matches the stage but drops the epithelial tissue; its gut subtypes are the only specific ones |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (stem cell) | rejected: basal stem cells; these are labelled suprabasal transit amplifying cells |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctival fate is not conjunctival location |

**Why this and not the nearest rival:** CL:0000240 is true of every reading of
the label. CL:0009010 is closer on stage, but it would move the label off
the epithelial branch, and a suprabasal location is unusual for transit
amplifying cells.

**Against the tracker:** agree with class `new-term-needed`. The term
needed is either a limbal transit amplifying cell or the requested corneal
limbal wing epithelial cell, depending on what the cells are. The label puts
them suprabasal, where wing cells sit and TACs usually don't.

```verdict
step: mapping-check
date: 2026-12-08
verdict: >-
  new-term-needed; no limbal transit amplifying or suprabasal limbal term
  exists. CL:0000240 stratified squamous epithelial cell (under the current
  CL:0000066) is the interim; CL:0009010 and CL:4033093 are rejected.
confidence: med
confidence_reason: >-
  lexical and two semantic models agree there is no limbal TAC term; the
  label itself mixes a TAC stage with a suprabasal location
assumptions: annotation taken at face value (eTAC read as early transit amplifying cell)
next: annotation-check
next_reason: >-
  decide whether these are proliferating TACs or limbal wing cells (MKI67,
  KRT12, GJB6, KRT13), which settles whether the requested corneal limbal
  wing epithelial cell covers them
term: none; proposed new term limbal transit amplifying cell or corneal limbal wing epithelial cell (interim CL:0000240 stratified squamous epithelial cell)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08; OLS4 embedding models llama-embed-nemotron-8b_pca512, harrier-oss-v1-27b_pca512
```

## annotation-check — 2026-12-08

**Question:** are Limbus_suprabasal_eTAC_ConjFate transit amplifying cells, and are they conjunctival?

**Done (shared by the limbal rows checked today):** `cap-current-dataset` on
3578 to 3581 (all current, project 1077 v3.0). `cap expression` (cap-client
0.4.0) by `author_cell_type`, cross-tabulated by `tissue`: 23 markers on
3579 (scRNA, epithelial subset) and 12 on 3578 (scRNA with fetal). The
3581 (snRNA) numbers come from the 023 annotation check. Values are the
percentage of cells with any detection. The obs column `celltype_legency`
in 3579 links each 3579 label to its 3578 name. Marker meanings follow the
023 literature check: van Zyl et al. 2022 (PMID:35858321) define limbal
basal cells as KRT15+ KRT12− GJB6−, limbal wing cells as KRT15+ KRT12+
GJB6+, limbal superficial cells as BCAS1+ RARRES1+ ENTPD1+, and IGFBP3 as
conjunctival; GPHA2, CDH19 and FRZB mark the limbal stem/progenitor lobe.
There was no DE against siblings.

**Reference profiles, 3579, % of cells:**

| Label | n | KRT15 | TP63 | KRT19 | GPHA2 | MKI67 | KRT12 | GJB6 | KRT13 | IGFBP3 | BCAS1 | KRT24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Limbus_basal_LSC/LPC | 27,508 | 97 | 48 | 87 | 26 | 2 | 51 | 28 | 24 | 45 | 1 | 3 |
| Limbus_suprabasal_eTAC_CorFate | 28,791 | 36 | 5 | 46 | 1 | 0 | 75 | 39 | 36 | 67 | 14 | 42 |
| Limbus_suprabasal_eTAC_ConjFate | 29,438 | 59 | 25 | 59 | 13 | 0 | 25 | 34 | 20 | 78 | 2 | 6 |
| Limbus_superficial_TDC_like | 18,530 | 80 | 55 | 67 | 14 | 0 | 97 | 85 | 56 | 34 | 14 | 14 |
| Corneal_basal_lTAC | 7,299 | 45 | 71 | 33 | 3 | 23 | 100 | 96 | 13 | 12 | 3 | 16 |
| Corneal_suprabasal_PMC | 45,660 | 51 | 50 | 44 | 2 | 2 | 99 | 93 | 12 | 16 | 2 | 16 |
| Corneal_superficial_TDC | 63,553 | 21 | 31 | 29 | 2 | 0 | 99 | 79 | 30 | 26 | 20 | 51 |
| Conj_basal | 18,732 | 71 | 25 | 97 | 3 | 1 | 50 | 16 | 96 | 65 | 49 | 27 |
| Conj_superficial | 3,546 | 46 | 9 | 85 | 0 | 0 | 15 | 20 | 86 | 73 | 80 | 39 |

**3578, % of cells:**

| Label | n | KRT15 | TP63 | KRT19 | GPHA2 | MKI67 | KRT12 | GJB6 | KRT13 | IGFBP3 |
|---|---|---|---|---|---|---|---|---|---|---|
| LPC | 28,208 | 94 | 51 | 85 | 25 | 2 | 50 | 25 | 25 | 39 |
| Limbus_Epi-C1 | 37,332 | 61 | 25 | 63 | 11 | 1 | 31 | 40 | 21 | 77 |
| Limbus_Epi-C2 | 30,817 | 37 | 5 | 52 | 1 | 0 | 68 | 37 | 44 | 71 |
| Epi-PMC | 64,378 | 55 | 54 | 48 | 2 | 4 | 99 | 93 | 13 | 21 |
| Conj-Epi | 23,171 | 70 | 26 | 98 | 2 | 1 | 47 | 17 | 95 | 63 |

**Label lineage (3579 obs):** Limbus_Epi-C1 → 28,169 Limbus_suprabasal_eTAC_ConjFate, 2,840 LSC/LPC; Limbus_Epi-C2 → 25,770 Limbus_suprabasal_eTAC_CorFate, 2,514 Conj_superficial; LPC → 23,141 Limbus_basal_LSC/LPC.

**What the cells are:** limbal epithelium between the basal and suprabasal states, leaning conjunctival, and **not cycling like transit amplifying cells** (almost none in cycle at capture: MKI67 0.2%, TK1 1.6%; table below). KRT15 (59 to 61%), KRT19 (59 to 63%), TP63 (25%) and GPHA2 (11 to 13%) all fall between the limbal basal label and the suprabasal labels. KRT12 is low (25 to 31%), so the cells are not committed to the corneal fate. IGFBP3, a conjunctival marker, is high (77 to 78%) while KRT13 is low (20 to 21%): conjunctival-leaning but not differentiated conjunctival epithelium, which fits "ConjFate". PAX6 is lower than in any other limbal or corneal label (46 to 49%). 82 to 90% come from limbus samples. In 3579, 2,840 cells of the old Limbus_Epi-C1 joined Limbus_basal_LSC/LPC.

**Cell-cycle panel, 3579, % of cells** (a second pull, `3579_cellcycle.csv`; HIST1H4C was not in the var index, so its current symbol H4C3 was used. PCNA and H4C3 are detected broadly and don't separate the labels; MCM2 is low everywhere):

| Label | MKI67 | TOP2A | TK1 | RRM2 | CENPF | UBE2C | CDK1 | BIRC5 | CCNB1 |
|---|---|---|---|---|---|---|---|---|---|
| Corneal_basal_lTAC (cycling control) | 23.2 | 25.2 | 23.5 | 18.7 | 24.0 | 24.9 | 23.4 | 24.6 | 21.1 |
| Limbus_basal_LSC/LPC | 1.8 | 3.0 | 3.6 | 2.5 | 3.6 | 2.5 | 3.0 | 2.5 | 6.7 |
| Corneal_suprabasal_PMC ("post-mitotic") | 1.8 | 3.1 | 4.7 | 2.4 | 3.1 | 2.4 | 2.5 | 2.6 | 7.2 |
| Limbus_suprabasal_eTAC_ConjFate | 0.2 | 0.4 | 1.6 | 0.7 | 2.2 | 0.7 | 0.6 | 0.3 | 4.7 |
| Limbus_suprabasal_eTAC_CorFate | 0.1 | 0.2 | 1.8 | 0.2 | 0.2 | 0.4 | 0.2 | 0.1 | 1.2 |
| Corneal_superficial_TDC | 0.3 | 0.7 | 1.7 | 1.1 | 0.6 | 0.8 | 0.5 | 0.6 | 2.1 |

TK1 is the TAC marker of the authors' stage-model reference (Li DQ et al. 2021, PMID:33388438). Every G2/M gene puts the eTAC labels below the label the authors call post-mitotic. This is a snapshot: it shows the cells were not in the cycle at capture, not that they cannot divide (for example after injury).

**Effect on the mapping:** "eTAC" is not supported: fewer cells were cycling at capture than in the label the authors call post-mitotic. The conjunctival-leaning limbal state is consistent with the label. The requested *corneal limbal wing epithelial cell* does not fit (KRT12 is low). The requested *corneal limbus epithelial cell* covers them.

```verdict
step: annotation-check
date: 2026-12-08
verdict: >-
  partly as labelled; conjunctival-leaning limbal epithelium (IGFBP3 high,
  KRT12 and KRT13 low) between basal and suprabasal states, not transit
  amplifying (almost none cycling at capture: MKI67 0.2%, TK1 1.6%). Covered by the requested corneal limbus
  epithelial cell, not by the wing term.
confidence: med
confidence_reason: proliferation and KRT12 contrasts are clear; the conjunctival lean rests on IGFBP3 alone
assumptions: cap tissue field taken as sampling site
next: stop
next_reason: >-
  no separate request; map to corneal limbus epithelial cell once CL adds
  it (interim CL:0000240). Tell the authors that eTAC is not supported.
term: none; covered by requested corneal limbus epithelial cell (interim CL:0000240 stratified squamous epithelial cell)
class: new-term-needed
data: reports/ocular-surface/raw/limbal-annotation-check/3579_panel.csv
versions: cap-client 0.4.0 (cap expression); CAP project 1077 v3.0, datasets 3578, 3579 (and 3581 via the 023 check)
```
