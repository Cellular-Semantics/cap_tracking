# Exact CL coverage of HCA atlases on CAP

Pulled 2026-11-30; updated 2026-12-01 to add kidney, adipose, optic nerve
and trabecular meshwork, whose HCA tags CAP has restored. How many cell sets
in the published Human Cell Atlas datasets on CAP have an exact Cell Ontology
(CL) term?

**Summary.** 52% of 971 cell sets have an exact CL term, counting terms we
have proposed but that are not yet applied on CAP. Switching to exact terms
that already exist in CL would raise this to 62%. Kidney accounts for half of
those quick fixes. Most of the rest need new CL terms. But many of those are
cell states, or clusters named by a marker gene, that CL would not be
expected to cover (see [section 5](#5-what-missing-means)).

## 1. What was counted

**Datasets.** On 2026-11-30, `cap datasets --consortium "Human Cell Atlas"`
returned 45 datasets in 11 projects. `cap-current-dataset` confirmed that
all 45 are the current published versions. Four more atlases (19 datasets)
had lost the tag when CAP republished them. They were scored the same day and
confirmed current:

| Atlas | Current project | Republished |
|---|---|---|
| Kidney | 1073 (datasets 3564, 3565) | 2026-10-27 |
| Adipose | 1089 (3605–3614) | 2026-11-23 |
| Optic nerve | 1080 (3588–3592) | 2026-11-23 |
| Trabecular meshwork | 1078 (3582, 3583) | 2026-11-23 |

By 2026-12-01 CAP had restored their tags: the same query returns 64
datasets, exactly the 45 plus these 19. The reproductive atlas, HCA-tagged in
October, is still untagged and is not counted.

**Cell sets.** A cell set is one label in a `cell-labels` labelset. Where a
project has several datasets, labels with the same labelset name and label
name are treated as one cell set. Where those copies have different CL terms
(4 cases), the most specific term is used.

**Left out:**

- The CELLxGENE `cell_type` labelsets in the neural organoid atlas and retina
  datasets 1152 and 1157 (92 cell sets). Their labels are CL term names, so
  they are exact by construction and say nothing about the author labels.
  Retina 1152 has only this labelset, so the retina scRNA-seq author labels
  are not in the count.
- PBMC Level_4, the finest level, as requested.
- Three amacrine labels in the optic nerve atlas. Amacrine cells are out of
  scope for the coming work (see the plan), and these were not scored.

**Sources of CL terms.**

- 13 projects: the CAS JSON export of each dataset (`cap download-urls`).
- PBMC (project 1090): no CAS JSON, h5ad or Seurat file is offered, and the
  cap-tools commands do not return CL terms for it. The terms were read from
  the HTML of each label's own page on celltype.info (77 pages), at the user's
  request. This is scraping, which the repo normally avoids. cap-tools should
  add a way to get these terms.
- Every CL term id was checked against OLS4: it exists, it is not obsolete,
  and its current name is used below.

**Level of checking.** This is step 2 of the ladder (mapping check). Each
label was taken at face value, with no expression data. The verdicts are
judgements made by Claude, not by a curator.

## 2. Categories

| Code | Meaning | Counted as exact? |
|---|---|---|
| **Exact** | The CL term means the same cell type as the label, ignoring species. A label's tissue or dataset context is allowed (e.g. "Artery" in an endothelial dataset → endothelial cell of artery). | yes |
| **Proposed** | We have proposed an exact term that is not yet on CAP: a tracker row with an existing proposed term, or one of our new-term requests that is now in CL. | yes |
| **Better term exists** | CL already has an exact term, but CAP uses a wrong or broader one, and nobody has proposed the fix yet. Includes copy errors on CAP. | no, but cheap to fix |
| **Need new terms** | CL has no exact term. Includes marker-named clusters, numbered clusters, cell states, and labels that differ from their term only by being fetal. | no |
| **Not a single type** | Unknown, low quality, a mix of types ("NK/T Cells"), or a state only ("Cycling"). | no |

Labels that differ from their CL term only by stage (e.g. "RPE_Fetal") are
counted as *need new terms*, since only species was to be ignored. There are
about 7 of these.

## 3. Coverage by atlas

"…of which immune" lists the *need new terms* cell sets that are immune cells.

| Atlas (project) | Cell sets | Exact | Exact + proposed | + better term exists | Need new terms | …of which immune | Not a single type |
|---|---|---|---|---|---|---|---|
| Breast (1035) | 11 | 10 | **91%** | 100% | 0 | — | 0 |
| Gut HGCA (1070) | 93 | 68 | **80%** | 89% | 10 | **7**: Follicle Associated Resident Macrophages, Homeostatic Macrophages, Tolerogenic cDC2, CD8 Effector Memory †, CD8 TRM †, CD4 tTreg, CD4 pTreg | 0 |
| PBMC (1090), Levels 1–3 | 53 | 41 | **77%** | 83% | 5 | **5** (all): DN T, DP T, NK adaptive, HSC Specialised, HSC-like/prog | 4 |
| Endoderm organoids HEOCA (604) | 58 | 43 | **76%** | 83% | 6 | 0 | 4 |
| Adipose (1089) | 53 | 40 | **75%** | 83% | 7 | **3**: Activated DCs, CD14⁺S100A8/9⁺ Monocytes, cDC2B | 2 |
| Lung HLCA core (684) | 61 | 45 | **74%** | 85% | 9 | 0 | 0 |
| Neural organoids (580) | 30 | 21 | **70%** | 70% | 7 | 0 | 2 |
| Trabecular meshwork (1078) | 19 | 8 | **68%** | 68% | 5 | 0 | 1 |
| Liver (1045) | 49 | 31 | **67%** | 71% | 12 | **2**: MAMLD1+ Trans Monocytes, Activated Monocytes | 2 |
| Optic nerve (1080) ‡ | 82 | 28 | **40%** | 54% | 35 | **7**: B_cell_activated, Macrophage_JUN+, _RORA+, _RRM2+, _VCAN+, Microglia_CENPP+, _RBMS3+ | 3 |
| RPE & choroid (1091) | 95 | 35 | **38%** | 43% | 52 | **8**: NK_cells_GNLY, NK_cells_ADAMTS17, NK_cells_XCL1, Monocytes_KYNU, Monocytes_FCN1, Monocytes_ADGRG3, Macrophages_MRC1, Macrophages_PLTP | 2 |
| Kidney (1073) | 184 | 62 | **35%** | 61% | 64 | **12**: CD4_memory_resident, CD8_memory_resident, CD8_activated_resident, Mφ_Resident_LYVE1+, Mφ_SPP1+, NK_CD56bright_CD16+, and 6 "activated" or "migratory" states (B, mast, neutrophil, 3 monocyte) | 8 |
| Ocular surface (1077) | 60 | 19 | **35%** | 42% | 25 | 0 | 10 |
| Retina (544) | 123 | 21 | **22%** | 22% | 95 | 0 | 1 |
| **All** | **971** | **472** | **52%** (+31 proposed) | **62%** (+97) | **332** | **44** | **39** |

† "CD8 Effector Memory" is mapped to the TEMRA term. "CD8 TRM" is mapped to
Tc17 cell, which looks like a copy error. CL has no CD8 TRM term.

‡ Optic nerve leaves out 3 amacrine labels (see section 1).

Leaving the *not a single type* labels out of the total changes the overall
figure only slightly (to about 54%).

The 7-month plan uses a narrower scope: no organoid atlases and no amacrine
cells, so 12 atlases and 794 cell sets. On that scope, strict coverage is 55%.
It also splits *need new terms* into states and real gaps. Section 4.4 gives
that split for the four atlases added here.

### Notes on PBMC

- **Better term exists (3):** the three Level_3 "Proliferating" labels for NK,
  CD4 T and CD8 T cells. The matching cycling terms exist: CL:4033071,
  CL:4033075 and CL:4033074.
- **Not a single type (4):** TCD8_innate (mapped to innate lymphoid cell),
  T_innate_like and T_unconventional (both mapped to central memory CD8 T
  cell), and B naive/transitional.
- **Datasets disagree:** "T CD8 EM" is mapped to central memory in 3619 and
  to effector memory in 3621. The effector memory term is used here.

### What the *proposed* column contains (31)

The 13 from the added atlases are listed in section 4.4. The other 18:

- Tracker proposals pointing to an existing exact term:
  - retina ganglion cells MG_ON, MG_OFF, PG_ON, PG_OFF and ipRGC (rows
    040–044);
  - DB5 → diffuse bipolar 5 cell (row 039);
  - liver Central Venous LSEC and Hepatic Artery (rows 035, 036);
  - ocular surface LPC and Schlemm Endothelium (rows 024, 019);
  - HEOCA club cells at level_1 (row 051);
  - RPE & choroid Melanocytes → uveal melanocyte (row 076).
- Gut terms created in CL from our new-term requests. CAP still shows the old
  mappings:

  | Label | New term | Request |
  |---|---|---|
  | Colonocyte Progenitors | colonocyte progenitor cell, CL:0019039 | 066 |
  | Mid Crypt Colonocytes | mid crypt colonocyte, CL:0019042 | 068 |
  | Enterocyte Progenitors | enterocyte progenitor cell, CL:0019037 | 069 |
  | Mid Villus Enterocytes | mid villus enterocyte, CL:0019041 | 070 |
  | Secretory Progenitors | gut secretory progenitor cell, CL:0019044 | 071 |
  | Submucosal Fibroblasts (S3) | submucosal gut fibroblast, CL:0020123 | 072 |

### What the *better term exists* column contains (97)

None of these are in the tracker yet. They are the quickest wins. The 62 from
the added atlases (kidney 47, optic nerve 11, adipose 4) are summarised in
section 4.4. The other 35:

- **Copy errors on CAP:**

  | Atlas | Label | Mapped to now | Exact term |
  |---|---|---|---|
  | Gut | Arteriolar Endothelial | angiogenic pericyte | CL:1000412 |
  | Gut | Transiently Amplifying Cells (TA) | paneth cell | CL:4047017 |
  | HEOCA | alveolar type 1 (AT1) cells | alveolar type 1 fibroblast cell | CL:0002062 |
  | Lung | SMG duct | acinar cell | CL:4033023 |
  | Ocular surface | Capillary | endothelial cell of artery | CL:0002144 |

- **Terms that are too broad:**
  - cDC1 and cDC2 types → CL:0002394 / CL:0002399;
  - migratory DCs → CL:4047054;
  - CD4 Tfr → CL:0009113;
  - CD4 Naive → CL:0000895;
  - CD8 IEL → CL:0000796;
  - NK CD16± → CL:0000939 / CL:0000938;
  - cycling macrophage and T cell terms (CL:4033076, CL:4033069), and the
    three PBMC proliferating labels above;
  - lactocyte → CL:0002325;
  - subpleural fibroblast → CL:4052029;
  - lung interstitial macrophage → CL:4033043;
  - bronchial submucosal gland mucous cell → CL:4033022;
  - respiratory basal cell → CL:0002633;
  - uveal melanocyte → CL:4030000;
  - scleral cell → CL:0000347;
  - limbal epithelial stem cell → CL:4033093;
  - pit cells → foveolar cell of stomach, CL:0002179;
  - mLTo cells → CL:0020000;
  - Tuft Progenitors → immature intestinal tuft cell, CL:0019047;
  - venular endothelial → CL:1000414.
- **Changed by CL itself:** HEOCA "colonocytes" maps to CL:1000347. CL has
  since renamed that term "crypt top colonocyte" (see section 6). The general
  term is now CL:0019036.

## 4. Where the gaps are

### 4.1 Retina (544): 95 missing types

| Cell class | Covered (exact or proposed) | Missing | Current mapping of the missing ones | Datasets | Cells in missing types | New-term request |
|---|---|---|---|---|---|---|
| Amacrine: numbered HAC clusters | 0 | **75** | GABAergic amacrine 56 · glycinergic amacrine 9 · amacrine cell only 10 | 1155, 1156 | ~440k | 049, blocked (one term for 10 clusters; needs work) |
| Amacrine: named types (VIP, nNOS, PENK, CAI, CAII, SEG, SEG\*, VG3, VG3\*) | 2 (AII, AII\*) | **9** | GABAergic 5 · glycinergic 4 | 1155, 1156 | ~60k | none |
| Starburst amacrine ON / OFF (incl. OFF-SAC\*) | 0 | **3** | starburst amacrine cell | 1155, 1156 | ~20k | 045, drafted |
| Ganglion: numbered HRGC clusters | 5 (all proposed) | **6** | retinal ganglion cell | 1153, 1156 | ~30k | none |
| Bipolar | 12 (11 exact, DB5 proposed) | **2** (DB4a, DB4b) | diffuse bipolar 4 cell | 1154, 1156, 1157 | ~49k | 046, drafted |
| Photoreceptors, horizontal cells, glia, RPE | 8 | 0 | — | 1156 | — | — |

- Amacrine cells account for 87 of the 95 gaps (92%). Bipolar cells are
  almost fully covered.
- Ten HAC clusters are mapped only to "amacrine cell". Their curators did not
  call them GABAergic or glycinergic.
- ML_Cone (L and M cones together) is counted as *not a single type*.
- The starred labels (AII\*, SEG\*, VG3\*, OFF-SAC\*) are separate cell sets.
  What the star means has not been checked.
- The tracker marks the ganglion cell and DB5 edits (rows 039–044) as done,
  but the CAS export still shows the old terms. They are counted as
  *proposed*.

### 4.2 RPE & choroid (1091): 52 missing types

| General type | Missing | Labels | Notes |
|---|---|---|---|
| **Fibroblast** | **21** | snRNA all cells/stroma (3632/3634): APOD+, C3+, FGF7+, IL6+, LPL+, MEDAG+, PI16+, SOX6+, TRDN+, WDR45B+, ZMAT4+ · scRNA (3631): CCL2, PI16, PTPRD · snRNA v1 (3629): SMOC2, COL25A1 (also in 3631), plus 5 fetal (GRHL2, NR2F1, NR2F1_TOP2A, RERG, TAFA2) | All mapped to "fibroblast". The 5 fetal clusters are tiny (4–800 cells). PI16 appears twice under different names. |
| **RPE** | **11** | INSYN2B+, TENM4+, LGI1+, TUBA1A+, CST3+, CDK2AP2, EYA4, PLS1, plus 3 fetal (RPE_Fetal, Fetal_HMX1, Fetal_KCND2) | All mapped to "retinal pigment epithelial cell". |
| **Immune** | **8** | NK: GNLY, ADAMTS17, XCL1 · monocyte: KYNU, FCN1, ADGRG3 · macrophage: MRC1, PLTP | Marker-named subclusters. |
| **Schwann cell** | **4** | nonmyelinating SETBP1+, CTNND2+, Repair-like, nonmyelinating Fetal | Small (26–628 cells each). |
| **Melanocyte** | **3** | CADPS2+, PTPN1+, PDGFD+ | Uveal melanocyte (CL:4030000) exists and could be their parent. |
| **Pericyte** | **2** | ADAMTS2+, CPM+ | |
| **Smooth muscle** | **2** | DGKI (3629) and DGKI+ (3632/3634) | One cell type annotated twice, under two names. |
| **Endothelial** | **1** | Fenestrated_capillary_fetal | Differs from its term only by being fetal. |

- 40 of the 52 are clusters named by a marker gene inside types CL already
  has.
- The tissue is annotated several times over: snRNA v1 (3629), scRNA (3631)
  and snRNA all cells/stroma (3632/3634) each use their own names. Matching by
  name cannot merge them. There are probably 30–35 distinct biological gaps,
  not 52.
- Also *not a single type* (2): Postcapillary_venules_lowqual and
  Megakaryocytes/platelets.

### 4.3 Ocular surface (1077): 25 missing types

| General type | Missing | Labels | Notes |
|---|---|---|---|
| **Corneal epithelium, by layer/stage** | **8** | scRNA (3579/3580): Corneal_basal_lTAC, Corneal_suprabasal_PMC, Corneal_superficial_TDC · snRNA/fetal (3578/3581): Epi-TAC, Epi-PMC, Epi-TDC, Epi-TDC/PMC, Corneal_Superficial_Epi | Two naming schemes for the same stages: TAC (transit amplifying) → PMC (post-mitotic) → TDC (terminally differentiated). Most are mapped only to "epithelial cell". |
| **Limbal epithelium** | **6** | Limbus_Epi, Limbus_Epi-C1, -C2, Limbus_suprabasal_eTAC_CorFate, …_ConjFate, Limbus_superficial_TDC_like | The only limbal term is the stem cell (CL:4033093). |
| **Conjunctival epithelium, by layer** | **3** | Conj_basal, Conj_suprabasal, Conj_superficial | Mapped to the general conjunctival epithelial cell term. |
| **Corneal stroma / fibroblast** | **3** | Fetal Keratocytes, Fetal Fibroblasts, Limbus Fibroblasts | "Limbus Fibroblasts" is mapped to keratocyte, which is probably wrong. |
| **Corneal endothelium** | **2** | Corneal Endothelium_C1, _C2 | Subclusters of an existing term. |
| **Vascular endothelium** | **2** | CC_VenEndo (collector channel), Venule_postCapillary | A collector channel endothelial term would be a reasonable request. Venule_postCapillary is mapped to capillary. |
| **Melanocyte** | **1** | Conj_Melanocytes | No conjunctival melanocyte term. |

- 17 of the 25 are epithelial cells at one stage of differentiation. A grid of
  about 9 terms (cornea, limbus and conjunctiva × basal/TAC,
  suprabasal/PMC and superficial/TDC) would cover nearly all of them.
  Tracker row 022 already says that terms for these stages are needed. This
  is the largest single gain available across all the atlases.
- Also *not a single type* (10):
  - mixed fibroblast labels: Limbus/Sclera ×3 and Uveal/TM (the largest has
    about 108k cells);
  - Unknown Epithelium, Unknown-DCN+, NK/T Cells, Macrophages/Monocytes;
  - Fetal Endothelium and Endothelial Progenitors, Fetal_Epi/LSC/LPC.

### 4.4 Kidney, adipose, optic nerve and trabecular meshwork

These four were scored with the plan's finer split: *need new terms* is
divided into **states** (a type CL has, in an activated, adaptive, cycling or
marker-named form) and real **gaps**. **Type-level** coverage counts states
as covered by their type.

| Atlas | Cell sets | Strict (exact + proposed) | + better term | Type-level | Better term | States | Gaps | Not a type |
|---|---|---|---|---|---|---|---|---|
| Kidney (coarse + fine) | 184 | 35% | 61% | 88% | 47 | 50 | 14 | 8 |
| Adipose (lvl2 + lvl3) | 53 | 75% | 83% | 87% | 4 | 2 | 5 | 2 |
| Optic nerve | 82 | 40% | 54% | 85% | 11 | 26 | 9 | 3 |
| Trabecular meshwork | 19 | 68% | 68% | 89% | 0 | 4 | 1 | 1 |

- **Kidney:**
  - **Mostly a mapping problem.** CL already has exact terms that the atlas
    doesn't use: proximal tubule S1–S3, early and late DCT, alpha- and
    beta-intercalated cells, vasa recta, glomerular capillary, cortical and
    medullary fibroblasts, kidney resident macrophage, and immune subtypes.
  - **One wrong mapping:** "ATL" (thin ascending limb) is mapped to a thick
    ascending limb term. The right term is CL:1001107.
  - **States (50):** KPMP's adaptive (`a`), degenerative (`d`) and cycling
    (`cyc`) clusters, plus activated immune and endothelial clusters.
  - **Gaps (14):**
    - resident memory CD4 and CD8 T cells (3);
    - LYVE1⁺ and SPP1⁺ macrophages (2);
    - CD56bright CD16⁺ NK (1);
    - EC-AEA, afferent and efferent arteriole endothelium together (3);
    - perivascular fibroblasts (2);
    - REN⁺ mesangial cells (1);
    - papillary epithelium subclusters PapE1/2 (2).
  - **Proposed (3):** VSMC_REN and VSMC_REN+ (row 055) and Norn_cells
    (row 056).
  - **To check:** DTL1/2/3 were mapped on the assumption that they follow
    KPMP naming.
  - **Tracker rows out of date:**
    - Row 056: the Norn cell term now exists (CL:0020120).
    - Row 055: VSMC_REN has an exact term, CL:0019004.
- **Adipose:**
  - "CD56⁺CD16⁻ Immature NK cells" is mapped to immature NK *T* cell. The
    right term is immature natural killer cell, CL:0000823.
  - PPARG⁺ ASPCs → preadipocyte CL:0002334.
  - Gaps: the other ASPC subtypes (DPP4⁺, EPHA3⁺, IGFBP2⁺, TENM2⁺) and cDC2B.
  - The tracker has no adipose rows.
- **Optic nerve:**
  - DB3b is mapped to flat midget bipolar cell; the right term is
    CL:4033030.
  - DB4a/b and the four RGC ON/OFF types have exact terms.
  - Gaps (9):
    - astrocytes of the optic nerve, the optic nerve head, and both (3);
    - dura, arachnoid and lamina cribrosa fibroblasts (3; tracker rows
      007–010);
    - Pigmented_cell_1/2 (2), still unresolved;
    - postcapillary venule endothelium (1).
  - States (26): marker-named subclusters of oligodendrocytes, OPCs,
    astrocytes, microglia, macrophages, pericytes, smooth muscle, venules and
    RPE.
- **Trabecular meshwork:** 5 labels are covered by tracker proposals (beam
  A/B, JCT, Schlemm, uveal melanocyte; rows 001–006). The one real gap is the
  ciliary body fibroblast (request 004). The 4 states are numbered NPCE and
  pericyte subclusters.

## 5. What "missing" means

*Need new terms* mixes two kinds of gap:

1. **Real CL gaps.** Examples:
   - the ocular surface epithelial grid;
   - gut tTreg and pTreg;
   - the named retinal amacrine types, DB4a/b and starburst ON/OFF;
   - a collector channel endothelial cell.
2. **Clusters below the level CL should model.** Examples:
   - most of RPE & choroid;
   - the liver hepatocyte and cholangiocyte marker clusters;
   - the kidney adaptive, degenerative and cycling states;
   - the optic nerve marker-named subclusters;
   - probably the numbered HAC and HRGC retina clusters.

Leaving group 2 out of the total would answer a different question: how much
of what CL *should* cover is covered. RPE & choroid would then go from 38% to
roughly 75–80%. That re-scoring has not been done yet.

## 6. Other things found

- **CL has changed what some old ids mean.** CL:1000347 was "colonocyte" and
  is now "crypt top colonocyte"; the general term is now CL:0019036.
  CL:0000584 was "enterocyte" and is now "mature enterocyte". Broad mappings
  to these ids (e.g. HEOCA "colonocytes") changed meaning without anyone
  editing them.
- **Several CL terms changed name after CAP recorded them** (22 cell sets).
  Examples: "early colonocyte" → "lower crypt colonocyte", and "luminal
  hormone sensing cell" → "luminal hormone-sensing cell of mammary gland".
- **HCA tags lost on republishing.** Kidney, adipose, optic nerve and
  trabecular meshwork lost the HCA tag when CAP republished them. That cut the
  HCA list from 61 datasets in October to 45 on 2026-11-30. CAP restored the
  tags by 2026-12-01 (64 datasets). The reproductive atlas is still untagged.
  Worth checking after every republish.
- **The tracker uses old project ids** for republished atlases: ocular surface
  565 → 1077, RPE & choroid 1058 → 1091, gut 1030 → 1070. Rows were matched
  to the current versions by label name.

## 7. Data

Raw tables are in `reports/coverage/raw/` (gitignored):

| File | Contents |
|---|---|
| `hca.json` | HCA dataset list from `cap datasets`, 2026-11-30 (45) |
| `hca_1201.json` | The same list on 2026-12-01, after the tags were restored (64) |
| `kidney_judged.tsv` | One row per kidney cell set, with category (`Sst` state, `S` gap) |
| `other3_judged.tsv` | The same for adipose, optic nerve and trabecular meshwork (`OUT` = amacrine, not scored) |
| `labels.tsv` | Every cell label in the 34 CAS JSON exports, one row per dataset |
| `cellsets_judged.tsv` | One row per cell set (9 projects), with the CL term, category (`E` exact, `P` proposed, `F` better term exists, `S` need new terms, `X` not a single type), note, and `cxg` flag for the left-out `cell_type` labelsets |
| `pbmc_labels.tsv` | PBMC Level 1–3 labels and their CL terms, per dataset |
| `pbmc_judged.tsv` | One row per PBMC cell set, with category |
