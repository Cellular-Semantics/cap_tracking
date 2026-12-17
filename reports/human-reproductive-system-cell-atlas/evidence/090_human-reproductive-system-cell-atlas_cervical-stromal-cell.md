# 090_human-reproductive-system-cell-atlas_cervical-stromal-cell: cervical stromal cell

Evidence dossier, started 2026-11-19 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000499` stromal cell |
| Tracker's proposed mapping | cervical stromal cell |
| Tracker class | new-term-requested-by-curators |
| Action route | github_issue |
| Markers | PDGFRA, DCN, HOXA13, GATA2 |
| Rationale | No CL term for cervical stroma; currently the bare stromal cell term. PDGFRA/DCN/HOXA13/GATA2. |
| Tracker evidence | Atlas labels (3): L4:Mesen_CervixFibs; L4:Mesen_CervixFib_Fetal; L3:Cervix stroma \| Current mappings: CL:0000499 stromal cell (broad match) \| Location evidence: Mesen_CervixFibs [Organ_part=cervix:0.94 Vagina:0.06] \|\| Mesen_CervixFib_Fetal [Organ_part=uterus, cervix:0.33 uterus, cervix, vagina:0.29] \|\| Cervix stroma [Organ_part=uterus, cervix:0.32 uterus, cervix, vagina:0.28] |
| Tracker notes | priority: high \| HOXA13 supports a positional identity distinct from uterine stroma. \| location_check: consistent — The adult set is 94% Cervix by Organ; the fetal sets sit in cervix-containing blocks. |

## mapping-check — 2026-11-19

**Read as:** stromal fibroblasts of the uterine cervix. This comes from the
three atlas labels in the tracker evidence: `L4:Mesen_CervixFibs`,
`L4:Mesen_CervixFib_Fetal` and `L3:Cervix stroma`. "Mesen" is read as
mesenchymal and "Fibs" as fibroblasts. Markers are PDGFRA, DCN, HOXA13 and
GATA2. The organ-part breakdown places them in the cervix. Taken at face
value, one term, a cervical stromal cell or cervical fibroblast, fits all
three labels. The two `Fib` labels are fibroblasts by name, and `Cervix
stroma` is the coarser parent.

**Searches:** OLS4 serves CL 2026-11-13 and Ubergraph serves 2026-06-08. The
backend is named below.
- `exact` + `stemmed` (OLS4): `cervical stromal cell`, `stromal cell of cervix`,
  `fibroblast of cervix`, `cervical fibroblast`, `uterine cervix fibroblast`,
  `uterine stromal cell` → 0 hits each. The broad probe `cervix` (and
  `endocervix`, `ectocervix`) returned only epithelial terms: CL:0002535,
  CL:1001575, CL:1001587, CL:0002152, CL:0002244.
- `region`-style cohort (Ubergraph): no descendant of CL:0000499 stromal cell
  or of CL:0000057 fibroblast has text containing `cervi`. Under CL:0000499,
  text `uter` gives only CL:0002255 stromal cell of endometrium (through its
  broad synonym "stromal cell of uterus") and one prostate term.
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL, two
  queries: "fibroblast of the stroma of the uterine cervix, PDGFRA and DCN
  positive, HOXA13 positional identity" and "cervical stromal cell; connective
  tissue cell of the cervix of the uterus"). Hits were stroma of the
  endometrium, ovary and gut, plus CL:0002535 epithelial cell of cervix. There
  was no cervical stromal term.
- Confirmed in one `term` call (Ubergraph): CL:0000499, CL:0000057,
  CL:0002255, CL:0002535. None is obsolete.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000499 | stromal cell | is current | kept for `Cervix stroma` until a new term exists |
| CL:0000057 | fibroblast | under current | interim option for the two `Fib` labels only: narrower and true to the label name, but carries no location |
| CL:0002255 | stromal cell of endometrium | under current | rejected: `part of` UBERON:0002337 endometrial stroma and `capable of` decidualization. The cervix is not endometrium, and the tracker notes HOXA13 as positional identity distinct from uterine stroma. Its broad synonym "stromal cell of uterus" shows it is narrower than the uterus as a whole, not that it covers the cervix. |
| CL:0002535 | epithelial cell of cervix | other branch | rejected: epithelial, not stromal |

**Why this and not the nearest rival:** CL:0002255 is the only
reproductive-tract stromal term near the cervix. Its definition ties it to the
endometrium and to decidualization, so it does not fit cervical stroma. No CL
term places a stromal cell or fibroblast in the cervix. The fix is a new term
under CL:0000499, or under CL:0000057 if the request is framed as a fibroblast,
that is part of the uterine cervix stroma.

**Against the tracker:** agree with class `new-term-requested-by-curators` (my
`new-term-needed`) and with the proposed new term "cervical stromal cell". Two
additions. First, while the request is pending, the two `Fib` labels could
move from CL:0000499 to CL:0000057 fibroblast as a small interim gain.
Second, the request should decide between "stromal cell" and "fibroblast" as
the parent, because two of the three labels say fibroblast.

```verdict
step: mapping-check
date: 2026-11-19
verdict: new-term-needed; no CL term places a stromal cell or fibroblast in
  the uterine cervix. The current CL:0000499 stromal cell is the best existing
  term for Cervix stroma, and CL:0000057 fibroblast is a possible interim term
  for the two Fib labels.
