# 095_human-reproductive-system-cell-atlas_vaginal-smooth-muscle-cell: vaginal smooth muscle cell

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
| Rationale | the organ-specific series exists for uterus and tube but stops there. |
| Tracker evidence | Atlas labels (2): L4:Mesen_VaginaSMCs_Lower_Fetal; L3:Vagina Smooth muscle cell \| Current mappings: - ; CL:0000192 smooth muscle cell (broad match; ungraded) \| Location evidence: Mesen_VaginaSMCs_Lower_Fetal [Organ_part=Vagina:0.91 Extragonadal:0.06] \|\| Vagina Smooth muscle cell [Organ_part=Vagina:0.91 Extragonadal:0.06] |

## mapping-check — 2026-12-10

**Read as:** smooth muscle cells of the vagina, from the L3 label `Vagina
Smooth muscle cell`. Its only L4 population is
`Mesen_VaginaSMCs_Lower_Fetal`, "Fetal lower vaginal smooth muscle" (91%
vagina by organ part; no markers in Supplementary Table 2). Adult smooth
muscle is one pooled population (`Mesen_SMCs`). The fetal "cervicovaginal"
population (row 094) may hold the upper vaginal smooth muscle. Same
situation as 094; same decision (Maria, 2026-12-10): request the anatomical
term and note the caveat.

**Searches** (OLS4, CL 2026-11-13): no vaginal smooth muscle term; CL's
vaginal terms are epithelial (CL:1001578, CL:0000436). Organ series:
CL:0002601 uterine, CL:4052022 fallopian tube; cervix requested as CL 3929.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed for the anatomy; no CL term places a smooth muscle
  cell in the vagina. The atlas population is fetal and lower-vaginal only.
confidence: med
confidence_reason: the CL gap is clear, but the only atlas evidence is a
  fetal population from the lower vagina, with no markers.
assumptions: annotation taken at face value
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1, user's decision).
term: none (proposed new term "smooth muscle cell of vagina"; interim
  CL:0000192 smooth muscle cell)
class: new-term-needed
data: none (ontology queries and atlas Supplementary Table 2 only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

| Claim | Evidence | Reference |
|---|---|---|
| Smooth muscle forms the muscular layer between lamina propria and adventitia (some also in the lamina propria) | histology, human | Hu et al. 2013, PMID:23915857 |
| Inner circular and outer longitudinal layers | review, human | Del Sorbo et al. 2025, PMID:41440976 |

No marker sentence: the atlas gives no markers for this population.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; the anatomy-based definition rests on human vaginal
  wall histology and a review.
confidence: med
confidence_reason: the layer structure is standard and supported, but the
  circular/longitudinal arrangement rests on a review, and the atlas
  population is fetal and lower-vaginal only.
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, compare Mesen_VaginaSMCs_Lower_Fetal with the
  fetal cervicovaginal population (094), and check whether the pooled adult
  smooth muscle includes vaginal cells.
term: none (proposed new term "smooth muscle cell of vagina" under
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
`projects/HCA_reproductive_atlas_v1`). DE against siblings and per-gene
detection still wait for CAP. Checked together with the vaginal stroma item.

**The CL term.** CL #3932 is open. PR #3933 (open, not merged) adds it
under the temporary id 9900002 (a placeholder, not a real CL id), as requested: smooth muscle cell
(CL:0000192) and part_of vagina (UBERON:0000996), definition and synonym
as in our request. Not in `cl-edit.owl` (downloaded today; no
`issues/3932`) and not in OLS4. The CLARA review on the PR passed it, with
the atlas-label comment left "uncertain" because the label is only in the
supplementary table.

**Where the cells come from** (`h5ad_obs/obs.categoricals.parquet`;
extract in `data`):

| Atlas label | Cells | Dataset and donors | Stage | Organ_part | Lorenzi et al. 2025 label (PMID:41407855) |
|---|---|---|---|---|---|
| Mesen_VaginaSMCs_Lower_Fetal | 1,311 | Lorenzi 2025 1,238 (donor Hrv69 1,214 = 93%); Garcia-Alonso 2022 73 (donor Hrv57) | 19 pcw (1,214); 14 pcw (73); 13 pcw (20) | Vagina 1,196; Extragonadal 73 | Lower Vagina SmMu 1,162 (89%) |
| Mesen_CervixVaginaSMCs_Fetal (cervix item) | 11,569 | Lorenzi 2025 11,552 | 12-21 pcw | cervix, vagina 6,401; uterus 1,957; uterus, cervix, upper vagina 1,867 | Cervix/Upper Vagina SmMu 9,365 (81%); Uterus SmMu 1,219 |
| Mesen_UGSSMCs (urogenital sinus item) | 383 | Lorenzi 2025 382 | mostly 13 pcw | uterus, cervix, vagina 191; lower tract 91 | Lower Vagina SmMu 226 (59%); Urogenital Sinus SmMu 143 |
| Mesen_SMCs (adult, all organs) | 41,488, of which 215 vagina | Li 2021 B 215 (donors N5 103, N1 75, N4 26) | adult, postmenopausal | Vagina 215 | none |

Where Lorenzi's "Lower Vagina SmMu" (1,405 cells) went in this atlas:
Mesen_VaginaSMCs_Lower_Fetal 1,162, Mesen_UGSSMCs 226, others under 10.

What this adds:

- **The lower fetal label is Lorenzi's lower vaginal smooth muscle.** 89%
  match. The upper/lower split for smooth muscle comes from Lorenzi, whose
  labels are "Cervix/Upper Vagina SmMu" and "Lower Vagina SmMu". So the
  atlas data do support the split here, but the upper vaginal smooth
  muscle is pooled with the cervix (Mesen_CervixVaginaSMCs_Fetal), not
  given its own label. That pooling is the cervical smooth muscle item's
  concern; it fits our reading that the cervicovaginal label may sit above
  both a cervical and a vaginal term.
- **One donor.** 93% of the lower fetal cells are from one 19 pcw donor
  (Hrv69). That donor's "Vagina" sample also gave 1,499 fetal urethral
  squamous cells, so it is a lower-tract sample, consistent with the label.
- **The 73 Garcia-Alonso 2022 cells** (14 pcw, Organ = Mesonephros,
  Organ_part = Extragonadal) do not fit a vaginal label. Small; check on
  CAP.
- **Overlap with the urogenital sinus smooth muscle label** (Courtney's
  item; mention only): 226 of Lorenzi's lower vaginal smooth muscle cells
  are in Mesen_UGSSMCs, 59% of that label. Mesen_UGSSMCs may be partly
  lower vaginal smooth muscle.
- **Adult vaginal smooth muscle exists, in the pooled label.** 215 adult
  vaginal cells are in Mesen_SMCs. The preprint says this muscularis SMC
  population (RERGL- and KCNAB1-, ACTG2+ and DES+) was "localised to the
  muscularis layers of the fallopian tube, vagina, myometrium and ovarian
  medulla" (Cohen et al. 2026, doi:10.64898/2026.06.10.731198,
  `media-1.txt`). This matches the CL definition (the muscular layer of
  the vaginal wall). But the preprint's spatial sample sheet (Supplementary
  Table 1C, `media-3 (2).xlsx`) lists no vaginal spatial sample, so ask the
  authors what the vaginal localisation rests on. The Li 2021 adult
  biopsies are full thickness from the pericervical (upper) vagina
  (Li et al. 2021, PMID:33397933).

