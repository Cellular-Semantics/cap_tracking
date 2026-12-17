# 094_human-reproductive-system-cell-atlas_cervical-smooth-muscle-cell: cervical smooth muscle cell

Evidence dossier, started 2026-12-10 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000192` smooth muscle cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Rationale | CL has uterine (CL:0002601) and fallopian tube (CL:4052022) smooth muscle but nothing cervical or vaginal. |
| Tracker evidence | Atlas labels (2): L4:Mesen_CervixVaginaSMCs_Fetal; L3:Cervix Smooth muscle cell \| Current mappings: - ; CL:0000192 smooth muscle cell (broad match; ungraded) \| Location evidence: Mesen_CervixVaginaSMCs_Fetal [Organ_part=cervix, vagina:0.55 uterus:0.17] \|\| Cervix Smooth muscle cell [Organ_part=cervix, vagina:0.55 uterus:0.17] |

## mapping-check — 2026-12-10

**Read as:** smooth muscle cells of the uterine cervix, from the L3 label
`Cervix Smooth muscle cell`. Its only L4 population is
`Mesen_CervixVaginaSMCs_Fetal`, "Fetal cervicovaginal smooth muscle" in the
atlas's Supplementary Table 2 (no markers), 55% from "cervix, vagina"
samples. The atlas's adult smooth muscle is one pooled population
(`Mesen_SMCs`, "Smooth muscles"), not split by organ. So the atlas evidence
for a cervical smooth muscle cell is a fetal population that may include
upper vaginal smooth muscle. Annotation taken at face value otherwise.

**Searches** (OLS4, CL 2026-11-13): `smooth muscle cell of cervix` → 0
hits; no cervical or vaginal smooth muscle term. Organ series present:
CL:0002601 uterine smooth muscle cell ("A smooth muscle cell of the
uterus."), CL:4052022 fallopian tube smooth muscle cell. Neither is
obsolete.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000192 | smooth muscle cell | is current | kept as parent and interim mapping |
| CL:0002601 | uterine smooth muscle cell | under current | rejected: part of the uterus; the cervix is separate in UBERON (UBERON:0000002) |

**Decision (Maria, 2026-12-10):** request the anatomical term "smooth
muscle cell of cervix" now and note that the atlas population is fetal and
cervicovaginal; decide its mapping when the data is on CAP.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed for the anatomy; no CL term places a smooth muscle
  cell in the cervix. The atlas population that motivates it is fetal and
  cervicovaginal, so it may not map exactly to a cervix-only term.
confidence: med
confidence_reason: the CL gap is clear, but the only atlas evidence is a
  fetal population spanning cervix and vagina, with no markers.
assumptions: annotation taken at face value
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1, user's decision).
term: none (proposed new term "smooth muscle cell of cervix"; interim
  CL:0000192 smooth muscle cell)
class: new-term-needed
data: none (ontology queries and atlas Supplementary Table 2 only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Backs `cl_term_requests/094_..._ntr.md`.

| Claim | Evidence | Reference |
|---|---|---|
| Smooth muscle is 10–15% (0–45%) of the cervical stroma, scattered through it | review of histological studies, human | Nott et al. 2016, doi:10.1016/j.tria.2016.02.001 |
| Most abundant around the internal os, circumferential around the endocervical canal | histology/IHC, non-pregnant and pregnant human cervix | Vink et al. 2016, PMID:27166013 (as summarised in Vink et al. 2021); Vink et al. 2021, PMID:32700284 |
| α-SMA, SM22, calponin, oxytocin receptor | IHC, pregnant human cervix | PMID:32700284 |

No marker sentence: the atlas gives no markers for this population and the
IHC markers are generic smooth muscle markers.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; the anatomy-based definition (scattered in the stroma,
  concentrated and circumferential at the internal os) rests on human
  histology and immunohistochemistry.
confidence: med
confidence_reason: the location claims are well supported in human tissue,
  but Vink et al. 2016 was read only through Vink et al. 2021's summary, and
  the atlas population (fetal, cervicovaginal) is not yet checked.
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check whether Mesen_CervixVaginaSMCs_Fetal is
  cervical or cervicovaginal, how it differs from the lower vaginal fetal
  population, and whether the pooled adult smooth muscle can be split by
  organ.
term: none (proposed new term "smooth muscle cell of cervix" under
  CL:0000192; interim CL:0000192 smooth muscle cell)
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
`projects/HCA_reproductive_atlas_v1`). Checked together with Cervix stroma
(same tissue, same source study).

**The CL term.** CL #3929 was closed by PR #3930 (merged 2026-12-16). The
term is CL:0020157 "smooth muscle cell of cervix" in `cl-edit.owl` (CL
master); not yet in OLS4 (checked today). Equivalent to smooth muscle cell
(CL:0000192, checked in OLS4) and part_of uterine cervix (UBERON:0000002).
Definition: in human, scattered through the cervical stroma, most abundant
around the internal os, circumferential around the endocervical canal
(Nott 2016; Vink 2016; Vink 2021). Exact synonym "cervical smooth muscle
cell". Comment: annotated as 'Cervix Smooth muscle cell' in the atlas. Small
point: its `IAO_0000233` issue link is a plain string, not an IRI as on
CL:0020146.

**Where the cells come from** (`h5ad_obs/obs.categoricals.parquet`; extract in `data`):

| Field | Mesen_CervixVaginaSMCs_Fetal (11,569 cells, 28 donors) |
|---|---|
| Dataset | Lorenzi 2025 11,552; Garcia-Alonso 2022 17 |
| Organ_part | cervix+vagina 6,401 (55%); uterus 1,957 (17%); uterus+cervix+upper vagina 1,867; uterus+cervix+vagina 1,120; uterus+cervix 167; other 57. No cervix-only sample. |
| Gestational age | 7.5-21 pcw; 89% at 18-21 pcw (19 pcw 4,551; 21 pcw 3,728; 20 pcw 1,959) |
| Stage, disease | all Fetal, all control |

**What the source atlas called the same cells**
(`h5ad_obs/coannotation_HCAfine_x_author.csv`, `cas.json`,
`notes/SUBATLAS_CONCORDANCE.md`): Lorenzi 2025 "Cervix/Upper Vagina SmMu"
9,365 (81%; 84% of that Lorenzi label), "Uterus SmMu" 1,219 (11%), "Uterus
Mese" 560, "Cervix Mese" 181, "Cervix/Vagina Lig" 124. Of the 1,957 cells
from uterus-only samples, 1,581 are Lorenzi cervix/upper vagina smooth muscle.

What this adds:

- **The atlas cells are cervix plus upper vagina, by the source authors' own
  label.** Lorenzi named the population "Cervix/Upper Vagina SmMu", and the
  atlas's own L4 name is "Fetal cervicovaginal smooth muscle". Only the L3
  says "Cervix". The atlas has a lower vaginal smooth muscle label
  (`Mesen_VaginaSMCs_Lower_Fetal`) but no upper one, so upper vaginal smooth
  muscle is inside this label. A cervix-only term is narrower than the cells.
- **The fetal tissue layout differs from the adult one in the definition.**
  Lorenzi describe, around each fetal organ, an MYH11+ smooth muscle layer
  between the inner mesenchyme and the outer ligament (Lorenzi et al. 2025,
  doi:10.1038/s41586-025-09875-2, Supplementary Note 1). The CL definition
  describes adult cells scattered in the stroma and circumferential at the
  internal os. Both fit "part of the cervix", so the axiom holds, but the
  definition text describes adults only.
- **Lorenzi: PGR is expressed in the smooth muscle of the upper vagina**
  (main text, ESR1/PGR paragraph). One more sign the label covers upper
  vagina. Not a candidate marker for the cervix term.
- **No adult cervical smooth muscle in the atlas.** The two adult cervix
  biopsies (Guo 2023, 11,348 cells) give no `Mesen_SMCs` cells; they give
  pericytes (127) and a few vascular smooth muscle cells. Guo 2023 called
  ACTA2+ RGS5+ cells "smooth muscle cells" (doi:10.1002/ctm2.1219, main
  text); RGS5 is a pericyte marker, and the atlas put them with pericytes.
  The preprint places the adult muscularis smooth muscle (`Mesen_SMCs`,
  RERGL−, KCNAB1−, ACTG2+, DES+) in the tube, vagina, myometrium and ovarian
  medulla, not the cervix (Supplementary Note, `media-1.txt`).
- **Some smooth muscle sits in the cervix stroma label.** 880 Lorenzi
  cervix/upper vagina smooth muscle cells are in `Mesen_CervixFib_Fetal`,
  and 627 are in `Mesen_UterusSMCs_Fetal`.

**Atlas markers** (`media-4.xlsx` sheet B; same in
`cell_type_annotations.json`): `Mesen_CervixVaginaSMCs_Fetal` has no
markers and no description. The general fetal smooth muscle row
(`Mesen_SMCs_Fetal`) lists ACTG2, MYH11, KCNMB1, DES, ATP1B1, CNN1. No
conflict with the CL definition, which names no markers.

**Other atlas-file points.**
- `cas.json`: the L3 "Cervix Smooth muscle cell" has no CL mapping; the L4
  is CL:0000192 broad match. In the h5ad, `celltype_HCA` and level 3/4 are
  "unknown" for these cells, so the L3 comes only from the tables.
- `reports/cl_new_term_candidates.tsv` gives 23,138 cells, double the real
  11,569 (L3 and L4 summed). Its note ("may sit above both a cervical and a
  vaginal term") matches what we found.
- LDSC (`media-6.xlsx`): this label was not tested.

**Nothing for this item in:** `media-5.xlsx`, `media-7.xlsx`, `planning/`,
`traversal_output/`, `notes/EVIDENCE_COVERAGE_AUDIT.md`,
`notes/ANNOTATION_INSPECTION.md`, `reports/FIELD_PROVENANCE.md`,
`reports/cl_mapping_revisions.tsv`, `reports/research_priorities.tsv`,
`inputs/ASTA_reports`, the spatial table (`media-3 (2).xlsx` sheet C).

```verdict
step: annotation-check
date: 2026-12-17
verdict: partly against the mapping; the term is sound as an anatomy term,
  but the only atlas cells are fetal (mostly 18-21 pcw) smooth muscle of the
  cervix and upper vagina, as the source study labelled them. The atlas has
  no adult cervical smooth muscle. Mapping the L3 to CL:0020157 would be
  narrower than the cells. The expression part of this step is still to do.
confidence: med
confidence_reason: >-
  The cervicovaginal reading rests on the source study's own label (81% of
  the cells) and the atlas's L4 name; no sample isolates the cervix and no
  expression data was looked at.
assumptions: Atlas-reporter's label-match tables taken as correct; Lorenzi
  labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check whether the label splits into cervical and
  upper vaginal cells (HOXA13, PGR), then choose between CL:0020157 and
  CL:0000192 for the CAP mapping.
term: none (CL:0020157 smooth muscle cell of cervix, from CL issue 3929, is
  in CL's development version, not yet in OLS4; interim CL:0000192 smooth
  muscle cell)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/094_human-reproductive-system-cell-atlas_cervical-smooth-muscle-cell/
versions: Atlas-reporter commit 52cb43d; CL edit file (master, 2026-12-17); OLS4 MCP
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
