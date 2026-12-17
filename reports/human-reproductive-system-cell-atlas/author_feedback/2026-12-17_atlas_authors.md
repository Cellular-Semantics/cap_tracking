# Feedback for the authors of the Human Female Reproductive System Cell Atlas v1

*Draft, 2026-12-17, for Maria to review and send. Not posted anywhere.
Covers the labels behind Maria's new CL term requests (CL #3903). Every
number below was re-checked on 2026-12-17 against the atlas obs table
(`integrated_scvi_all_tissues_cellxgene_filtered.h5ad`, via the
Atlas-reporter copy `obs.categoricals.parquet`, 2,235,448 cells) and
Supplementary Tables 1, 2 and 4 of the preprint (Cohen et al. 2026,
doi:10.64898/2026.06.10.731198).*

---

Dear authors,

We are requesting new Cell Ontology (CL) terms for several cell types in
the Human Female Reproductive System Cell Atlas v1, so that its labels can
be mapped to precise terms. While checking the labels against the obs
table and the supplementary tables, we found some points we would like to
ask you about. Most are questions, not errors; a few look like slips that
are easy to fix. They are grouped by label, with the most important first.

## 1. Supplementary Table 2: fetal vaginal stroma markers look swapped

In Supplementary Table 2B:

- `Mesen_VaginaFib_Upper_Fetal` (upper vaginal stroma): SRD5A2; FENDRR
- `Mesen_VaginaFib_Lower_Fetal` (lower vaginal stroma): SRD5A2; GAP43

Lorenzi et al. (Nature 2026, the source of these cells) describe the
reverse: Müllerian-derived (upper) vaginal mesenchyme is SRD5A2+ GAP43+,
and urogenital sinus-derived (lower) vaginal mesenchyme is SRD5A2+ FENDRR+.
Your urogenital sinus fibroblast rows (upper GAP43; TNC, lower FOXF1;
FENDRR) match Lorenzi, so we think the two vaginal rows were swapped.
Could you check?

## 2. `Mesen_VaginaFib_Lower_Fetal` comes from one ovary sample

619 of its 645 cells come from one Garcia-Alonso 2022 donor (F86) at 7.5
pcw, in a sample recorded as Organ "Ovary", Organ_part
"Gonad_and_extragonadal", sorted into CD45+ and CD45− fractions. Only 26
cells come from Lorenzi 2025, and none of them are cells Lorenzi called
"Lower Vagina Mese".

Lorenzi's 3,228 "Lower Vagina Mese" cells went mainly to
`Mesen_CorpusSpongiosumFib_Fetal` (1,505) and the urogenital sinus
fibroblast labels (1,170: 813 lower, 357 upper).

Is this label meant to be lower vaginal stroma? If so, could you say
what places these gonad-sample cells in the lower vagina?

## 3. `Epi_EndoGlandBas` (endometrial basalis glands) is almost all one sample

708 of the 748 cells come from one sample, GSM6605433 (Huang 2023): one
donor, age 24, endometriosis, early proliferative phase. The same sample
also gave 491 `Epi_EndoGlandFun_Prof` cells.

The location fields cannot confirm the layer: Tissue_ROI seems to be set
per dataset rather than per sample. For example, every Huang 2023,
Marečková 2024, Tan 2022 and Wang 2020 uterus cell is
"Superficial_Endometrium", and every Sanger_Endometrium, Burns 2026 and
Liu 2025 cell is "Endometrium".

Questions:
- What supports the basalis identity of this cluster: markers, a spatial
  check, or the match to HECA's SOX9 basalis state?
- Could it be basalis-like cells in the functionalis of a donor with
  endometriosis, or a sample-specific cluster?
- Is the same population found in any other donor?

## 4. `Epi_EndoGlandBas_WIF1`: basalis state or non-cycling glands?

This label (1,694 cells) has almost no match in the source atlases' own
labels (13 HECA, 6 Garcia-Alonso 2021, 23 Ulrich 2024 cells). Half of it
(868 cells) is one Garcia-Alonso 2021 donor (A16). Much of the rest comes
from hormone-treated Sanger_Endometrium donors and postmenopausal
Sanger_Uterus samples. Is WIF1+ a basalis state, or a state of glands that
are not cycling? This affects which CL term it should map to.

## 5. `Mesen_CervixFib_Fetal` includes ligament mesenchyme