confidence: med
confidence_reason: lexical, cohort and two semantic searches all found no
  cervical stromal term. The nearest rival (endometrial stroma) is excluded by
  its own definition. The labels have not been checked.
assumptions: annotation taken at face value
next: annotation-check
next_reason: a new-term request needs every step (DE against
  endometrial and vaginal stroma, HOXA13 detection)
term: none (proposed new term "cervical stromal cell"; interim CL:0000499
  stromal cell, or CL:0000057 fibroblast for the Fib labels)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```

## literature-check — 2026-12-10

Run ahead of the annotation check, which the mapping-check named next. That
needs expression data, and the atlas is not on CAP yet; the user decided
(CL 3903, round 1) to request anatomy-defined terms now and add markers
later. Backs the draft in `cl_term_requests/090_..._ntr.md`.

**Parent choice** (left open by the mapping-check): stromal cell
(CL:0000499), not fibroblast. CL's other organ stroma terms in the female
reproductive tract and prostate are direct children of CL:0000499
(CL:0002132 ovary, CL:0002255 endometrium, CL:0002622 prostate). The NTR
offers fibroblast as an alternative for CL editors. Label "stromal cell of
cervix" follows CL:0002535 epithelial cell of cervix. A re-check in OLS4
(2026-12-10) still finds no cervical stromal term; UBERON has no cervical
stroma term, so the logical definition uses UBERON:0000002 uterine cervix.

**Atlas Supplementary Table 2** (Cohen et al. 2026,
doi:10.64898/2026.06.10.731198): `Mesen_CervixFibs`, L3 "Cervix stroma",
positive PDGFRA, DCN, HOXA13, GATA2; negative RERGL, MCAM, MYH11, FOXF1.
`Mesen_CervixFib_Fetal` is under the same L3, with no markers. Vaginal
stroma in the same table is FOXF1+ and HOXA13−.

| Claim | Evidence | Reference |
|---|---|---|
| Part of the uterine cervix | atlas organ-part split only (rank 4); no spatial study found | atlas |
| Main cell of a collagen-rich stroma that remodels in pregnancy | reviews (human) | Shi et al. 2020, PMID:32549767; Tantengco and Menon 2020, PMID:33049595 |
| PDGFRA, DCN, HOXA13 | atlas annotation; left out of the definition (Maria, 2026-12-10) | doi:10.64898/2026.06.10.731198 |
| HOXA13 as the cervical positional marker | NOT supported: Taylor et al. 1997 (abstract only; full text unreachable) put adult Hoxa11 in uterus and cervix and Hoxa13 in the upper vagina, same pattern stated for human; later reviews say cervix and vagina | Taylor et al. 1997, PMID:9408238; Cunha et al. 2017, PMID:29053991 |

**Gaps:** no single-cell or spatial study of healthy human cervical stroma
was found in ASTA. GATA2 was not searched for in the literature and is left out. The
atlas's HOXA13+ cervix / HOXA13− vagina pattern is the reverse of Taylor
et al. 1997 (Hoxa13 in the upper vagina); the HOXA13 marker is provisional
and flagged for the vaginal request.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported for an anatomy-based term with no marker sentence; the
  location and function claims rest on human reviews. Markers are left out
  until the annotation check (HOXA13 conflicts with Taylor et al. 1997).
confidence: med
confidence_reason: no primary single-cell or spatial study of human cervical
  stroma was found; the HOXA13 marker rests on the atlas table alone, and
  Taylor et al. 1997 (abstract) places Hoxa13 in the upper vagina, not the
  cervix.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check PDGFRA, DCN and HOXA13 against the
  vaginal and uterine stroma labels, test FOXF1 as the cervix-vagina
  separator, and check that the fetal label belongs here.
term: none (proposed new term "stromal cell of cervix" under CL:0000499;
  interim CL:0000499 stromal cell)
class: new-term-needed
data: none (literature and atlas Supplementary Table 2 only)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```

