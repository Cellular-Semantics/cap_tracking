# 200_ocular-surface_fetal-keratocytes: Fetal Keratocytes

Evidence dossier, started 2026-12-07 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3578 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3578/label/985659 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0002363` keratocyte |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | COL1A1, COL1A2, COL5A1, COL11A1, SPARC, COL14A1, COL5A2, COL3A1, OGN, THBS2 |
| Canonical markers | KERA |
| Synonyms | corneal fibroblast, corneal keratocyte |
| Rationale | 99.8% corneal stroma keratocytes I+98.2% corneal stroma keratocytes II+99.7% corneal stroma keratocytes III+35.2% endothelial progenitors+15.3% fibroblasts I+29.6% fibroblasts III+99.3% keratocytes I+99.6% keratocytes II+99.8% keratocytes III+99.4% keratocytes IV+31.7% Limbal stroma+89.8% neural crest+18.9% proliferating cells+27.1% proliferating epithelial progenitors+80.8% proliferating progenitors+92.5% proliferating progenitors I+97.5% proliferating progenitors II+98.4% proliferating progenitors III+82.9% red blood cells+100% ciliary margin from Lako fetal dataset |
| Tracker notes | reports/triage/2026-12-07_ocular-surface.candidates.tsv T001: From the HCA exact-CL coverage report (branch cl-coverage-reports, section 4.3, corneal stroma / fibroblast). Mapped to keratocyte; CL has no fetal keratocyte or keratocyte precursor term. CAP rationale pools Lako fetal keratocyte clusters with proliferating progenitors, neural crest, ciliary margin and red blood cell clusters; top markers are generic collagens. Check whether this is one cell type before any new-term request. |

## mapping-check — 2026-12-07

**Read as:** keratocytes (corneal stromal fibroblasts) sampled at a fetal
stage, from the label, the synonyms (corneal fibroblast, corneal keratocyte),
the canonical marker KERA and the collagen-rich marker list. The tissue
(ocular surface, corneal stroma) comes from the atlas. Stage (fetal) is a
validator. The rationale's pooled clusters (proliferating progenitors, neural
crest, ciliary margin, red blood cells) were noted but not acted on: whether
they belong is an annotation question.

**Searches:** `exact` and `stemmed` (onto-query 0.4.0, OLS4 backend) on
keratocyte, corneal fibroblast, corneal stromal cell, keratocyte precursor,
periocular mesenchyme, corneal stroma, corneal mesenchymal, neural crest
derived fibroblast, neural crest cell, fetal fibroblast. Only keratocyte
(label), corneal fibroblast (exact synonym of keratocyte), neural crest
derived fibroblast and neural crest cell matched; every precursor, stromal
and fetal wording returned nothing. `alt-names` answered nothing new. OLS4
children: keratocyte has no subclasses. Semantic search (OLS4 MCP,
`llama-embed-nemotron-8b_pca512`, 3 queries on the biology: neural-crest
keratocyte precursor of fetal corneal stroma; periocular mesenchyme giving rise
to corneal stroma and endothelium; limbal stroma fibroblast) found no keratocyte
precursor or fetal corneal stromal term. `oq term` and `oq release` could not
run: Ubergraph was blocked by the sandbox firewall. Subsumption below is read
from OLS4's ancestor lists, not from `subsumed_by`.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0002363 | keratocyte | is current | chosen: label, synonyms and KERA fit the definition; definition has no stage limit, so fetal keratocytes are keratocytes |
| CL:0000005 | neural crest derived fibroblast | direct parent of current | rejected: broader; nothing in the row argues against the corneal stroma location |
| CL:2000070 | optic choroid fibroblast | sibling of current | rejected: choroid, not cornea |
| CL:0002550 | fibroblast of the conjunctiva | other branch (under fibroblast) | rejected: conjunctiva, not corneal stroma |
| CL:0000134 | mesenchymal stem cell | other branch | rejected: would fit only the pooled progenitor clusters, not the label |
| CL:0011012 | neural crest cell | other branch | rejected: fits only the pooled neural crest cluster, not the label |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch | rejected: epithelial lineage |

**Why this and not the nearest rival:** keratocyte is the most specific term
whose definition (corneal stroma fibroblast, collagen I/V and keratan sulfate)
matches the label and KERA. Its parent, neural crest derived fibroblast, only
loses the location.

**Against the tracker:** disagree with class `new-term-needed`. Read at face
value, "Fetal Keratocytes" are keratocytes. CL has no fetal keratocyte or
keratocyte precursor term, but the label does not ask for one, and CL does not
usually add a stage-only subtype. A new term is warranted only if the cells
turn out to be something other than keratocytes, such as a periocular
mesenchyme/keratocyte precursor population. The pooled progenitor and neural
crest clusters in the rationale hint at that. Only an annotation check can
show it. The tracker has no proposed term to compare.

```verdict
step: mapping-check
date: 2026-12-07
verdict: >-
  correct-mapping; CL:0002363 keratocyte is the current term and the most
  specific CL term that fits the label at face value
