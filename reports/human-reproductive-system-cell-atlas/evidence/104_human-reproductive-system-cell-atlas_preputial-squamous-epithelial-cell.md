# 104_human-reproductive-system-cell-atlas_preputial-squamous-epithelial-cell: preputial squamous epithelial cell

Evidence dossier, started 2026-12-17 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000076` squamous epithelial cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | KRT14, WNT3 |
| Rationale | Currently the bare squamous epithelial cell term. KRT14/WNT3. |
| Tracker evidence | Atlas labels (2): L4:Epi_PrepuceSquamous_Fetal; L3:Preputial squamous epithelial \| Current mappings: - ; CL:0000076 squamous epithelial cell (broad match; ungraded) \| Location evidence: Epi_PrepuceSquamous_Fetal [Organ_part=external genitalia:0.59 uterus, cervix, vagina:0.20] \|\| Preputial squamous epithelial [Organ_part=external genitalia:0.59 uterus, cervix, vagina:0.20] |

## annotation-check — 2026-12-17

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `52cb43d`, folder
`projects/HCA_reproductive_atlas_v1`). DE against sibling labels and
per-gene detection still wait for CAP. No literature search was run.

**The CL side.** CL issue #3964 is open. PR #3965 (open, not merged) adds
the term under a temporary placeholder id as 'preputial lamina epithelial cell',
SubClassOf 'ecto-epithelial cell' (CL:0002077) and part_of some 'prepuce'
(UBERON:0011374); the equivalence axiom was dropped on 2026-12-16. The
term is not in today's cl-edit.owl (no hit for `issues/3964`), so it is
not merged and not in OLS4. A reviewer asked on 2026-12-17 to keep the
atlas label as a related synonym. CL:0002077, CL:0000076, UBERON:0011374
and UBERON:0005299 'prepuce of clitoris' checked in OLS4 today; OLS4 still
has no Uberon term for "preputial lamina".

**The cells** (`h5ad_obs/obs.categoricals.parquet`, 2,097 cells; extract
in `data`):

| Field | Value |
|---|---|
| Sex | female 2,097 (100%) |
| Dataset | Lorenzi 2025 (E-MTAB-15475) 2,097 (100%) |
| Organ | Reproductive tract (100%) |
| Developmental_stage | Fetal (100%); Disease control (100%) |
| Gestational_age_pcw | 5.6 (10), 6.2 (6), 7.4 (55), 7.8 (10), 8.3 (35), 9 (208), 10 (17), 11 (104), 12 (613), 14 (382), 15 (409), 17 (248) |
| Organ_part | external genitalia 1,243; uterus, cervix, vagina 409; Whole_tract 371; lower tract 57; uterus, cervix, vagina, external genitalia 17 |
| Donors | 14; 3 donors (Hrv261, Hrv275, Hrv270, the external genitalia samples) give 1,243 |

So the brief's reading holds: these are female fetal cells, so the prepuce
here is the prepuce of the clitoris.

**What the source atlas called the same cells**
(`celltype_Lorenzi2025` column; same numbers in `cas.json`
transferred_annotations and `notes/subatlas_concordance.csv`):

| Lorenzi 2025 label | Cells in Epi_PrepuceSquamous_Fetal |
|---|---|
| Preputial Lamina Epi | 2,074 (98.9%) |
| Genital Surface Epi | 9 |
| Lower Vagina Epi | 4 |
| others (Glans, Perivascular, Schwann, Corpus Cavernosum, Pre-Perivascular, Urogenital Sinus Epi) | 10 |

Reverse view: of the 2,666 Lorenzi 'Preputial Lamina Epi' cells in the
atlas, 2,074 (78%) are in this label, 273 in Epi_GenitalSurf_Fetal, 124 in
Epi_UGS_Undiff, 104 in Epi_Vagina_Lower_Fetal and 38 in
Epi_UrethralSquamous_Fetal.

What this adds:

- **The term name is right.** The source atlas calls these cells
  "Preputial Lamina Epi", and its text says "preputial lamina epithelium
  (KRT14+ WNT3+)" and "cells in the preputial lamina upregulate KRT14 and
  WNT3" (Lorenzi et al., `paper.jats.xml` and Supplementary Information
  `41586_2025_9875_MOESM1_ESM.txt`). "Squamous" comes only from the
  integrated atlas's L2 grouping ('Squamous epithelial'), not from the
  source. This backs the label in PR #3965.
- **Ectodermal origin.** The Lorenzi Supplementary Information says "the
  prepuce along with the genital epidermis [derive] from the ectoderm",
  citing Liu et al. 2018, and calls the genital epidermis
  "ectodermal-derived". This fits the parent CL:0002077.
- **KRT14 is shared; WNT3 is the separating marker.** In Lorenzi, genital
  epidermis expresses KRT1 and KRTDAP, while lamina cells "upregulate"
  KRT14 and WNT3. The atlas sibling Epi_GenitalSurf_Fetal has markers
  KRT14;KRTDAP (`media-4.xlsx`). So KRT14 alone does not mark this cell.
- **Spatial support exists in the source.** Lorenzi report spatial mapping
  (Visium and ISS) of the genital tubercle cell types, including a 17 PCW
  female ISS section (Extended Data Fig. 2), but the legends do not say
  the lamina population itself was placed. Not settled from these files.
- **Cells from before the lamina forms.** 324 cells (15%) come from 5.6 to
  9 PCW. The term's definition says the lamina forms at about 10 to 12
  weeks. Lorenzi gave the same label to these early cells. They may be
  glans or genital tubercle surface epithelium that clusters with the
  lamina. This does not change the term, but these early cells are a weak
  fit for it.
- **The "uterus, cervix, vagina" cells.** All 409 come from one sample of
  donor Hrv245 (15 PCW, HD_F_GON13841332). That same sample has 1,684
  Mesen_LabiaFib_Fetal, 700 Epi_GenitalSurf_Fetal and 44
  Mesen_LabioScrotalSwelling_Fetal cells, so it clearly holds external
  genitalia. The Organ_part value looks incomplete, not the cell label.
  The Whole_tract and lower tract cells are from early donors where the
  whole tract was taken. So there is no sign the cells are not in the
  external genitalia.

**Atlas markers** (Supplementary Table 2B, `media-4.xlsx`; same in
`cell_type_annotations.json`, `cas.json` and
`inputs/cell_ontology_mapping.xlsx`):

| Label | L3 | L4 | Positive | Negative | Description | Alternative labels |
|---|---|---|---|---|---|---|
| Epi_PrepuceSquamous_Fetal | Preputial squamous epithelial | Fetal preputial squamous epithelial | KRT14;WNT3 | blank | blank | blank |

The atlas maps it to CL:0000076 squamous epithelial cell ("nearest" in
`cell_ontology_mapping.xlsx`; "broad match" in `cas.json`).

**Related fetal external genitalia labels** (other items; overlaps only):
Epi_GenitalSurf_Fetal (genital surface) holds 273 Lorenzi lamina cells
(18.6% of that label, per `reports/research_priorities.tsv`). Lorenzi's
mesenchymal 'Prepuce' label is the preputial fibroblast item
(Mesen_Prepuce_Fetal), not this one. No overlap found with the glans,
labial or labioscrotal swelling fibroblast labels beyond single cells.

**Attribution note for PR #3965.** CLARA said the labels might come from a
separate "Lorenzi et al., 2026". The preprint's reference 9, "Lorenzi et
al., 2026", is "Spatiotemporal cellular map of the developing human
reproductive tract", Nature 650, 428-437 (2026): the same title as the
Lorenzi et al. paper cited in the term (doi:10.1038/s41586-025-09875-2).
The preprint's other "Lorenzi et al., biorxiv 2026" is an adult endometrium
study. So the term cites the right source paper, and the labels themselves
are in Supplementary Table 2 of the preprint, as the PR comment says.

**Nothing for this item in:** `media-5.xlsx` (DEGs; only macrophage and
ILC3 sheets), `media-6.xlsx` (GWAS/LDSC), `media-7.xlsx` (scATAC), the
preprint main text and figure legends (`source.xml`, `media-2.txt`;
`media-1.txt` only says the external genitalia data come from Lorenzi),
`notes/` other than the concordance tables and `asta_coverage.csv` (no
reachable literature for the label), `planning/`, `traversal_output/`,
and every other paper's supplement. `reports/cl_mapping_triage.md` and
`reports/cl_new_term_candidates.tsv` list it as a new-term need only.

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported in part; 98.9% of the cells are the source atlas's
  'Preputial Lamina Epi' (Lorenzi 2025), all are female and fetal, so the
  requested term 'preputial lamina epithelial cell' under prepuce fits. 15%
  of cells are from before 10 PCW, earlier than the lamina is said to form.
  The expression part of this step is still to do.
confidence: med
confidence_reason: >-
  The source-label match is near complete and the sex and stage fields are
  clean, but the Organ_part field is coarse and no expression data was
  looked at.
assumptions: Atlas-reporter's label-match tables taken as correct; Lorenzi
  labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check WNT3 and KRTDAP or KRT1 against the
  genital surface sibling, and look at the pre-10 PCW cells.
term: none (requested 'preputial lamina epithelial cell', in open PR 3965
  for CL issue 3964 under a temporary id, not merged, not in OLS4; interim
  CL:0002077 ecto-epithelial cell, atlas mapping CL:0000076 squamous
  epithelial cell)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/104_human-reproductive-system-cell-atlas_preputial-squamous-epithelial-cell/
versions: Atlas-reporter commit 52cb43d; CL master cl-edit.owl 2026-12-17; OLS4 MCP
```


## CELLxGENE availability — 2026-12-17

Checked the 22 source papers in Atlas-reporter's `paper_corpus.json`, and
the atlas's own source datasets, against the public CELLxGENE Discover
catalogue (curation API, 414 collections), by DOI and by title. No new
verdict; nothing here changes the CL term.

Nothing on CELLxGENE covers this item: its source data (Lorenzi 2025)
is not there, so no marker check can be done on CELLxGENE.

Not on CELLxGENE: Lorenzi 2025 (developing reproductive tract), Marečková
2024 (endometrial cell atlas), Li 2021 (vagina), Guo 2023 (cervix), Huang
2023, Tan 2022, Wang 2020, the other endometrium studies, and the atlas
preprint itself. Tabula Sapiens (collection e5f58829) has a uterus dataset
but no cervix or vagina tissue.
