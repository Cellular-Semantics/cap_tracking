# 091_human-reproductive-system-cell-atlas_vaginal-stromal-cell: vaginal stromal cell

Evidence dossier, started 2026-12-10 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000499` stromal cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | PDGFRA, DCN, FOXF1, SRD5A2, FENDRR, GAP43 |
| Rationale | No CL term for vaginal stroma; currently the bare stromal cell term. PDGFRA/DCN/FOXF1. |
| Tracker evidence | Atlas labels (4): L4:Mesen_VaginaFibs; L4:Mesen_VaginaFibs_Upper_Fetal; L4:Mesen_VaginaFib_Lower_Fetal; L3:Vagina stroma \| Current mappings: CL:0000499 stromal cell (broad match) \| Location evidence: Mesen_VaginaFibs [Organ_part=Vagina:1.00 cervix:0.00] \|\| Mesen_VaginaFibs_Upper_Fetal [Organ_part=Vagina:0.55 uterus, cervix, vagina:0.27] \|\| Mesen_VaginaFib_Lower_Fetal [Organ_part=Gonad_and_extragonadal:0.96 Whole_tract:0.03] \|\| Vagina stroma [Organ_part=Vagina:0.58 uterus, cervix, vagina:0.21] |

## mapping-check — 2026-12-10

**Read as:** stromal fibroblasts of the vagina, adult and fetal. From the L3
label `Vagina stroma` and the L4 labels `Mesen_VaginaFibs` (adult, 100%
vagina by organ part), `Mesen_VaginaFib_Upper_Fetal` and
`Mesen_VaginaFib_Lower_Fetal` (spelling as in the atlas's Supplementary
Table 2). Upper and lower fetal vagina differ in origin (Müllerian and
urogenital sinus), but both are read as vaginal stroma. Annotation taken at
face value; the atlas is not on CAP.

**Searches** (OLS4, CL 2026-11-13):
- `vaginal stromal cell`, `vagina fibroblast` → 0 hits.
- Every CL term matching `vagina` / `vaginal` → only epithelial terms
  (CL:1001578 vagina squamous cell, CL:0000436 vaginal lubricant secreting
  cell) plus their generic parents.
- Children of CL:0000499 stromal cell (20) include organ stroma terms for
  ovary, endometrium, prostate, pancreas, thymus and bone marrow, none for
  the vagina.
- UBERON: UBERON:0000996 vagina; UBERON:0005205 lamina propria of vagina
  exists.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000499 | stromal cell | is current | kept as parent and interim mapping |
| CL:0000057 | fibroblast | under current | possible parent (labels say Fib); stromal cell chosen to match #3925 |
| CL:1001578 | vagina squamous cell | other branch | rejected: epithelial |

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed; no CL term places a stromal cell or fibroblast in
  the vagina. CL:0000499 stromal cell is the best existing term and the
  parent, as for stromal cell of cervix (CL 3925).
confidence: high
confidence_reason: lexical searches and the full list of CL vaginal terms
  and stromal-cell children show no vaginal stromal term.
assumptions: annotation taken at face value; upper and lower fetal labels
  read as states of one type
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1, user's decision).
term: none (proposed new term "stromal cell of vagina"; interim CL:0000499
  stromal cell)
class: new-term-needed
data: none (ontology queries only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Backs `cl_term_requests/091_..._ntr.md`. Maria's decisions (2026-12-10): no
marker sentence in the definition, as for cervical stroma; location
part_of UBERON:0000996 vagina, not lamina propria, because the atlas does
not state that its "Vagina stroma" excludes the adventitia (it does have a
separate "Vaginal Adventitial fibroblasts" population).

**Atlas Supplementary Table 2:** `Mesen_VaginaFibs` positive PDGFRA, DCN,
FOXF1; negative RERGL, MCAM, RGS5, HOXA13, EMX2. Fetal upper SRD5A2,
FENDRR; fetal lower SRD5A2, GAP43.

| Claim | Evidence | Reference |
|---|---|---|
| Part of the vagina | atlas organ-part split (rank 4) | atlas |
| Vaginal connective tissue is the lamina propria under the squamous epithelium and the adventitia outside the muscularis | histology, human | Hu et al. 2013, PMID:23915857 |
| FOXF1 in vaginal stroma | in situ hybridisation, fetal mouse only | Abler et al. 2011, PMID:21905163 |
| HOXA13 negative | contradicted: Taylor et al. 1997 (abstract) put Hoxa13 in the upper vagina, same pattern in human | PMID:9408238 |

**Gaps:** no study localising vaginal fibroblast subtypes in healthy human
tissue was found (one prolapse single-cell study, PMID:42939442, does not
localise them). The lower fetal label's location (96%
"Gonad_and_extragonadal" samples) needs checking.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported for an anatomy-based term with no marker sentence; the
  one location claim rests on human histology. Markers left out until the
  annotation check.
confidence: med
confidence_reason: the vaginal wall anatomy is well supported, but the
  atlas markers have weak or conflicting support (FOXF1 fetal mouse only;
  HOXA13 negative contradicts Taylor et al. 1997), and the cells' layer
  within the wall is not known.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, test FOXF1 and HOXA13 between the vaginal and
  cervical stroma labels, check whether the stroma is lamina propria (and
  so could use UBERON:0005205), and check the lower fetal label's samples.
term: none (proposed new term "stromal cell of vagina" under CL:0000499;
  interim CL:0000499 stromal cell)
class: new-term-needed
data: none (literature and atlas Supplementary Table 2 only)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```