## Note — 2026-12-10: Uberon request

Filed as CL #3925 on 2026-12-10. Uberon has no cervical stroma term, so the
logical definition uses part_of UBERON:0000002 uterine cervix. Maria filed
obophenotype/uberon#3833 "stroma of uterine cervix" the same day (precedent:
endometrial stroma UBERON:0002337, ovary stroma UBERON:0006960, prostate
gland stroma UBERON:0004184). When it gets an id, the CL term's logical
definition can move to part_of that term, as CL:0002255 does with endometrial
stroma. The cervical smooth muscle request (094) can use it too.

## annotation-check — 2026-12-17

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `52cb43d`, folder
`projects/HCA_reproductive_atlas_v1`). DE against the uterine and vaginal
stroma and per-gene detection still wait for CAP.

**The CL term.** CL #3925 was closed by PR #3926 (merged 2026-12-10). The
term is CL:0020146 "stromal cell of cervix" in `cl-edit.owl` (CL master);
not yet in OLS4 (checked today). Equivalent to stromal cell (CL:0000499)
and part_of uterine cervix (UBERON:0000002, checked in OLS4). Definition:
part of the uterine cervix; main cell of the collagen-rich cervical stroma
that remodels in pregnancy (Shi 2020; Tantengco and Menon 2020). Exact
synonym "cervical stromal cell"; related synonym "cervical fibroblast"
(atlas). Comment: annotated as 'Cervix stroma' in the atlas. No markers.

**Where the cells come from** (`h5ad_obs/obs.categoricals.parquet`; extract in `data`):

| | Mesen_CervixFibs (adult) | Mesen_CervixFib_Fetal |
|---|---|---|
| Cells, donors | 452; 426 from 2 cervix donors, 26 from vaginal biopsies | 11,916; 26 donors |
| Dataset | Guo 2023 426 (cervix biopsies, age bin 35-65); Li 2021 B 26 (vagina, age 55) | Lorenzi 2025 11,889; Garcia-Alonso 2022 27 |
| Organ_part | cervix 426, Vagina 26 | uterus+cervix 3,899; uterus+cervix+vagina 3,512; cervix+vagina 1,988; Vagina 907; uterus+cervix+upper vagina 718; uterus 639; other 253. No cervix-only sample. |
| Stage | Adult, all control | Fetal, 7.4-21 pcw; 60% at 12-13 pcw, 30% at 18-21 pcw |

**What the source atlases called the same cells**
(`h5ad_obs/coannotation_HCAfine_x_author.csv`, `cas.json`
transferred annotations, `notes/SUBATLAS_CONCORDANCE.md`):

| Lorenzi 2025 label | Cells in Mesen_CervixFib_Fetal | Share of the Lorenzi label that lands here |
|---|---|---|
| Cervix/Vagina Lig (ligament) | 5,640 (47%) | 73% of 7,698 |
| Cervix Mese (mesenchyme) | 3,377 (28%) | 41% of 8,232; 52% (4,253) went to Mesen_UterusFibs_Fetal |
| Cervix/Upper Vagina SmMu (smooth muscle) | 880 (7%) | 8% of 11,093 |
| Uterus Lig 587, Upper Vagina Mese 310, Uterus Mese 247, Lower Vagina Mese 207, Uterus SmMu 167, Urogenital Sinus Lig 152, other | 1,672 (14%) | |