confidence: med
confidence_reason: >-
  lexical and semantic search agree that no finer keratocyte term exists;
  oq term (Ubergraph) could not run, so subsumption was read from OLS4
  ancestors only
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  the mapping is right if the label is; the new-term case rests on the
  label pooling keratocyte precursors, neural crest, proliferating
  progenitors and red blood cells, which only an annotation check can test
  (skill default for correct-mapping is stop; continued because this is a
  new_term work item and triage asked whether this is one cell type)
term: CL:0002363 keratocyte
class: correct-mapping
data: none (ontology queries only)
versions: >-
  onto-mapping 0.5.0 (onto-query 0.4.0, OLS4 backend; Ubergraph blocked);
  OLS4 MCP llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-07

**Question:** is "Fetal Keratocytes" one cell type, and is it keratocytes?
Triage flagged that CAP's rationale pools keratocyte clusters with
progenitor, neural crest, ciliary margin and red blood cell clusters.

**Version:** `cap-current-dataset` confirmed dataset 3578 (project 1077,
v3.0) is current. Label 985659 has 82,178 cells.

### obs context (full obs, 815,769 cells, via `remote-h5ad-obs`)

- **Studies:** chen_fetal 44,146 (10x multiome); lako_fetal_GSE155683
  33,732; adult and child studies 4,300 (chen_cornea 2,632, chen_limbus
  1,070, chen_sclera 365, others ≤157).
- **Stage:** 80,946 fetal (11–23 weeks post-fertilization); **1,232
  postnatal** (newborn to 86 years), despite the label's name.
- **Tissue:** corneo-scleral junction 40,859 (almost all chen_fetal);
  ocular surface region 33,764 (Lako fetal); cornea 7,083; sclera 374;
  substantia propria of cornea 83.
- **Original clusters (`published_annotation`):** 57,184 cells (69.6%) have
  none. The rationale describes only the Lako part. Of the 24,994 cells with
  a published cluster: keratocyte clusters 17,487 (70%), neural crest 2,651
  (11%), fibroblasts and limbal stroma 2,233 (9%), proliferating clusters
  1,886 (8%), other 737 (3%: endothelial progenitors 536, red blood cells
  58, mesoderm 46, and a few epithelial, immune, nerve and melanocyte
  cells). The "100% ciliary margin" in the rationale is **one cell**.
- The rationale's percentages are the share of each Lako cluster that went
  into this label, not the share of this label. They make the pooling look
  bigger than it is: non-keratocyte Lako clusters are about 9% of the label.

### Per-gene detection (`cap-gene-expression`, % of cells detected)

