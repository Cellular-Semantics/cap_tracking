# 079_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial: glandular epithelial cell of endometrial basalis

Evidence dossier, started 2026-12-10 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0009084` glandular epithelial cell of endometrium |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | PAX8, SLC6A2, CDH2, CYP24A1, WIF1 |
| Rationale | Counterpart of the functionalis term; the basalis is the regenerative compartment retained through menstruation. PAX8/SLC6A2/CDH2/CYP24A1 distinguish it. |
| Tracker evidence | Atlas labels (3): L4:Epi_EndoGlandBas; L4:Epi_EndoGlandBas_WIF1; L3:Endometrial basalis glandular epithelial \| Current mappings: CL:0009084 glandular epithelial cell of endometrium (broad match) \| Location evidence: Epi_EndoGlandBas [Organ_part=Endometrium:0.99 Whole_Uterus:0.00] \|\| Epi_EndoGlandBas_WIF1 [Organ_part=Endometrium:0.85 Whole_Uterus:0.15] \|\| Endometrial basalis glandular epithelial [Organ_part=Endometrium:0.89 Whole_Uterus:0.10] |

## mapping-check — 2026-12-10

**Read as:** glandular epithelial cells of the basal layer (basalis) of the
human endometrium. This comes from the L3 label `Endometrial basalis
glandular epithelial` and the L4 labels `Epi_EndoGlandBas` and
`Epi_EndoGlandBas_WIF1`; the WIF1 label is read as a subset of the same
type. Annotation taken at face value; the atlas is not on CAP, so no
expression data was looked at.

**Searches** (OLS4, CL 2026-11-13):
- `endometrial basalis` in CL → UBERON:0022355 basal layer of endometrium
  and UBERON:0002450 decidua (imported); no cell term.
- `endometrial gland epithelial cell` in CL → CL:0009084, CL:0002656,
  CL:4030042; none names a layer.
- `endometrial epithelial progenitor cell` in CL → no CL term (only
  UBERON:0022355). So there is no progenitor term to use as a parent or a
  rival.
- Children of CL:0009084 → CL:0002656 and CL:4030042 only.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0009084 | glandular epithelial cell of endometrium | is current | kept as the parent and interim mapping |
| CL:0002656 | glandular endometrial unciliated epithelial cell | under current | rejected: defined by histotroph secretion after ovulation, a functionalis role; the basalis does not take part in the secretory response |
| CL:4030042 | glandular endometrial multiciliated epithelial cell | under current | rejected: ciliated cells |

**Why this and not the nearest rival:** no existing term carries the
basalis location or its progenitor role. A layer-based term under
CL:0009084, part_of UBERON:0022355, covers all three labels and pairs with
the functionalis term (row 078, CL issue 3921).

**Against the tracker:** agree with class `new-term-needed` and the
proposed term "glandular epithelial cell of endometrial basalis". The term
should cover all basalis glandular epithelium, not only progenitors.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed; no CL term places a glandular epithelial cell in
  the basal layer of the endometrium, and CL has no endometrial epithelial
  progenitor term. CL:0009084 is the best existing term and the parent.
confidence: high
confidence_reason: lexical searches and the full child list of CL:0009084
  show no layer-specific or progenitor term; the UBERON layer term exists.
assumptions: annotation taken at face value; the WIF1 label treated as a
  subset of the same type
next: literature-check
next_reason: >-
  A new-term request needs every step. The annotation check needs
  expression data, and this atlas is not on CAP yet; the user decided
  (CL 3903, round 1) to request anatomy-defined terms now and add markers
  later, so the literature check runs first and the annotation check waits.
term: none (proposed new term "glandular epithelial cell of endometrial
  basalis"; interim CL:0009084 glandular epithelial cell of endometrium)
class: new-term-needed
data: none (ontology queries only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Run ahead of the annotation check, which waits for the atlas to reach CAP.
It backs the definition in `cl_term_requests/079_..._ntr.md` (not yet
filed).

**Claims and their support** (all human):

| Claim | Evidence | Reference |
|---|---|---|
| Cells are in the basalis glands | smFISH + Visium place SOX9 basalis (CDH2+) cells in the basalis glands (rank 1); immunostaining | Marečková et al. 2024, PMID:39198675; Valentijn et al. 2013, PMID:23847113; Nguyen et al. 2017, PMID:29040564 |
| Glands form a horizontal branching network next to the myometrium | 3D histological reconstruction (rank 1) | Tempest et al. 2020, PMID:32476144 |
| Retained at menstruation | review | Cousins et al. 2022, PMID:36304009 |
| Hold the progenitors the functionalis glands regrow from | mtDNA lineage tracing (rank 1); HECA | PMID:32476144; PMID:39198675 |
| Nuclear SOX9 and SSEA-1 | immunostaining of basal glands | PMID:23847113; PMID:36304009 |
| CDH2 at the gland bases | immunostaining, clonogenic assays | PMID:29040564 |

**Within-gland range:** N-cadherin+ SSEA-1− cells at the deep bases, and
N-cadherin− SSEA-1+ nuclear SOX9+ cells nearer the junction (Nguyen 2017;
Cousins 2022). The definition gives CDH2 only to cells at the gland bases.

**Caveats:** SOX9 is also in proliferative functionalis glands, and HECA's
"SOX9 functionalis I" state also expresses CDH2, so the layer rests on
location. The atlas markers PAX8, SLC6A2, CYP24A1 and WIF1 found no
published support as basalis markers in snippet searches of HECA,
Garcia-Alonso 2021 and Fitzgerald 2026 (PMID:42276064). Fitzgerald also
notes that biopsies rarely reach the deep basalis, so the CDH2+ cells are
under-sampled in most single-cell atlases.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; every claim in the 079 draft definition (location,
  gland architecture, retention, progenitor role, SOX9, SSEA-1 and CDH2) has
  published human evidence. The atlas's own markers are not supported and
  are left out.
confidence: high
confidence_reason: location and lineage rest on smFISH, Visium, 3D histology
  and lineage tracing in human tissue; each was checked in the paper text
  with ASTA snippet search. Retention at menstruation rests on a review.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check SOX9 and CDH2 in the three labels, see
  whether WIF1 marks a deep-basalis (CDH2+) subset, and test PAX8, SLC6A2
  and CYP24A1 against the functionalis labels.
term: none (proposed new term "glandular epithelial cell of endometrial
  basalis"; interim CL:0009084)
class: new-term-needed
data: none (literature only; ASTA searches listed in the NTR draft)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```