The adult label has no author label: Guo 2023 and Li 2021 have no
author column in the h5ad. Guo 2023 called its cervical fibroblasts DCN+
COL1A1+ COL3A1+ (Guo et al. 2023, doi:10.1002/ctm2.1219, main text).

What this adds:

- **The fetal label is mostly not cervical stroma in the sense of the CL
  definition.** Lorenzi et al. 2025 split each fetal organ's mesenchyme into
  inner mesenchyme touching the epithelium ("Mese") and outer ligament
  mesenchyme ("Lig", PTGER3+), with a smooth muscle layer between them
  (Lorenzi et al. 2025, doi:10.1038/s41586-025-09875-2, Supplementary Note 1
  and main text). Nearly half of `Mesen_CervixFib_Fetal` is Lorenzi's
  cervix/vagina ligament, outside the smooth muscle layer. The atlas keeps
  ligament apart for the uterus (`Mesen_UterusLig_Fetal`) and tube
  (`Mesen_FallopianLig_Fetal`), but not for the cervix. So the fetal label
  pools inner cervical mesenchyme, cervicovaginal ligament mesenchyme and
  some smooth muscle, and its Organ_part never isolates the cervix.
- **Only 41% of Lorenzi's cervical mesenchyme is in this label;** more went
  to the uterine fetal fibroblast label. Lorenzi themselves say the uterus
  and cervix have a highly similar cell make-up up to 21 pcw.
- **Early cells are not cervix.** 243 cells at 7.4-11 pcw are mostly
  Lorenzi "Urogenital Sinus Lig" (152). Lorenzi place the start of the
  Müllerian organ split at about 9-10 pcw.
- **HOXA13 now has fetal and adult support as a cervix-versus-uterus
  marker.** Lorenzi: cervical mesenchyme is told apart from uterine
  mesenchyme by HOXA13, and HOXA13 is up in "cervicovaginal mesenchyme";
  but HOXA13 is also in urogenital sinus and lower vaginal mesenchyme. HECA
  (Marečková et al. 2024, doi:10.1038/s41588-024-01873-w) reports
  "mesenchymal HOXA13+" cells in endometrial samples as likely cervical
  contamination. So HOXA13 separates cervix from uterus, not cervix from
  vagina. The atlas lists adult vaginal stroma as HOXA13−, which conflicts
  with Lorenzi's HOXA13+ fetal lower vaginal mesenchyme. The earlier
  conflict with Taylor et al. 1997 is eased for the uterus side only.
- **Those HECA "HOXA13" cells are not in the cervix label.** The 203 cells
  HECA called `HOXA13` sit in endometrial stroma labels (189 in
  `Mesen_EndoStromalFib_Prolif`), not in `Mesen_CervixFibs`.
- **FOXF1 negative fits.** Lorenzi: FOXF1 and FENDRR mark lower urogenital
  sinus and lower vaginal mesenchyme. The atlas has FOXF1 negative for
  cervix stroma and positive for vaginal stroma (`media-4.xlsx`).
- **Adult location is firm but thin.** 426 of 452 cells are from two cervix
  biopsies of two donors. The preprint says interstitial fibroblasts are
  the most abundant mesenchymal cells in the cervix and keep organ HOX
  patterns in adults (Supplementary Note, `media-1.txt`). That backs the
  "main cell of the cervical stroma" sentence at atlas level. No cervix
  spatial sample is in the spatial table (`media-3 (2).xlsx` sheet C),
  although the preprint shows a Xenium endocervix section (donor D72).

**Atlas markers** (`media-4.xlsx` sheet B; same in
`cell_type_annotations.json` and `cas.json`):