| Label | n | KERA | LUM | COL1A1 | PTGDS | ALDH3A1 | ANGPTL7 | CD34 | MKI67 | TOP2A | HBB | SOX10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fetal Keratocytes | 82,178 | 87.0 | 97.7 | 99.1 | 13.9 | 1.1 | 2.8 | 37.5 | 6.4 | 10.6 | 5.4 | 0.2 |
| Corneal Stromal Keratocytes | 116,942 | 87.5 | 93.0 | 36.3 | 98.6 | 89.6 | 96.3 | 40.5 | 0.1 | 0.7 | 0.4 | 0.1 |
| Fetal Fibroblasts | 7,244 | 37.6 | 91.7 | 99.5 | 15.4 | 1.2 | 1.6 | 4.4 | 6.3 | 13.3 | 4.3 | 0.9 |
| Limbus/Sclera Fibroblasts - C1 | 108,407 | 29.9 | 79.6 | 75.3 | 60.0 | 6.6 | 50.6 | 22.6 | 1.1 | 2.8 | 2.3 | 0.2 |

Within Fetal Keratocytes, by study: KERA is 96.8% in lako_fetal and 84.8%
in chen_fetal, but only 35.9% in chen_cornea and 21.5% in chen_limbus
(the postnatal studies).

### DE against siblings (`cap-degs --vs`, on-demand, both directions)

- **vs Fetal Fibroblasts** (score): COL14A1, COL11A1, COL24A1, **KERA**,
  SERPINF1, FNDC1, CPXM2, ITGA11, POU3F3, IRX2; by logFC also **CHST6**,
  IRX1. Fetal Fibroblasts' own side: NR2F1, ALDH1A2, CYP26A1, GATA3, HEY1/2,
  BMP5, SCARA5. These are two distinct populations.
- **vs Limbus/Sclera Fibroblasts - C1** (score): COL11A1, COL5A2, COL24A1,
  COL1A1, **KERA**, COCH, DCC; by logFC also **CHST6**. C1's side: APOD,
  PTGDS, ANGPTL7, MYOC, SAA1/2, IL33.
- **vs Corneal Stromal Keratocytes (adult)** (score): COL1A1, OGN, VCAN,
  FNDC1, EGFL6, SOX11, POSTN, DLK1. The logFC top is a ~26–30 ceiling block
  (includes HBA2, HBG1, GPC3, DLK1, PROM1); read with care. The adult side:
  APOD, PTGDS, ANGPTL7, ALDH3A1, SOD3, MT2A, SAA1, AKR1C1/2/3.
- **vs rest:** generic collagens (COL1A1, COL1A2, COL5A1, COL11A1, COL3A1),
  matching CAP's marker evidence.

### Reading

1. **Mostly one population, and it is keratocyte lineage.** KERA is detected
   in 87% of cells, as often as in adult keratocytes. KERA and CHST6 separate
   it from the fetal and limbal/scleral fibroblast labels. Fetal
   Fibroblasts carry a different programme (NR2F1, ALDH1A2, GATA3, HEY1/2).
2. **It is an immature stage, not mature keratocytes.** The genes that most
   separate adult keratocytes in this atlas (PTGDS, ALDH3A1, ANGPTL7) are
   detected in ≤14% of these cells against ≥89% in adult keratocytes. These
   cells instead carry developmental and matrix genes (SOX11, DLK1, VCAN,
   POSTN) and high COL1A1.
3. **Contamination is small.** Proliferation (MKI67 6.4%, TOP2A 10.6%) is the
   same as in Fetal Fibroblasts, so it reads as fetal growth rather than a
   pooled progenitor population. HBB is 5.4%: some red cell or ambient
   signal. SOX10 is 0.2%, so the "neural crest" Lako cluster is not
   SOX10-positive neural crest. It is most likely early stromal mesenchyme.
   Non-keratocyte Lako clusters are about 9% of the label.
4. **A CAP-side problem, not a CL one:** 1,232 postnatal cells (1.5%) are in
   a label called Fetal, and they mostly lack KERA. Worth a note to the CAP
   curators; it doesn't change the mapping.

**What this means for the new-term question:** the mapping check's
assumption holds. The label is what it says: keratocytes, at a fetal stage.
CL:0002363 keratocyte fits on lineage, location (corneal stroma; the Chen
fetal "corneo-scleral junction" samples still express KERA at 85%) and
collagen secretion. A new term would be for an **immature or developing
keratocyte** that lacks the mature keratocyte programme. Whether that is
an established cell type, and how others name it, is a literature question.
The gene functions above (e.g. CHST6 and keratan sulfate) are not yet cited
and must be checked at the literature step before any of this leaves the repo.