## Follow-up — 2026-12-17

CL issue #3970 (https://github.com/obophenotype/cell-ontology/issues/3970),
filed by Maria from
`cl_term_requests/078_079_endometrial-gland-layer-terms_followup.md`:
text-definition fix for both layer terms. Because CL:0020148 and CL:0020153
are defined by location only, they also cover ciliated gland cells
(CL:4030042 is under the same parent, CL:0009084). The marker sentences
describe the non-ciliated cells, so they now start "In humans, the
non-ciliated cells express ...". It also proposes an optional comment on
CL:0002656 pointing to the layer terms. Recorded with `add-cl-change`.
No new verdict: this changes wording only, not the term or the mapping.

CL #3970 closed (completed) on 2026-12-17 by CL PR #3971
(https://github.com/obophenotype/cell-ontology/pull/3971), merged the same
day. Checked in CL master cl-edit.owl: both layer terms now read "In
humans, the non-ciliated cells express ...", and CL:0002656 has the
optional comment pointing to CL:0020148 and CL:0020153. Ticket state
refreshed with `sync-tickets`.
## annotation-check — 2026-12-17

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `52cb43d`, folder
`projects/HCA_reproductive_atlas_v1`). Per-cell tables are from
`h5ad_obs/obs.categoricals.parquet` (extracts in `data`). The DE against
siblings and per-gene detection still wait for CAP.

