# 078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial: glandular epithelial cell of endometrial functionalis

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
| Markers | SOX9, MMP7, TRH, IHH, MKI67, SPP1, S100P, SCGB2A2 |
| Rationale | CL has no basalis/functionalis distinction, which is why 14 annotations collapse onto CL:0009084. The functionalis/basalis split is the primary anatomical axis of endometrial epithelium and is shed and regenerated each cycle. |
| Tracker evidence | Atlas labels (8): L4:Epi_EndoGlandFun_Prof; L4:Epi_EndoGlandFun_Prof_Cyc; L4:Epi_EndoGlandFun_emSec; L4:Epi_EndoGlandFun_lProf; L4:Epi_EndoGlandFun_lSec; L4:Epi_EndoGlandFun_mSec; L4:Epi_EndoGlandFun_Menstr; L3:Endometrial functionalis glandular epithelia \| Current mappings: - ; CL:0009084 glandular epithelial cell of endometrium (broad match; ungraded) \| Location evidence: Epi_EndoGlandFun_Prof [Organ_part=Endometrium:0.97 Whole_Uterus:0.03] \|\| Epi_EndoGlandFun_Prof_Cyc [Organ_part=Endometrium:0.99 Whole_Uterus:0.01] \|\| Epi_EndoGlandFun_emSec [Organ_part=Endometrium:1.00 Whole_Uterus:0.00] \|\| Epi_EndoGlandFun_lProf [Tissue_ROI=Superficial_Endometrium:0.71 Endometrium:0.29] \|\| Epi_EndoGlandFun_lSec [Organ_part=Endometrium:1.00 Whole_Uterus:0.00] \|\| Epi_EndoGlandFun_mSec [Organ_part=Endometrium:0.97 Whole_Uterus:0.03] \|\| Epi_EndoGlandFun_Menstr [Organ_part=Mentrual fluid:0.97 Endometrium:0.03] \|\| Endometrial functionalis glandular epithelia [Organ_part=Endometrium:0.94 Mentrual fluid:0.04] |

## mapping-check — 2026-12-10

**Read as:** glandular epithelial cells of the functional layer
(functionalis) of the human endometrium, across the menstrual cycle. This
comes from the L3 label `Endometrial functionalis glandular epithelia` and
the seven L4 labels `Epi_EndoGlandFun_*`, whose suffixes are cycle phases
(Prof, Prof_Cyc, lProf, emSec, mSec, lSec, Menstr). The phases are read as
states of one cell type, not as separate types. Annotation taken at face
value; the atlas is not on CAP, so no expression data was looked at.

**Searches** (OLS4, CL 2026-11-13):
- `endometrial functionalis` in CL → only UBERON:0022356 functional layer
  of endometrium (imported into CL); no cell term.
- `endometrial gland epithelial cell` in CL → CL:0009084, CL:0002656,
  CL:4030042, plus UBERON:0022355. No term names a layer.
- Children of CL:0009084 glandular epithelial cell of endometrium →
  CL:0002656 glandular endometrial unciliated epithelial cell and CL:4030042
  glandular endometrial multiciliated epithelial cell. Neither is split by
  layer.
- `functional layer of endometrium` in UBERON → UBERON:0022356 (exists, not
  obsolete); its basalis counterpart is UBERON:0022355.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0009084 | glandular epithelial cell of endometrium | is current | kept as the parent and interim mapping |
