# 081_human-reproductive-system-cell-atlas_post-capillary-venular-endothelial-cell: post-capillary venular endothelial cell

Evidence dossier, started 2026-12-17 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:1000414` endothelial cell of venule |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | ACKR1, SELP, TNFRSF1A, SELE, ICAM1, AQP1, PLVAP |
| Rationale | Four annotations sit on CL:1000414 because CL has no post-capillary venule endothelium term. ACKR1/SELP/TNFRSF1A; the activated state adds SELE/ICAM1. |
| Tracker evidence | Atlas labels (4): L4:Endo_ven_pcv; L4:Endo_ven_apcv; L4:Endo_ven_tpcv; L3:Post-capillary venous endothelial \| Current mappings: CL:1000414 endothelial cell of venule (broad match) \| Location evidence: Endo_ven_pcv [Organ_part=Whole_Uterus:0.26 Endometrium:0.17] \|\| Endo_ven_apcv [Organ_part=Whole_Uterus:0.31 Fallopian Tube Fimbria:0.17] \|\| Endo_ven_tpcv [Organ_part=Myometrium:0.22 Whole_Uterus:0.20] \|\| Post-capillary venous endothelial [Organ_part=Whole_Uterus:0.24 Myometrium:0.16] |

## annotation-check — 2026-12-17

**Partial check: label context only, no expression data.** The atlas is
still not on CAP. This uses the files the Atlas-reporter project built from
the atlas h5ad and its supplements
(github.com/Cellular-Semantics/Atlas-reporter, branch
`HCA_reproductive_atlas_v1`, commit `52cb43d`, folder
`projects/HCA_reproductive_atlas_v1`). The DE against siblings and per-gene
detection still wait for CAP. No literature search was run.

**The CL term.** CL issue #3937 (open) asks for 'endothelial cell of
postcapillary venule'. PR #3962 (open, changes requested by a CL editor on
2026-12-16, then revised) adds it under a temporary id (9900000, given by the drafting agent). It is not
in today's CL master (`cl-edit.owl`, no hit for that id or
`issues/3937`) and not in OLS4. Its axiom is CL:0002139 and part_of
UBERON:0035428 postcapillary venule (checked in OLS4 today). The PR now has
the synonym "post-capillary venous endothelial cell" (xref the preprint) and
no rdfs:comment; the SELP clause no longer says "larger" collecting venules.

### What the labels are

From Supplementary Table 2B of the preprint (`inputs/media-4.xlsx`; same in
`cell_type_annotations.json`, `cas.json`, `inputs/cell_ontology_mapping.xlsx`):

| Label | L4 full name | Short name | Positive markers | Negative | Description |
|---|---|---|---|---|---|
| Endo_ven_pcv | (none; L3 only) | PCV | ACKR1, SELP, TNFRSF1A | none | none |
| Endo_ven_apcv | Activated post-capillary venous endothelial | aPCV | SELE, ICAM1, AQP1, PLVAP | none | none |
| Endo_ven_tpcv | Transitional post-capillary venous endothelial | tPCV | none | none | none |

All three sit under L3 'Post-capillary venous endothelial', L2 'Venous
endothelial' (broad label `Endo_ven`, marker ACKR1). The sibling L3 is
Endo_ven_hev (High endothelial venule). All map to CL:1000414 as "nearest"
in the authors' CL sheet. The preprint's Supplementary Note
(`supplements/.../media-1.txt`, "Organisation of the vascular endothelial
cells") lists PCV (ACKR1+/SELP+/TNFRSF1A+) and activated PCV
(SELE+/ICAM1+/AQP1+/PLVAP+). It does not mention the transitional state, and
it calls these "immune-interactive venous states". "apcv" = activated and
"tpcv" = transitional, but the atlas does not say what "transitional" means.

**Where the names come from.** Ulrich et al. 2024 (uterus, PNAS,
doi:10.1073/pnas.2404775121; JATS in `supplements/papers/10.1073_pnas.2404775121/`)
has three "postcapillary venule populations (PCVs, transitioning PCVs, and
activated PCVs)". By pseudotime, PCV (Endo-3) is a source population that
gives tPCV and then aPCV, and on a second branch Capillary and Tip. PCV and
tPCV are in both endometrium and myometrium; aPCV is most abundant in
endometrium in the late-secretory phase and much more abundant after
menopause. So in the source paper these are states on one trajectory, not
separate types. That backs the NTR's choice to treat them as states of one
type.

### What the source atlases called the same cells

From `h5ad_obs/coannotation_HCAfine_x_author.csv` and
`notes/subatlas_concordance.csv` (extract in `data`):

| Source | Endo_ven_pcv | Endo_ven_apcv | Endo_ven_tpcv |
|---|---|---|---|
| Ulrich 2024 (uterus) | PCV 2,378/3,119 (76%); tPCV 466; aPCV 178 | **Capillary 197/332 (59%)**; tPCV 73; aPCV 37 | tPCV 2,826/5,570 (51%); **Capillary 1,227 (22%)**; PCV 722; aPCV 577 |
| Ovary Sanger 2026 (unpublished) | Endo_Ven 668, **Endo_Cap 658**, Endo_Cap_VCAN+_activated 168 (of 1,510) | Endo_Cap 19/21 | **Endo_Cap 187/303 (62%)**; Endo_Ven 58; Endo_Art 50 |
| HECA (Marečková 2024; tentative) | Venous 378/378 | Venous 263/266 | Venous 982, Arterial 70 (of 1,052) |
| Garcia-Alonso 2021 (endometrium) | Endothelial ACKR1 1,327/1,327 | Endothelial ACKR1 276/277 | Endothelial ACKR1 1,827, SEMA3G 15 |
| Weigert 2025, Ulrich 2022, Lorenzi 2025, Garcia-Alonso 2022, Lardenois 2026 | generic "endothelial" only | generic only | generic only |

Read the other way (`raw/.../reverse_author_to_atlas.txt`, from the obs
parquet):

- Ulrich 2024 **aPCV** (2,402 cells): 1,236 (51%) went to atlas
  **Endo_cap**, 577 to tpcv, 178 to pcv, 134 to Endo_artery, and only 37 to
  Endo_ven_apcv. So the atlas's "activated PCV" is not the same set of cells
  as Ulrich's aPCV, even though it uses the name.
- Ulrich 2024 **Capillary** (1,656): 1,227 (74%) went to atlas
  **Endo_ven_tpcv** and 197 to apcv.
- Ulrich 2024 PCV (3,751): 2,378 to pcv, 722 to tpcv, 368 to Endo_ven_hev.
- HECA Venous (6,662): 3,055 (46%) to Endo_ven_hev, 982 tpcv, 378 pcv.

What this adds:

- **PCV is well supported.** Endo_ven_pcv matches Ulrich's PCV (76%), HECA
  Venous and Garcia-Alonso's ACKR1 endothelium (both 100% of the overlap).
  In the ovary it takes 85% of Sanger's Endo_Ven, but also many of its
  capillary cells.
- **The capillary–venule boundary moves between atlases.** tpcv takes
  most of Ulrich's capillary cells, and Ulrich's aPCV mostly became atlas
  capillary. "Transitional" may mean a capillary-to-venule transition, not a
  step after PCV as in Ulrich. This matters for the term, which is defined
  by location in the postcapillary venule. Check on CAP whether tpcv and
  apcv express ACKR1 (venular) or capillary markers.
- **apcv is mostly cells with only generic source labels** (Weigert 2025
  fallopian tube 1,476; Sanger_Uterus 1,201). Only 332 of its 4,851 cells
  have an Ulrich 2024 label. Atlas-reporter's `notes/asta_coverage.csv`
  also says 48% of apcv cells come from sources it could not reach.

### Organs, stages and other context

From `h5ad_obs/obs.categoricals.parquet` (35,647 cells; tables in `data`):

| | Endo_ven_pcv (13,904) | Endo_ven_apcv (4,851) | Endo_ven_tpcv (16,892) |
|---|---|---|---|
| Organ | uterus 7,870; fallopian tube 2,373; ovary 1,612; "reproductive tract" 1,397; vagina 461; mesonephros 170; cervix 21 | uterus 2,062; fallopian tube 1,925; ovary 784; vagina 80 | uterus 8,476; fallopian tube 6,082; vagina 1,731; ovary 586; cervix 17 |
| Organ_part (top) | whole uterus 3,609; endometrium 2,306; myometrium 1,955; FT isthmus 1,231 | whole uterus 1,486; FT fimbria 832; FT ampulla 828; whole ovary 751 | myometrium 3,756; whole uterus 3,316; FT isthmus 3,074 |
| Developmental stage | adult 11,287; **fetal 2,104** (6.5–21 pcw); paediatric 311; pubertal 198 | adult 4,844; paediatric 7 | adult 16,669; paediatric 165; pubertal 54 |
| Postmenopausal (Menstrual_stage) | 3,057 (22%) | **2,718 (56%)** | 6,285 (37%) |
| Donors | 219 | 91 | 157 |
| Disease | 89% control | 96% control | 97% control |

- **Many organs.** All three states are in uterus, fallopian tube, ovary and
  vagina. This fits the NTR's point that the term is not reproductive-only.
- **Fetal cells are in Endo_ven_pcv.** All 2,104 fetal venous cells
  (Lorenzi 2025 1,396 and Garcia-Alonso 2022 673, both labelled only
  "Endothelial" by their authors; includes 170 mesonephros cells) are
  Endo_ven_pcv. No fetal cell is apcv, tpcv or a plain venous label. Yet
  `cell_type_annotations.json` gives the label scope "adult" (sheet
  `endothelial_postnatal`). The GWAS table (`inputs/media-6.xlsx`, Supp
  Table 4B) uses "Post-capillary_venule_endothelial" for fetal ovary and
  fetal uterus. So for fetal cells "PCV" looks like the default venous
  label, not a claim about the vessel segment.
- **No plain venous cells.** The Supplementary Note lists "canonical venous
  cells", but no cell carries a plain `Endo_ven` fine label (checked in the
  parquet: Endo_ven exists only as the broad label). So every non-HEV venous
  cell, including large-vein endothelium if any was sampled, is called a
  post-capillary venule cell. The location in the label is the authors'
  call, not a measured one.
- **apcv is enriched after menopause** (56% of its cells, and ages 55–70
  are common). Ulrich 2024 also reports more aPCV after menopause, though
  the cell sets differ (above).
- **No spatial data at venule level.** The spatial sample sheet
  (`inputs/media-3 (2).xlsx`, sheet C) has two whole-uterus Visium HD
  samples and Xenium on fallopian tube and ovary only. Extended Data Fig. 3D
  and the main Figure 2 legend show ACKR1 as "venous/vessel endothelium" on
  a Xenium uterus section from donor A30, which is not in that sheet. No
  figure places the PCV labels in postcapillary venules.
- **GWAS:** no significant enrichment for venous or PCV endothelium (lowest
  q = 0.11; `inputs/media-6.xlsx` sheet B).

### Against the CL term (PR #3962)

- Parent and siblings checked in OLS4 today: CL:1000414 endothelial cell of
  venule has children CL:0002652 (HEV), CL:0008040 squamous endothelial cell
  of venule and CL:4033000 endothelial cell of venule of lymph node. No
  existing postcapillary term (OLS4 search). UBERON:0035428 postcapillary
  venule exists. No conflict.
- CL:0002543 vein endothelial cell is not an ancestor of CL:1000414 (OLS4
  ancestors of CL:1000414: CL:0002139, CL:0000071, CL:0000115). So the
  atlas's L2 `Endo_ven` → CL:0002543 is inconsistent with its children, as
  Atlas-reporter already flags (`notes/ANNOTATION_HIERARCHIES.md`,
  `notes/SOURCE_RECONCILIATION_for_authors.md`). The new term does not
  change this.
- Definition markers: the atlas's PCV markers include ACKR1 and SELP, which
  agree with the definition. TNFRSF1A is atlas-only and would need a
  literature check; the activated markers (SELE, ICAM1, AQP1, PLVAP) mark a
  state. Nothing here argues for changing the definition, synonyms or
  axiom.
- The term is defined by location. For the atlas, that location rests only
  on the label. This is a mapping question, not a term question: map
  Endo_ven_pcv (adult) to the new term; check apcv, tpcv and the fetal pcv
  cells on CAP first.

### Atlas-reporter's own output

- `reports/cl_new_term_candidates.tsv` gives 71,294 cells, twice the real
  35,647 (it seems to add the L3 node to its L4 children).
- The comment on Endo_ven_pcv in `cas.json` and `reports/annotations.xlsx`
  says "pericytes/etc." — boilerplate from another label.
- `reports/research_priorities.tsv` (P2) and `reports/cl_mapping_triage.md`
  agree a PCV term is needed; nothing more.

**Nothing for this item in:** `inputs/media-5.xlsx` (DEGs: macrophages and
ILC3 only), `inputs/media-7.xlsx` (scATAC), `traversal_output/`
(`cell_type_selection.json`, `subjects.json`, per-type folders),
`planning/` (only NEXT_STEPS.md repeating the `Endo_ven` flag),
`notes/EVIDENCE_COVERAGE_AUDIT.md`, `notes/ANNOTATION_INSPECTION.md`,
`reports/FIELD_PROVENANCE.md`, `reports/cl_mapping_revisions.tsv`, the
per-type reports, and the main text of the preprint (only the ACKR1 Xenium
legend). Among other papers' supplements, only Ulrich 2024 (above) and Li
et al. 2021 (vaginal wall, doi:10.1038/s41467-020-20358-y, which reports
"venule endothelial cells") mention venules; the atlas has no author-label
column for Li 2021.

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported in part; Endo_ven_pcv matches the source atlases'
  venular / ACKR1 endothelium (Ulrich 2024 PCV 76%, HECA Venous and
  Garcia-Alonso ACKR1 100%), and the source paper treats PCV, tPCV and aPCV
  as states on one trajectory. But apcv and tpcv took many cells that
  Ulrich 2024 and the Sanger ovary atlas called capillary, and all fetal
  venous cells were labelled pcv. The expression part of this step is still
  to do.
confidence: med
confidence_reason: >-
  The label overlaps are clear for pcv, but only a minority of apcv cells
  have a specific source label, no spatial data places these cells in
  postcapillary venules, and no expression data was looked at.
assumptions: Atlas-reporter's label-match tables taken as correct; source
  labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check ACKR1, SELP and capillary markers in
  apcv and tpcv (are they venular or capillary?) and in the fetal pcv
  cells, before mapping them to the new term.
term: none (endothelial cell of postcapillary venule, CL issue 3937, PR 3962
  open with a temporary id (9900000), not in CL master or OLS4; interim
  CL:1000414 endothelial cell of venule)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/081_human-reproductive-system-cell-atlas_post-capillary-venular-endothelial-cell/
versions: Atlas-reporter commit 52cb43d; OLS4 MCP; CL master cl-edit.owl downloaded 2026-12-17
```