**The term as merged.** CL:0020153 'glandular epithelial cell of endometrial
basalis' is in CL's development version (read in `cl-edit.owl` today), not
yet in OLS4. Its definition and synonyms match the NTR draft; it is defined
as CL:0009084 and part_of UBERON:0022355 basal layer of endometrium (both
checked in OLS4 today).

### The location conflict, resolved

Atlas-reporter's `reports/cl_mapping_triage.md` says `Epi_EndoGlandBas` is
98% `Superficial_Endometrium` in Tissue_ROI, so "either the ROI vocabulary
does not encode the distinction or the set is misnamed".
`reports/research_priorities.tsv` says HECA's SOX9_basalis label is "97%
within the basalis set". Both numbers are right, and they do not contradict
each other. Neither one is independent evidence of layer, because both come
from the same single sample.

- **Tissue_ROI is a per-dataset value, not a per-cell location.** Every
  uterus cell from Huang 2023, Marečková 2024, Tan 2022 and Wang 2020 is
  `Superficial_Endometrium`; every cell from Sanger_Endometrium, Burns 2026
  and Liu 2025 is `Endometrium`. It records the kind of sample (a
  superficial biopsy), not where in the tissue a cell sat. So the 98% only
  says that 96% of the cells came from Huang 2023.
- **95% of `Epi_EndoGlandBas` is one sample.** 708 of 748 cells come from
  one Huang 2023 sample (GSM6605433): one donor, age 24, endometriosis,
  early proliferative, a superficial biopsy (West China Second University
  Hospital). Only 40 cells come from 22 other donors. The same sample also
  gave 491 `Epi_EndoGlandFun_Prof` cells.
- **HECA's own basalis label is also almost all that sample.** Of the 344
  cells in the atlas with HECA label SOX9_basalis, 339 are from GSM6605433
  and 2 from A13. 332 of the 344 (97%) land in `Epi_EndoGlandBas`; that is
  the research_priorities number. But HECA also labelled 229 of this
  sample's `Epi_EndoGlandBas` cells SOX9_functionalis_II. Caveat: the atlas
  carries HECA labels for only some of HECA's cells (8,301 of 77,850
  Marečková 2024 cells), so this is what the atlas holds, not all of HECA.
- **HECA placed SOX9 basalis in the basalis by spatial data from other
  donors.** HECA mapped it to the basalis glands by Visium and smFISH on
  full-thickness sections from A13 and A30 (Marečková et al. 2024,
  PMID:39198675; JATS text in
  `supplements/papers/10.1038_s41588-024-01873-w`). Its supplement says
  superficial biopsies "predominantly" sample the functionalis.

So the basalis call for `Epi_EndoGlandBas` rests on transcriptome
similarity to HECA's spatially mapped population, carried mainly by one
superficial biopsy from one donor with endometriosis. Three readings fit:
that biopsy reached the basalis; these are basalis-like cells sitting in
the functionalis; or this is a sample-specific cluster. Basalis-like
SSEA1+ SOX9+ cells in the functionalis of women with endometriosis have
been reported (Hapangama et al. 2019, Hum. Reprod. 34:56–68; seen only as a
reference in Garcia-Alonso 2021, not read here; needs a literature check).
This cannot be settled from metadata.

### What the source atlases called these cells

`h5ad_obs/coannotation_HCAfine_x_author.csv`, checked against the parquet:

| Atlas label | Cells | HECA (Marečková 2024) | Garcia-Alonso 2021 | Ulrich 2024 |
|---|---|---|---|---|
| Epi_EndoGlandBas | 748 | 593 labelled: SOX9_basalis 332, SOX9_functionalis_II 240, other 21 | SOX9 3 | Sox9-Glandular 5, Gland-sec-progenitor-A 2 |
| Epi_EndoGlandBas_WIF1 | 1,694 | 13 labelled: eHormones 6, preLuminal 3, other 4 | 6 (SOX9 3, Glandular 2, Lumenal 1) | 23 (MUC16+_Gland_sec 10, Gland-sec-progenitor-A 6, Sox9-Glandular 5, Lumenal 2) |