**Markers.** The atlas gives none for the vaginal smooth muscle label
(Supplementary Table 2B, `media-4.xlsx`; same in
`cell_type_annotations.json` and `cas.json`). The pooled adult Mesen_SMCs
has ACTG2, MYH11, KCNMB1, DES, ATP1B1, CNN1, generic smooth muscle
markers. Lorenzi: smooth muscle is MYH11+ and forms a layer between the
inner mesenchyme next to the epithelium and the outer ligament; PGR is
"expressed at low levels ... in the smooth muscle of the upper vagina"
(PMID:41407855). Nothing here separates vaginal from cervical or uterine
smooth muscle, so no marker sentence for the definition.

**Nothing for this item in:** `media-5.xlsx` (macrophage and ILC DEGs
only), `media-6.xlsx` (GWAS/LDSC; only the pooled Mesen_SMCs tested, not
significant), `media-7.xlsx` (scATAC; no vaginal samples), `planning/`,
`traversal_output/`, `reports/research_priorities.tsv` and
`cl_mapping_triage.md` (no smooth muscle entry beyond the candidate row),
and the other papers' supplements.

```verdict
step: annotation-check
date: 2026-12-17
verdict: supported; the lower fetal label is the lower vaginal smooth
  muscle of Lorenzi et al. (89%), and adult vaginal smooth muscle is in the
  pooled Mesen_SMCs label, which the preprint places in the vaginal
  muscularis. The upper vaginal smooth muscle is pooled with the cervix.
  No change to the requested term is needed.
confidence: med
confidence_reason: >-
  The label match is strong, but most cells come from one 19 pcw donor, no
  markers are given, and no expression data was looked at.
assumptions: Atlas-reporter's parquet and label-match tables taken as
  correct; Lorenzi labels taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, compare the lower fetal label with
  Mesen_UGSSMCs and Mesen_CervixVaginaSMCs_Fetal, check the 73
  mesonephros cells, and look at the 215 adult vaginal cells in
  Mesen_SMCs.
term: none (requested "smooth muscle cell of vagina", CL issue 3932, PR
  3933 open with temporary id 9900002 (a placeholder, not a real CL id), not in CL's development version
  or OLS4; interim CL:0000192 smooth muscle cell)
class: new-term-needed
data: reports/human-reproductive-system-cell-atlas/raw/095_human-reproductive-system-cell-atlas_vaginal-smooth-muscle-cell/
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