## CELLxGENE availability — 2026-12-17

Checked the 22 source papers in Atlas-reporter's `paper_corpus.json`, and
the atlas's own source datasets, against the public CELLxGENE Discover
catalogue (curation API, 414 collections), by DOI and by title. No new
verdict; nothing here changes the CL term.

On CELLxGENE and relevant here:
- Ulrich 2024, uterus (collection ab6823e0): the blood endothelial datasets
  use CL:1000414 endothelial cell of venule; Ulrich's PCV, transitioning
  PCV and activated PCV cells are presumably among them (mapping is listed
  per dataset, not per author label). Once the post-capillary venule term
  is released, this is an obvious dataset to remap; that is for the authors
  or CELLxGENE curators.
- Weigert 2025, fallopian tube (collection 380ade76): one dataset.
These can stand in for expression checks (ACKR1, SELP, capillary markers)
until the atlas is on CAP.

Not on CELLxGENE: Lorenzi 2025 (developing reproductive tract), Marečková
2024 (endometrial cell atlas), Li 2021 (vagina), Guo 2023 (cervix), Huang
2023, Tan 2022, Wang 2020, the other endometrium studies, and the atlas
preprint itself. Tabula Sapiens (collection e5f58829) has a uterus dataset
but no cervix or vagina tissue.