## annotation-check — 2026-12-17

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `52cb43d`, folder
`projects/HCA_reproductive_atlas_v1`). DE against siblings and per-gene
detection still wait for CAP. Checked together with the vaginal smooth
muscle item.

**The CL term.** CL #3927 was closed by PR #3928 (merged 2026-12-15).
In CL's development file (`cl-edit.owl`, downloaded today) it is
CL:0020154 stromal cell of vagina; not yet in OLS4 (checked today).
Equivalent to CL:0000499 stromal cell and part_of UBERON:0000996 vagina, as
requested. The merged definition adds one sentence we did not ask for:
"Fibroblasts are the most abundant cell type of the human vaginal wall (Li
et al., 2021)", xref PMID:33397933. Synonyms: vaginal stromal cell (exact),
vaginal fibroblast (related, atlas DOI).

**Where the cells come from** (`h5ad_obs/obs.categoricals.parquet`;
extract in `data`):

| Atlas label | Cells | Dataset and donors | Stage | Organ_part |
|---|---|---|---|---|
| Mesen_VaginaFibs (adult) | 1,463 | Li 2021 B 1,456 (donor N3 1,388 = 95%; N5 28, N2 19, N4 11, N1 10); Guo 2023 7 | adult, postmenopausal, 55-64 y | Vagina 1,456; cervix 7 |
| Mesen_VaginaFibs_Upper_Fetal | 7,925 | Lorenzi 2025 7,747; Garcia-Alonso 2022 178 | 8.6-18 pcw, mostly 12-13 pcw | Vagina 4,339; uterus, cervix, vagina 2,141; uterus, cervix 587 |
| Mesen_VaginaFib_Lower_Fetal | 645 | Garcia-Alonso 2022 619, all one donor (F86); Lorenzi 2025 26 | 7.5 pcw (619 cells) | Gonad_and_extragonadal 619 (Organ = Ovary) |

**What the source atlases called the same cells**
(`celltype_Lorenzi2025` in the parquet; same numbers in
`h5ad_obs/coannotation_HCAfine_x_author.csv` and
`notes/SUBATLAS_CONCORDANCE.md`):

| Atlas label | Lorenzi et al. 2025 label (PMID:41407855) |
|---|---|
| Mesen_VaginaFibs_Upper_Fetal | Upper Vagina Mese 6,442 (81%); Upper Urogenital Sinus Mese 582; Lower Vagina Mese 267; Cervix Mese 242 |
| Mesen_VaginaFib_Lower_Fetal | 26 Lorenzi cells, none "Lower Vagina Mese" (UGS SmMu 4, Perivascular 3, ...) |
| Mesen_VaginaFibs (adult) | no source labels (Li 2021 has no author column) |

And the reverse: where Lorenzi's "Lower Vagina Mese" (3,228 cells) went in
this atlas: Mesen_CorpusSpongiosumFib_Fetal 1,505, Mesen_UGSFib_Lower 813,
Mesen_UGSFib_Upper 357, Mesen_VaginaFibs_Upper_Fetal 267,
Mesen_CervixFib_Fetal 207. None went to Mesen_VaginaFib_Lower_Fetal.