Garcia-Alonso 2021 described noncycling SOX9+ LGR5− cells "located in the
basal glands", but kept them in one SOX9 label; that label goes almost
entirely to the functionalis and luminal sets here (only 3 cells to
`Epi_EndoGlandBas`). Ulrich 2024 sampled full-thickness uteri "to address"
the lack of basalis data, but had no basalis epithelial label; its five
donors give only 1 to 16 cells each to the two basalis labels. Supplementary
Table 2 (`inputs/media-4.xlsx`) gives no alternative source label for
either basalis label.

### Epi_EndoGlandBas_WIF1

| Source | Cells | Share | Sample kind |
|---|---|---|---|
| Garcia-Alonso 2021, donor A16 (age 24, late proliferative) | 868 | 51% | full-thickness uterus, deceased donor |
| Sanger_Endometrium (Lorenzi et al., submitted), mainly 2 donors on hormones | 463 | 27% | unknown |
| Sanger_Uterus, 3 postmenopausal donors (ages 44, 53, 70) | 205 | 12% | whole uterus |
| Tan 2022, donors on hormones | 87 | 5% | superficial biopsy |
| others (55 donors in all) | 71 | 4% | mixed |

- **Almost none of these cells has a source-atlas label.** A16's cells carry
  no HECA or Garcia-Alonso 2021 label in the atlas, so the WIF1 set has no
  match in any earlier atlas.
- **Some location support.** 64% of the cells are from full-thickness or
  whole-uterus samples, and 107 cells (6%) are from samples with
  Tissue_ROI `Myometrium`. Gland cells in myometrium samples fit the deep
  basalis next to the myometrium.
- **But it may be a donor or "inactive gland" state.** In A16, WIF1 is
  nearly all of the gland epithelium (868 cells; only 3 Fun_Prof and no
  Fun_lProf, in a late proliferative donor). It is also the main gland label
  in the postmenopausal donors and in two hormone-treated donors (BZ18: 302
  WIF1 against 38 `Epi_EndoGland_nEMC`, the atlas's label for glands of
  donors on hormones). So WIF1 may mark glands without a cycling
  functionalis (deep, atrophic or suppressed), not the basalis as such.
- **Markers.** Only WIF1 (`media-4.xlsx`). No description, no negatives.

### Other findings

- **Markers.** Supplementary Table 2 and `cell_type_annotations.json`:
  `Epi_EndoGlandBas` positive PAX8, SLC6A2, CDH2, CYP24A1; negative PIFO,
  FOXJ1, WT1; description "This population is a more defiend subtype than
  the basalis eptihelial progenitos defined by Nguyen et al 2017" (CAS
  rationale DOI 10.1093/humrep/dex289). These are as in the NTR draft.
  HECA's SOX9 basalis markers are SOX9, MMP7, FOXA2, CDH2hi, AXIN2, TRH,
  ALDH1A1, KLK11, IHH, EMID1 (HECA Supplementary Note table). CDH2 is the
  only marker the two lists share.
- **Stage and disease.** All adult. `Epi_EndoGlandBas` is 96% endometriosis
  and 95% early proliferative (the one sample). WIF1 is 89% control, with
  51% late proliferative, 27% hormones and 12% postmenopausal.
- **Preprint.** The main text does not describe the basalis epithelial
  labels. It says the scATAC data is from endometrial biopsies only,
  "precluding capture of basal cell types". The Xenium point on MUC5B+ LTF+
  gland subsets mainly in the basalis is already in the NTR.
  `Mesen_EndoGlandBas` (basalis stroma) is described as "co-localising
  adjacent to the basalis glandular epithelium" (Cohen et al. 2026,
  doi:10.64898/2026.06.10.731198).
- **GWAS** (Supplementary Table 4B, `media-6.xlsx`). Neither label is
  enriched (lowest q = 0.18, FGT polyps). Both are written
  `Epi_Endo_GlandBas*` there, with an extra underscore.
- **Not used for evidence.** In `notes/EVIDENCE_COVERAGE_AUDIT.md`,
  `Epi_EndoGlandBas` is the label most dependent on a paper the literature
  tools cannot read (96% Huang 2023, which is not open access).