| CL:0002656 | glandular endometrial unciliated epithelial cell | under current | rejected as the target: defined by histotroph secretion after ovulation, so it fits only the secretory-phase labels, and it carries no layer |
| CL:4030042 | glandular endometrial multiciliated epithelial cell | under current | rejected: ciliated cells, not this population |
| CL:0020142 | stromal cell of endometrial functionalis | other branch | rejected (stroma), but it sets the naming pattern; merged in CL (#3833), not yet released |

**Why this and not the nearest rival:** CL:0002656 is the closest
existing child, but it is defined by a secretory function, not by layer,
and would leave the proliferative and menstrual labels out. A layer-based
term under CL:0009084, part_of UBERON:0022356, covers all eight labels.

**Against the tracker:** agree with class `new-term-needed` and the
proposed term "glandular epithelial cell of endometrial functionalis".
Filed as CL #3921 on 2026-12-10.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed; no CL term places a glandular epithelial cell in
  the functional layer of the endometrium. CL:0009084 is the best existing
  term and the parent for the new one.
confidence: high
confidence_reason: lexical searches and the full child list of CL:0009084
  show no layer-specific term; the UBERON layer term exists for the logical
  definition.
assumptions: annotation taken at face value; cycle-phase L4 labels treated
  as states of one type
next: literature-check
next_reason: >-
  A new-term request needs every step. The annotation check needs
  expression data, and this atlas is not on CAP yet; the user decided
  (CL #3903, round 1) to request anatomy-defined terms now and add markers
  later, so the literature check runs first and the annotation check waits.
term: none (proposed new term "glandular epithelial cell of endometrial
  functionalis"; interim CL:0009084 glandular epithelial cell of endometrium)
class: new-term-needed
data: none (ontology queries only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Run ahead of the annotation check, which waits for the atlas to reach CAP
(see the mapping-check `next_reason`). It backs the definition in
`cl_term_requests/078_..._ntr.md`, which is the body of CL #3921.

**Claims and their support** (all human):

| Claim | Evidence | Reference |
|---|---|---|
| Cells are in the functionalis glands | Visium + smFISH map SOX9 functionalis and preGlandular states to the functionalis glands (rank 1) | Marečková et al. 2024, PMID:39198675; Garcia-Alonso et al. 2021, PMID:34857954 |
| Functionalis glands extend from the basalis glands towards the cavity | 3D histological reconstruction (rank 1) | Tempest et al. 2020, PMID:32476144; HECA |
| They are shed at menstruation | histology (rank 1) | PMID:32476144 |
| They regrow from the basalis glands | mtDNA lineage tracing (rank 1) | PMID:32476144 |
| SOX9 in the proliferative phase | scRNA-seq + Visium | PMID:34857954; PMID:39198675 |
| SCGB2A2 in secretory glandular epithelium | scRNA-seq, validated by IHC | PMID:34857954 |

**Atlas markers not used:** MKI67 (cycling only), SPP1 and S100P (not
checked in the literature), TRH and IHH (reported in basalis progenitors
too, Fitzgerald et al. 2026, PMID:42276064, and Garcia-Alonso 2021), MMP7.
SOX9 is also in the basalis, so the layer rests on location, not markers.

**Atlas location data** cannot separate functionalis from basalis: its ROIs
do not split the layers. The location rests on the published spatial work.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; every claim in the CL 3921 definition (location, shedding,
  regrowth from the basalis, SOX9 and SCGB2A2) has direct published human
  evidence.
confidence: high
confidence_reason: location and lineage rest on spatial transcriptomics,
  smFISH, 3D histology and lineage tracing, all human; each was checked in
  the paper text with ASTA snippet search.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check that the eight labels express SOX9 and
  SCGB2A2 by phase, and test the atlas markers for a better layer-specific
  set to add to the term.
term: none (requested as CL issue 3921 "glandular epithelial cell of endometrial
  functionalis"; interim CL:0009084)
class: new-term-needed
data: none (literature only; ASTA searches listed in the NTR draft)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```

## annotation-check — 2026-12-17

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `52cb43d`, folder
`projects/HCA_reproductive_atlas_v1`). The DE against siblings and per-gene
detection still wait for CAP.

**What the source atlases called the same cells**
(`h5ad_obs/coannotation_HCAfine_x_author.csv`, extract in `data`):

| Atlas label | HECA (Marečková 2024) label | Garcia-Alonso 2021 label |
|---|---|---|
| Epi_EndoGlandFun_Prof | SOX9_functionalis_II 6,132/6,570 (93%); SOX9_basalis 12 | SOX9 690/731 |
| Epi_EndoGlandFun_Prof_Cyc | Cycling 2,070, SOX9_functionalis_II 1,037 (of 3,532) | SOX9 685/847 |
| Epi_EndoGlandFun_lProf | preGlandular 3,500/3,939 | SOX9 802/906 |
| Epi_EndoGlandFun_emSec | Glandular 5,466/5,878 | Glandular 3,891/4,547 |
| Epi_EndoGlandFun_mSec | Glandular_secretory 7,253, Glandular 2,004 (of 9,510) | Glandular 5,394/5,614 |
| Epi_EndoGlandFun_lSec | Glandular_secretory_FGF7 646/689 | mostly "Other" |
| Epi_EndoGlandFun_Menstr | 3 cells (98.7% of its cells are from the Sanger menstrual fluid data) | none |

What this adds:

- **Location.** Our earlier sections said the atlas location fields cannot
  tell functionalis from basalis. The cells these labels share with HECA
  are HECA's functionalis states, and HECA mapped those states to the
  functionalis glands by Visium and smFISH: SOX9 functionalis I and II
  ("which we mapped to the functionalis glands") and preGlandular ("the
  preGlandular population to the functionalis glands ... further confirmed
  by smFISH") (Marečková et al. 2024, PMID:39198675). Only 12 Prof cells
  were HECA SOX9_basalis. Atlas-reporter's `reports/research_priorities.tsv`
  reaches the same view.
- **Phases are states of one type.** Each phase label lines up with one
  HECA cycle state. The atlas preprint's Extended Data Fig. 8D plots the
  Epi_EndoGlandFun states per donor ordered by cycle day (Cohen et al.
  2026, doi:10.64898/2026.06.10.731198, supplementary figure legends). This
  backs the assumption made in the mapping-check.
- **Some luminal cells mixed in.** Prof_Cyc has HECA SOX9_luminal 272 and
  Garcia-Alonso Lumenal 154; emSec has Garcia-Alonso Lumenal 621 (14%).
  Small, but check it when the data is on CAP. The atlas has its own luminal
  labels (Epi_EndoGlandLum_*), which Atlas-reporter suggests remapping to
  CL:4052050 luminal epithelial cell of endometrium.

**Atlas markers** (Supplementary Table 2B of the preprint, `media-4.xlsx`;
same as `cell_type_annotations.json`). Our tracker had only the positive
list:

| Label | Positive | Negative | Note |
|---|---|---|---|
| Epi_EndoGlandFun (L3) | PAX8 | PIFO, FOXJ1, WT1 | |
| Prof | SOX9, MMP7, TRH, IHH | S100P, SCGB2A2 | |
| Prof_Cyc | MKI67 | | |
| lProf | SOX9, TRH, IHH, SPP1, C2CDA2 | S100P, SCGB2A2 | C2CDA2 is not an HGNC symbol; probably C2CD4A. Ask the authors |
| emSec | SPP1, S100P, SCGB2A2 | PGR, SPDEF | PAEP up, "not specific" |
| mSec | SPP1, S100P, DPP4 | PGR, SPDEF | PAEP up, "not specific" |
| lSec | SPP1, DPP4 | PGR, SPDEF | PAEP up, "not specific" |
| Menstr | SPP1 | PGR, SPDEF | PAEP up, "not specific" |

These agree with the CL definition: SOX9 in the proliferative phase,
SCGB2A2 in the secretory phase and absent in the proliferative phase.

**Nothing else in the Atlas-reporter files bears on this term.** Checked:
CAS and `cl_mapping_triage.md` (nothing beyond the above); the Organ and
Developmental_stage tables (all uterus, all adult); the preprint's spatial
sample table (only two uterus Visium HD samples, labelled whole uterus, so
no layer data); the GWAS tables (Supplementary Table 4B; no significant
enrichment for these labels).

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported in part; the functionalis labels are the same cells the
  endometrial cell atlas (HECA) called its functionalis gland states, which
  HECA mapped to the functionalis glands, and each phase label matches one
  cycle state. The expression part of this step is still to do.
confidence: med
confidence_reason: >-
  The label match is strong (93% for Prof, 89-96% for lProf, emSec and lSec)
  but the HECA column is marked tentative by Atlas-reporter, and no
  expression data was looked at.
assumptions: Atlas-reporter's label-match tables taken as correct; HECA
  labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, finish this step with DE against the basalis and
  luminal siblings, and check the luminal cells mixed into Prof_Cyc and
  emSec.
term: none (CL:0020148 glandular epithelial cell of endometrial functionalis,
  from CL issue 3921, is in CL's development version, not yet in OLS4;
  interim CL:0009084 glandular epithelial cell of endometrium)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial/
versions: Atlas-reporter commit 52cb43d; OLS4 MCP
```

## literature-check — 2026-12-17

Whether two more atlas markers, PAX8 and FOXJ1 negative, should go into the
CL definition in a follow-up edit.

**PAX8.** Supported, but not specific to this term.
- Human: PAX8 is a nuclear marker of endometrial and endometriotic gland
  epithelium, negative in stroma (Arakawa et al. 2019,
  doi:10.1177/1933719119828095, IHC on 55 endometriosis samples); a
  Müllerian epithelial marker (Camboni and Marbaix 2021, review). One IHC
  study reports high PAX8 in the functional layer in 60% of controls (Chu
  et al. 2022, adenomyosis epigenomics).
- Mouse: PAX8 is in both luminal and glandular epithelium, not stroma (Fu
  et al. 2020, IHC and lineage tracing).
- So PAX8 marks all endometrial (Müllerian) epithelium. It does not separate
  functionalis from basalis glands, or glands from luminal epithelium. It
  would belong on a parent term such as CL:0009084, not on this one.

**FOXJ1 negative.** Supported for the atlas population, but wrong for the
CL term.
- FOXJ1, PIFO and TP73 mark the separate ciliated population; SCGB2A2 marks
  the glandular population (Garcia-Alonso et al. 2021, PMID:34857954).
- But the CL term is defined by location: 'glandular epithelial cell of
  endometrium' and part_of 'functional layer of endometrium'. CL:4030042
  glandular endometrial multiciliated epithelial cell is also under
  CL:0009084 (checked in OLS4 today), so a ciliated gland cell in the
  functionalis falls under the new term. "FOXJ1-negative" in the definition
  would contradict the axiom. The atlas keeps ciliated cells apart
  (Epi_EndoCil), so its functionalis labels are the non-ciliated cells, and
  the term still fits them.

**HECA state markers** (PMID:39198675), useful when the atlas is on CAP:
SOX9 functionalis II expresses KMO, IHH and EMID1; preGlandular expresses
OPRK1, SUFU, CBR3 and HPRT1; the late-secretory glandular state upregulates
FGF7. These describe states, so they are not proposed for the definition.

ASTA snippet searches run:
- `PAX8 expression in human endometrial glandular epithelium immunohistochemistry`
- `PAX8 immunostaining normal human endometrium glands nuclear positive stroma negative`
- `FOXJ1 ciliated cells endometrial epithelium unciliated glandular cells FOXJ1 negative single-cell`
- `PAX8 epithelial marker endometrium glandular luminal ciliated`, limited to PMID:39198675 and PMID:34857954

```verdict
step: literature-check
date: 2026-12-17
verdict: no change to the CL definition. PAX8 is cited but marks all
  endometrial epithelium; FOXJ1-negative fits the atlas cells but would
  contradict the term's location-based axiom, which includes ciliated gland
  cells.
confidence: high
confidence_reason: >-
  PAX8 rests on human IHC and a review; the FOXJ1 point follows from the
  CL axiom and the CL:4030042 placement, both checked in OLS4.
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  Markers that could separate functionalis from basalis glands need atlas
  expression data, which waits for CAP.
term: none (CL:0020148 glandular epithelial cell of endometrial functionalis,
  from CL issue 3921, is in CL's development version, not yet in OLS4;
  interim CL:0009084 glandular epithelial cell of endometrium)
class: new-term-needed
data: none (literature and ontology only)
versions: Asta Semantic Scholar MCP; OLS4 MCP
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
## Atlas-reporter gap-fill — 2026-12-17

Adds the Atlas-reporter files not used in the annotation-check above:
`cas.json`, the obs parquet, `traversal_output/`, `planning/`,
`reports/annotations*.xlsx`, `FIELD_PROVENANCE.md`,
`cl_mapping_revisions.tsv`, the other `notes/` files and other papers'
supplements. No new verdict; the annotation-check verdict above stands.

- **Tissue_ROI is set per dataset, not per cell.** Every uterus cell from
  Huang 2023, Marečková 2024, Tan 2022 and Wang 2020 is
  `Superficial_Endometrium`; every cell from Sanger_Endometrium, Burns 2026
  and Liu 2025 is `Endometrium`. That is why it cannot show the layer.
- **Menstrual stage mostly fits the phase labels:** Prof 80% proliferative,
  emSec 84% and mSec 94% secretory, Menstr 98% menstrual. lProf is 62%
  secretory (40% early secretory), which fits its full name "late
  proliferative/early secretory phase". lSec is 42% from hormone-treated
  samples. Caveat: the atlas re-staged 5 donors (4 Burns 2026, 1 Huang),
  probably from the cells, so for those donors the check is circular.
- **Ulrich 2024 labels:** Prof and lProf match Sox9-Glandular, Prof_Cyc
  matches HMGB2-Prolif, and mSec matches Gland-sec-progenitor-A and -B.
  Ulrich calls mid-secretory gland cells "progenitors", a naming clash with
  HECA.
- **HECA supplement** gives every functionalis state the location
  "Functionalis glands", which backs the location reading above.
- **Disease and donors:** lProf is 59% endometriosis (mainly Huang 2023);
  emSec is 21.5% `endometriosis_fibrosis` (Marečková 2024 only). lSec is
  52% one Wang 2020 donor, Menstr 37% one donor; the other labels have
  54–110 donors.
- **Nothing for this item** in `cl_mapping_revisions.tsv`,
  `FIELD_PROVENANCE.md`, `planning/`, `annotations*.xlsx` (same as CAS) or
  `traversal_output/`. `cas.json` adds nothing beyond Supplementary Table 2.
- **For the authors:** "Proliferative late" and "Proliferative Late" both
  occur.
- **No change proposed to CL:0020148.**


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