Of its 11,916 cells, 5,640 (47%) are cells Lorenzi called "Cervix/Vagina
Lig" (ligament mesenchyme), and 3,377 (28%) are Lorenzi "Cervix Mese".
For the uterus, the atlas keeps ligament fibroblasts as their own label
(`Mesen_UterusLig_Fetal`). Should cervicovaginal ligament mesenchyme also
be separate?

Also: 4,253 of Lorenzi's 8,232 "Cervix Mese" cells (52%) went to
`Mesen_UterusFibs_Fetal` rather than to the cervical label. Is that
intended?

## 6. `Mesen_CervixVaginaSMCs_Fetal` spans cervix and upper vagina

81% of its 11,569 cells are Lorenzi "Cervix/Upper Vagina SmMu", and its L4
name is "Fetal cervicovaginal smooth muscle", but its L3 is "Cervix Smooth
muscle cell". 1,957 cells (17%) come from samples recorded as uterus only.
Could the L3 name say cervicovaginal, to match? We ask because the L3 name
decides whether the population maps to a cervix-only term.

## 7. Post-capillary venous endothelial states (`Endo_ven_apcv`, `Endo_ven_tpcv`)

- Neither has a description in Supplementary Table 2, and `Endo_ven_tpcv`
  has no markers. What does "transitional" mean here: between capillary
  and venule, or a step after PCV, as in Ulrich et al. 2024?
- The atlas states do not line up with Ulrich 2024's own labels for the
  same cells. Of Ulrich's 2,402 aPCV cells, 1,236 went to `Endo_cap` and
  only 37 to `Endo_ven_apcv`. Of Ulrich's 1,656 Capillary cells, 1,227
  went to `Endo_ven_tpcv`. Is this expected?
- `Endo_ven_pcv` includes 2,104 fetal cells, although the label is listed
  under the postnatal endothelial sheet.
- In the atlas's CL mapping table (`cell_ontology_mapping.xlsx`, sheet
  "Final"), the parent `Endo_ven` maps to CL:0002543 vein endothelial cell. CL:1000414 endothelial cell of
  venule is not a subclass of CL:0002543, so the venule labels sit outside
  their parent's term. CL:0000071 blood vessel endothelial cell would be a
  safe parent.

## 8. `Epi_PrepuceSquamous_Fetal` (preputial squamous epithelium)

- 2,074 of its 2,097 cells are Lorenzi "Preputial Lamina Epi". Could
  "preputial lamina epithelial cell" be listed as the alternative label in
  Supplementary Table 2? Its negative markers and description are blank.
- 324 cells (15%) are from 5.6–9 pcw. Is the preputial lamina present at
  these ages, or are these cells genital tubercle surface epithelium?
- Of Lorenzi's 2,666 preputial lamina cells, 592 (22%) went to other labels
  (273 `Epi_GenitalSurf_Fetal`, 124 `Epi_UGS_Undiff`, 104
  `Epi_Vagina_Lower_Fetal`, 38 `Epi_UrethralSquamous_Fetal`).

## 9. Sample metadata

- Sample HD_F_GON13841332 (donor Hrv245, 15 pcw) has Organ_part "uterus,
  cervix, vagina", but it contributes 1,684 `Mesen_LabiaFib_Fetal`, 700
  `Epi_GenitalSurf_Fetal` and 409 `Epi_PrepuceSquamous_Fetal` cells. Should
  external genitalia be added to its Organ_part?
- Sample HD_F_GON15265554_Hrv276 (external genitalia, 12 pcw) is marked
  in_HCAv1 = yes in Supplementary Table 1, sheet D, but we found no cells
  from it in the h5ad.
- The spatial sample sheet (Supplementary Table 1, sheet C) lists no
  cervix or vagina samples, and no uterus Xenium sample. The figure legends
  show Xenium sections from donors A30 (whole uterus) and D72
  (endocervix), and the Supplementary Note says adult organ-wall smooth
  muscle was localised to the vaginal muscularis. Could the missing
  spatial samples be added?
- `Mesen_VaginaFibs` (adult vaginal stroma): 1,388 of its 1,463 cells come
  from one Li 2021 donor (N3). In the other four Li donors, fibroblasts went
  to `Mesen_AdvFibs_PI16low` instead (e.g. N2: 1,173 vs 19). Is the split
  between stroma and adventitial fibroblasts here a donor effect?