```verdict
step: annotation-check
date: 2026-12-07
verdict: >-
  label sound; mostly one keratocyte-lineage population (KERA 87%, KERA and
  CHST6 separate it from fetal and limbal/scleral fibroblasts) at an immature
  stage that lacks the adult keratocyte programme (PTGDS, ALDH3A1, ANGPTL7
  ≤14% vs ≥89% in adult keratocytes); non-keratocyte clusters about 9% and
  1,232 postnatal cells (1.5%) mislabelled as fetal
confidence: med
confidence_reason: >-
  expression, sibling DE and obs agree; 70% of cells have no published
  cluster so purity was judged by expression, not by cluster; gene functions
  not yet cited
assumptions: none
next: literature-check
next_reason: >-
  CL:0002363 keratocyte holds; a new term for an immature (fetal) keratocyte
  is only warranted if the literature recognises it as a distinct type with
  defining features, which this step cannot settle
term: CL:0002363 keratocyte
class: correct-mapping
data: >-
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/obs_3578.parquet,
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/expression.csv,
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/degs_FK_vs_Fetal_Fibroblasts_.csv,
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/degs_FK_vs_Corneal_Stromal_Keratocytes_.csv,
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/degs_FK_vs_Limbus_Sclera_Fibroblasts___C1_.csv
versions: >-
  cap-client 0.4.0 (cap-tools 0.4.1); h5ad-obs 0.3.1 (remote-h5ad-obs 0.3.3);
  CAP dataset 3578 v3.0
```

## literature-check — 2026-12-07

**Questions:** (1) Is an immature or fetal keratocyte recognised as a
distinct cell type, and under what name? (2) Do the genes the annotation
check relied on mean what it assumed? (3) What did the source authors call
these cells?

**Searches:** Semantic Scholar via Asta (relevance and snippet search) on
fetal keratocytes, keratocyte precursors, keratoblasts, periocular
mesenchyme to keratocyte differentiation, and keratocyte crystallin onset.
Full text of Collin et al. 2021 from Europe PMC (PMC8343164). The CL GitHub
tracker was searched for "keratocyte" and "keratoblast": no new-term request
exists (only closed issues #1942 and #2244, on the keratocyte definition
text). OLS4 search for "keratoblast" in CL: no term.

### Findings

1. **The developmental stage has a name: keratoblast.** Neural crest cells
   that migrate into the developing stroma "become keratoblasts".
   Keratoblasts "are the major cells that synthesize the molecular
   components of the embryonic corneal stroma. They continue to
   proliferate, and differentiate into keratocytes". This is described in
   chick, and the review says the mammalian sequence is comparable, with no
   primary stroma (Chen, Mienaltowski & Birk 2015, Exp Eye Res,
   doi:10.1016/j.exer.2014.08.001, PMID 25819456). CL has no keratoblast
   term (OLS4, this session).
2. **Embryonic keratocytes are not yet terminally differentiated.**
   Late-stage embryonic keratocytes moved into earlier embryos dedifferentiated
   into several neural crest derivatives (chick; Lwigale, Cressy & Bronner-Fraser
   2005, Dev Biol, doi:10.1016/j.ydbio.2005.09.046, PMID 16263107).
3. **KERA starts early.** In mouse, keratocan is expressed from E13.5 in
   periocular mesenchyme migrating toward cornea and sclera, and is
   restricted to corneal keratocytes by E18.5 (Liu et al. 1998, J Biol
   Chem, doi:10.1074/jbc.273.35.22584, PMID 9712886). This fits KERA in 87%
   of these fetal cells.