What this adds:

- **Upper fetal label is sound.** It is mostly Lorenzi's upper vaginal
  mesenchyme, which Lorenzi mapped by Visium (spatial mapping of "upper
  vagina mesenchymal cells" at 17 pcw; Lorenzi et al. 2025, PMID:41407855,
  Extended Data figure legends in the JATS).
- **Lower fetal label is not lower vaginal stroma.** 96% of its cells are
  from one 7.5 pcw gonad/extragonadal sample (Garcia-Alonso 2022 donor F86,
  FACS-sorted CD45+ and CD45- fractions, 308 and 311 cells). It holds none
  of Lorenzi's lower vaginal mesenchyme. Atlas-reporter reached the same
  view (`reports/research_priorities.tsv` P4; `reports/cl_mapping_triage.md`:
  "Split the group"). Whether a vagina exists to sample at 7.5 pcw needs a
  literature check before we say so to anyone.
- **The atlas has no clean lower vaginal fibroblast population.** Lorenzi's
  lower vaginal mesenchyme is spread over the corpus spongiosum and
  urogenital sinus fibroblast labels. So the atlas data do not support an
  upper/lower split for vaginal stroma. Overlap note: the urogenital sinus
  fibroblast labels (Mesen_UGSFib_Lower 813, Mesen_UGSFib_Upper 357) hold
  more of Lorenzi's lower vaginal mesenchyme than the vaginal labels do.
  That is the urogenital sinus fibroblast item (Courtney's); mention only.
- **Adult label is one donor, upper vagina, full thickness.** The Li 2021
  controls are "Full thickness (1 cm2) vaginal wall tissue biopsies ...
  from the pericervical region of the anterior vaginal cuff after
  hysterectomy" (Li et al. 2021, PMID:33397933, methods in
  `supplements/papers/10.1038_s41467-020-20358-y`). So the adult cells are
  upper vagina, from all layers. In the other four donors the fibroblasts
  went to Mesen_AdvFibs_PI16low instead (N2 1,173, N4 382, N5 216 cells;
  `tab2_out.txt`). The split between "Vagina stroma" and "Vaginal
  adventitial fibroblasts PI16 low" therefore follows donor, not layer. It
  says nothing about lamina propria vs adventitia, so keep part_of vagina,
  not UBERON:0005205 lamina propria of vagina.
- **"Most abundant" sentence.** Li et al. (2021) report fibroblasts as 55%
  of their cells (16 prolapse + 5 control donors). After the atlas
  re-annotated the 5 controls, the adult vaginal cells (21,583) are mostly
  pericytes (5,998) and vascular smooth muscle (2,950); fibroblasts are
  about 3,400 (Mesen_VaginaFibs 1,456, AdvFibs 1,794 + 178). The CL
  sentence is a correct quote of Li, but the atlas's own counts do not
  bear it out. Low priority; dissociated cell counts are weak evidence of
  tissue make-up either way.

**Atlas markers** (Supplementary Table 2B, `inputs/media-4.xlsx`; same in
`cell_type_annotations.json` and `cas.json`) against Lorenzi's markers
(PMID:41407855 main text and Supplementary Note):

| Label | Atlas markers | Lorenzi markers for the matching cells | Agree? |
|---|---|---|---|
| Mesen_VaginaFibs (adult) | + PDGFRA, DCN, FOXF1; − RERGL, MCAM, RGS5, HOXA13, EMX2 | (adult; not in Lorenzi) | EMX2 − fits Lorenzi's fetal upper vagina (EMX2 down). HOXA13 − conflicts: Lorenzi has HOXA13 up in cervicovaginal and lower vaginal mesenchyme |
| Upper fetal | SRD5A2, FENDRR | upper vagina: SRD5A2, GAP43, AR up; EMX2, FOXL2, LEPR down | **No: FENDRR is Lorenzi's lower marker** |
| Lower fetal | SRD5A2, GAP43 | lower vagina: SRD5A2, FENDRR, FOXF1, HOXA13, ISL1, GDF10 | **No: GAP43 is Lorenzi's upper marker** |

Lorenzi main text: "vagina (Müllerian-derived DLX5+TP63+ epithelium and
SRD5A2+GAP43+ mesenchyme, urogenital sinus-derived FOXA1+PRAC1+
epithelium and SRD5A2+FENDRR+ mesenchyme)". The atlas table has the upper
and lower fetal markers the wrong way round. The urogenital sinus
fibroblast rows (upper GAP43/TNC, lower FOXF1/FENDRR) match Lorenzi, so
this looks like a slip in the two vaginal rows.