- 73 cells in `Mesen_VaginaSMCs_Lower_Fetal` come from Garcia-Alonso 2022
  donor Hrv57, recorded as Organ_part "Extragonadal". Is that right for a
  lower vaginal label?
- `Mesen_EndoGlandBas` is basalis stroma (98% Ulrich 2024 myometrium
  samples; Ulrich called it dS2), but its name contains "Gland", which is
  easy to confuse with the basalis gland epithelium. Would
  `Mesen_EndoStromalFib_Bas` or similar be clearer?

## 10. Small fixes

- Supplementary Table 2B, `Epi_EndoGlandBas` description: "defiend",
  "eptihelial progenitos".
- Supplementary Table 4B uses `Epi_Endo_GlandBas*`; elsewhere
  `Epi_EndoGlandBas*`.
- Organ_part values: "Mentrual fluid"; "fallopian tube, uterux, cervix,
  vagina".
- Clinical_diagnosis: "endmetriosis stage IV".
- Menstrual_stage has both "Proliferative late" and "Proliferative Late".
- Label spelling differs between tables and the h5ad:
  `Mesen_CervixFib` (Table 2A) vs `Mesen_CervixFibs` (Table 2B, h5ad);
  `Mesen_VaginaFib_Upper_Fetal` (tables) vs `Mesen_VaginaFibs_Upper_Fetal`
  (h5ad).
- L2 is "Stromal-interstitial fibroblasts" for the adult cervix and vagina
  stroma but "Stromal-interstitial fibroblast" for the fetal ones, so each
  "... stroma" L3 sits under two near-identical parents.
- In the h5ad, `Mesen_CervixFib_Fetal` has L3 (`celltype_HCA_ontology_level3`)
  "unknown" for all 11,916 cells, but Supplementary Table 2 gives "Cervix
  stroma".
- Supplementary Table 2B, `Endo_ven_pcv` markers mix separators
  ("ACKR1,SELP;TNFRSF1A"); several L4 names end in a space (e.g.
  "Activated post-capillary venous endothelial ").
- The obs Dataset value is "Lorenzi 2025" for E-MTAB-15475, while the
  preprint cites Lorenzi et al. 2026.

Thank you for making the atlas and its metadata so complete; it made these
checks possible.

Best wishes,
Maria Keays

---

## Notes for Maria (not for sending)

- **Re-checked and dropped** (subagent claims that did not hold up):
  - "HD_F_GON15265554 not marked in_HCAv1": it is marked yes; the real
    point is that the h5ad has no cells from it (kept, reworded).
  - "No cells carry a plain Endo_ven label although the Supplementary Note
    mentions canonical venous cells": `Endo_ven` is an L2 parent row in
    Table 2B with marker ACKR1, so the point is weak. Dropped.
  - "L3 'Cervix Smooth muscle cell' has no CL mapping": that came from
    Atlas-reporter's CAS build, not the authors' tables; the L4 row maps to
    CL:0000192. Dropped.
- **Softened:** Tissue_ROI is "mostly" per dataset; Garcia-Alonso 2021
  and Sanger_Uterus have mixed values.
- **Left out because they need a literature check first:** when the
  preputial lamina forms (point 8 asks instead of stating); whether there
  is a vagina to sample at 7.5 pcw (point 2 asks instead of stating);
  HOXA13-negative adult vaginal stroma vs Lorenzi's HOXA13+ fetal lower
  vaginal mesenchyme (fetal vs adult, so not a clear conflict).
- **Atlas-reporter's own errors** (for its maintainers, not these authors):
  `cl_new_term_candidates.tsv` double-counts cells for several rows;
  `research_priorities.tsv` calls `Mesen_CervixFibs` and `Mesen_VaginaFibs`
  new Sanger data (they are Guo 2023 and Li 2021); the `cas.json` comments
  for `Endo_ven_pcv` and `Epi_EndoGlandBas` carry "pericytes/etc."
  boilerplate; the upper fetal vaginal stroma label's scope is marked
  "adult".
- Sources and numbers: the evidence files for each item (annotation-check
  sections of 2026-12-17) and the raw extracts under `raw/{item}/`.
- Who to send it to, and how (email, GitHub issue on the atlas repo, or
  the HCA reproductive network), is for you to decide.
- `cell_ontology_mapping.xlsx` came to us as an Atlas-reporter input; we
  assume it is the authors' own mapping table, but check before citing it
  to them.