4. **The crystallin programme comes later.** ALDH3A1 is undetectable in
   embryonic rat and mouse eyes and rises sharply in the cornea around
   postnatal days 9–14, at eye opening (Vasiliou et al. 2013, Chem Biol
   Interact, doi:10.1016/j.cbi.2012.10.026, PMID 23159885). This fits ALDH3A1
   in 1.1% of these cells against 89.6% in adult keratocytes. Rodent data;
   no human timing was found.
5. **The marker set used in step 3 is the standard keratocyte set.**
   Keratocytes are enriched in keratocan and lumican, the corneal crystallin
   ALDH3A1 and PGD2 synthase (PTGDS), and express CHST6, a sulfotransferase
   in keratan sulfate synthesis (Dos Santos et al. 2019, IOVS,
   doi:10.1167/iovs.19-27008, PMID 31310658). In development, PAX6 is lost
   and CD34 gained as neural crest cells become quiescent keratocytes
   (Volatier, Cursiefen & Notara 2024, Cells, doi:10.3390/cells13020163,
   PMID 38247854).
6. **The source authors call these cells keratocytes.** In the Lako fetal
   data, stromal clusters were "easily identified" by KERA, LUM, TGFBI and
   THBS1. Corneal stroma keratocytes "expand from 10 to 18 PCW before
   consolidating into two clusters at midgestation", and the multiple
   clusters reflect "various states of maturation and proliferation". Neural
   crest and mesoderm clusters dominate at 10 PCW and are gone by 16 PCW,
   as cells move into the stroma and endothelium. Fetal annotations were
   partly transferred from the adult data by Seurat label transfer (Collin et
   al. 2021, Ocul Surf, doi:10.1016/j.jtos.2021.03.010, PMID 33865984,
   PMC8343164). The Chen fetal study (Baylor) source paper was not found;
   its labels are not in the CAP obs.

### Reading

- **Fetal Keratocytes are what the literature calls developing keratocytes.**
  The step-3 data fit point by point: KERA is on early (3), the crystallin
  programme is off (4), and some cells are still proliferating (1). The
  source authors use "keratocytes" for the whole series (6).
- **CL is missing a real developmental type: keratoblast.** It is named in
  the literature (1) and absent from CL. No one has requested it.
- **But this label is not cleanly "keratoblast".** The literature puts
  keratoblasts first, then keratocytes that still build the embryonic
  matrix. A 13–23 week fetal stroma likely holds both. The atlas lumps them,
  and the source authors chose "keratocytes". The mechanistic and timing
  evidence is mostly chick and rodent.
- **Conclusion for this row:** CL:0002363 keratocyte is the right mapping
  for the label as CAP holds it, so no CAP edit is needed. A new-term
  request for **keratoblast** (neural-crest-derived precursor of the
  keratocyte in the developing corneal stroma; proliferating; synthesises
  embryonic stroma matrix; develops into keratocyte) is supported by the
  literature and would fill a real CL gap. This label would at best be a
  partial user of it. Whether to file it is a curator's call.
- **CAP note, unchanged from step 3:** 1,232 postnatal cells sit in a label
  called Fetal Keratocytes.

```verdict
step: literature-check
date: 2026-12-07
verdict: >-
  correct-mapping stands; the literature treats these as developing
  keratocytes, and the source authors label them keratocytes. CL lacks the
  published developmental type "keratoblast" (no term, no existing request);
  a keratoblast new-term request is supported but only partly fits this label
confidence: med
confidence_reason: >-
  developmental papers and the source atlas agree; keratoblast and crystallin
  timing evidence is mostly chick and rodent; Chen fetal source paper not
  found
assumptions: >-
  human corneal development follows the chick/rodent keratoblast to
  keratocyte sequence, as the Chen 2015 review states for mammals
next: stop
next_reason: >-
  every step done; a curator decides whether to close the row as
  correct-mapping or turn it into a keratoblast new-term request
  (draft-github-issue), and whether to send CAP the postnatal-cells note
term: CL:0002363 keratocyte
class: correct-mapping
data: none (literature only)
versions: >-
  Asta Semantic Scholar MCP; Europe PMC REST full text; OLS4 MCP
```