| Label | Positive | Negative | Description |
|---|---|---|---|
| Mesen_CervixFibs | PDGFRA, DCN, HOXA13, GATA2 | RERGL, MCAM, MYH11, FOXF1 | none |
| Mesen_CervixFib_Fetal ("Fetal cervical fibroblast") | none | none | none |
| Mesen_VaginaFibs (for contrast) | PDGFRA, DCN, FOXF1 | RERGL, MCAM, RGS5, HOXA13, EMX2 | none |

Markers do not conflict with the merged definition, which has none.

**Other atlas-file points.**
- In the h5ad the fetal cells have `celltype_HCA` and
  `celltype_HCA_ontology_level3` = "unknown" (93% of all fetal cells). The
  "Cervix stroma" L3 for the fetal label comes only from the tables
  (`media-4.xlsx`, `cell_ontology_mapping.xlsx`).
- L2 is spelled "fibroblast" for the fetal row and "fibroblasts" for the
  adult row, which forks "Cervix stroma" in two
  (`notes/SOURCE_RECONCILIATION_for_authors.md`, item A). Also
  `Mesen_CervixFib` (Table 2A) vs `Mesen_CervixFibs` (2B, h5ad).
- `reports/research_priorities.tsv` (P4) says `Mesen_CervixFibs` comes from
  the atlas's own new data. Wrong: it is Guo 2023 and Li 2021 B, both
  published. `reports/cl_new_term_candidates.tsv` gives 24,736 cells, which
  double counts (the L3 total is 12,368 in `cas.json`).
- LDSC (`media-6.xlsx` sheet B): fetal "Cervix_stroma" has nominal p of
  0.014 for uterine fibroids and 0.015 for heavy menstrual bleeding, q ≥ 0.1.
  Not significant.

**Nothing for this item in:** `media-5.xlsx`, `media-7.xlsx`, `planning/`,
`traversal_output/` (no per-type folder; papers JSON only repeat the
preprint), `notes/EVIDENCE_COVERAGE_AUDIT.md`, `reports/FIELD_PROVENANCE.md`,
`reports/cl_mapping_revisions.tsv`, `inputs/ASTA_reports`.

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported in part; the adult label is cervical stroma (two cervix
  biopsies, DCN+ fibroblasts), and fetal and adult sources back HOXA13 as a
  cervix-versus-uterus marker. The fetal label is mixed - 47% is Lorenzi's
  cervicovaginal ligament mesenchyme outside the smooth muscle layer - so it
  is a weaker fit for a term defined as part of the cervix. The expression
  part of this step is still to do.
confidence: med
confidence_reason: >-
  Adult evidence is two donors only; fetal samples never isolate the cervix;
  the ligament reading rests on Lorenzi's author labels, and no expression
  data was looked at.
assumptions: Atlas-reporter's label-match tables taken as correct; Lorenzi
  labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check PDGFRA, DCN, HOXA13, GATA2 and FOXF1
  against the uterine and vaginal stroma labels, check PTGER3 in the fetal
  label, and decide whether the fetal label maps to CL:0020146 or stays on
  CL:0000499.
term: none (CL:0020146 stromal cell of cervix, from CL issue 3925, is in
  CL's development version, not yet in OLS4; interim CL:0000499 stromal
  cell)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/090_human-reproductive-system-cell-atlas_cervical-stromal-cell/
versions: Atlas-reporter commit 52cb43d; CL edit file (master, 2026-12-17); OLS4 MCP
```


## CELLxGENE availability — 2026-12-17

Checked the 22 source papers in Atlas-reporter's `paper_corpus.json`, and
the atlas's own source datasets, against the public CELLxGENE Discover
catalogue (curation API, 414 collections), by DOI and by title. No new
verdict; nothing here changes the CL term.

Nothing on CELLxGENE covers this item: its source data (Lorenzi 2025, Guo 2023)
is not there, so no marker check can be done on CELLxGENE.

Not on CELLxGENE: Lorenzi 2025 (developing reproductive tract), Marečková
2024 (endometrial cell atlas), Li 2021 (vagina), Guo 2023 (cervix), Huang
2023, Tan 2022, Wang 2020, the other endometrium studies, and the atlas
preprint itself. Tabula Sapiens (collection e5f58829) has a uterus dataset
but no cervix or vagina tissue.