### Things for the atlas authors

1. `Epi_EndoGlandBas` is 95% one superficial biopsy from one donor with
   endometriosis. Is it a basalis population, basalis-like cells in the
   functionalis, or a sample cluster?
2. Tissue_ROI is set per dataset, so it cannot be used for layer. Are the
   Sanger_Endometrium samples (donor ids with "FTM"/"FT") full thickness?
3. WIF1: is it a basalis state, or a state of non-cycling glands
   (postmenopausal, hormones, one deceased donor)?
4. Typos: "defiend", "eptihelial progenitos" (Supplementary Table 2);
   `Epi_Endo_GlandBas*` in Supplementary Table 4B; Organ_part "Mentrual
   fluid"; Clinical_diagnosis "endmetriosis stage IV".

### Checked, nothing for this item

`inputs/cell_ontology_mapping.xlsx` (CL:0009084 only); `media-3` spatial
sheet (no layer data); `media-5` and `media-7`; `reports/cl_mapping_revisions.tsv`;
`reports/FIELD_PROVENANCE.md`; `reports/annotations*.xlsx` (same as CAS);
`planning/`; `traversal_output/` (no basalis epithelial content); other
papers' supplements beyond those cited above.

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported in part; Epi_EndoGlandBas matches HECA's spatially mapped
  SOX9 basalis population, but 95% of its cells, and nearly all of HECA's
  SOX9_basalis cells in the atlas, come from one superficial biopsy of one
  donor with endometriosis, and Tissue_ROI is a per-dataset value that says
  nothing about layer. Epi_EndoGlandBas_WIF1 has no match in any source
  atlas and comes from full-thickness, postmenopausal and hormone-treated
  samples; its layer is unresolved.
confidence: low
confidence_reason: >-
  The basalis call rests on one sample and on transcriptome similarity to
  HECA, whose spatial mapping used other donors; no expression data was
  looked at.
assumptions: Atlas-reporter's co-annotation tables and the parquet taken as
  correct; HECA labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, compare Epi_EndoGlandBas with Epi_EndoGlandFun_Prof
  within sample GSM6605433 (same donor, so no donor effect) for CDH2, SOX9,
  AXIN2 and ALDH1A1; check whether any other donor carries the population;
  and compare WIF1 with Epi_EndoGlandBas and Epi_EndoGland_nEMC before
  mapping WIF1 to the basalis term.
term: CL:0020153 glandular epithelial cell of endometrial basalis (in CL's
  development version, not yet in OLS4; interim CL:0009084 glandular
  epithelial cell of endometrium)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/079_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial/
versions: Atlas-reporter commit 52cb43d; CL cl-edit.owl (master, 2026-12-17); OLS4 MCP
```


## CELLxGENE availability — 2026-12-17

Checked the 22 source papers in Atlas-reporter's `paper_corpus.json`, and
the atlas's own source datasets, against the public CELLxGENE Discover
catalogue (curation API, 414 collections), by DOI and by title. No new
verdict; nothing here changes the CL term.

On CELLxGENE and relevant here:
- Garcia-Alonso 2021, endometrium (collection 32f2fd23): gland cells are
  mapped to the general CL:0000150 glandular secretory epithelial cell,
  not to any endometrium-specific term. Its SOX9 subsets (mapped to basal
  and to functionalis glands in the paper) could in principle take the new
  layer terms.
- Ulrich 2024, uterus (collection ab6823e0, 10 datasets): gland cells also
  under CL:0000150.
These two can stand in for expression checks until the atlas is on CAP.

Not on CELLxGENE: Lorenzi 2025 (developing reproductive tract), Marečková
2024 (endometrial cell atlas), Li 2021 (vagina), Guo 2023 (cervix), Huang
2023, Tan 2022, Wang 2020, the other endometrium studies, and the atlas
preprint itself. Tabula Sapiens (collection e5f58829) has a uterus dataset
but no cervix or vagina tissue.