**Origin caveat.** Lorenzi note that upper vaginal mesenchyme expresses the
upper urogenital sinus markers, and raise "the question that, unlike the
epithelium, which is surely derived from the Müllerian ducts, the
mesenchyme of the upper vagina might be derived by the urogenital sinus"
(Supplementary Note). So "upper = Müllerian" holds for vaginal epithelium,
not clearly for stroma. Another reason to keep CL:0020154 free of origin.

**Small atlas errors** (for the authors): the code is
`Mesen_VaginaFib_Upper_Fetal` in Supplementary Table 2 and
`Mesen_VaginaFibs_Upper_Fetal` in the h5ad; the adult code is
`Mesen_VaginaFib` in Table 2A and `Mesen_VaginaFibs` in 2B and the h5ad
(`notes/SOURCE_RECONCILIATION_for_authors.md`). "Vagina stroma" sits under
two L2 parents, "Stromal-interstitial fibroblasts" (adult) and
"Stromal-interstitial fibroblast" (fetal) (`notes/ANNOTATION_HIERARCHIES.md`).
Atlas-reporter errors (not the authors'): `cell_type_annotations.json`
gives the upper fetal label scope "adult" because of the Fib/Fibs
mismatch, and `research_priorities.tsv` says Mesen_VaginaFibs is the
atlas's own new data; it is Li 2021 (GSE151192).

**Nothing for this item in:** `media-5.xlsx` (macrophage and ILC DEGs
only), `media-6.xlsx` (GWAS/LDSC; vaginal labels not tested),
`media-7.xlsx` (scATAC; no vaginal samples), the spatial sample sheet of
`media-3 (2).xlsx` (no vaginal spatial samples), `planning/`,
`traversal_output/` (no vaginal per-type folder), and the other papers'
supplements (endometrium, myometrium, fallopian tube, fetal gonad papers
mention the vagina only in passing).

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported in part. The adult and upper fetal labels are vaginal
  stroma (adult from upper vagina, one main donor; upper fetal matches
  Lorenzi's upper vaginal mesenchyme). The lower fetal label is not
  vaginal stroma (a 7.5 pcw gonad sample), and the atlas has no clean
  lower vaginal fibroblast population. The atlas swaps the upper and lower
  fetal markers relative to Lorenzi. No change to CL:0020154 is needed.
confidence: med
confidence_reason: >-
  The label matches are strong (81% for the upper fetal label) and the
  sample metadata are clear, but no expression data was looked at and the
  adult label rests mostly on one donor.
assumptions: Atlas-reporter's parquet and label-match tables taken as
  correct; Lorenzi labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check FOXF1, HOXA13, FENDRR and GAP43 across
  the vaginal, cervical and urogenital sinus fibroblast labels, compare
  Mesen_VaginaFibs with the vaginal AdvFibs_PI16low cells donor by donor,
  and ask the authors about Mesen_VaginaFib_Lower_Fetal.
term: CL:0020154 stromal cell of vagina (from CL issue 3927, merged in
  PR 3928; in CL's development version, not yet in OLS4)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/091_human-reproductive-system-cell-atlas_vaginal-stromal-cell/
versions: Atlas-reporter commit 52cb43d; cl-edit.owl downloaded 2026-12-17; OLS4 MCP
```


## CELLxGENE availability — 2026-12-17

Checked the 22 source papers in Atlas-reporter's `paper_corpus.json`, and
the atlas's own source datasets, against the public CELLxGENE Discover
catalogue (curation API, 414 collections), by DOI and by title. No new
verdict; nothing here changes the CL term.

Nothing on CELLxGENE covers this item: its source data (Lorenzi 2025, Li 2021)
is not there, so no marker check can be done on CELLxGENE.

Not on CELLxGENE: Lorenzi 2025 (developing reproductive tract), Marečková
2024 (endometrial cell atlas), Li 2021 (vagina), Guo 2023 (cervix), Huang
2023, Tan 2022, Wang 2020, the other endometrium studies, and the atlas
preprint itself. Tabula Sapiens (collection e5f58829) has a uterus dataset
but no cervix or vagina tissue.
