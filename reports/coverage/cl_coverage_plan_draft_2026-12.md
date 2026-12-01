# CL coverage of HCA reference atlases: 7-month plan (draft 2)

Draft, 2026-11-30, for discussion. It builds on
[`hca_exact_cl_coverage_2026-11-30.md`](hca_exact_cl_coverage_2026-11-30.md)
(the baseline) and a literature sweep run on the same day.

Changes from draft 1:

- **Kidney, adipose, optic nerve and trabecular meshwork are now in scope.**
  They lost the HCA tag on CAP when they were republished; we assume that was
  a mistake.
- **Throughput is sized on review capacity:** 2 curators plus David. A
  trained curator managed 20–30 terms a month before agents.
- **Cross-product (cell type × location) terms are a separate work stream.**

## 1. Summary

**We have more review capacity than the atlases have gaps.** Across 12 atlases
and 794 cell sets:

- 99 can be fixed now with terms CL already has;
- 154 are states that need a recorded decision, not a term;
- only **72 are real CL gaps**.

The 72 gaps, the 99 fixes and the 154 decisions can all be cleared in the
first 3–4 months. The rest of the capacity should go to:

1. location cross-product terms;
2. finer annotation levels and the HCA atlases not yet on CAP;
3. reference links from CL to CAP labels.

### What we could promise by month 7 (end of June 2027)

| Promise | Commit | Stretch |
|---|---|---|
| Every cluster in the 12 atlases has a recorded decision: term, state, or "not a single type" | month 4 | month 3 |
| Mapping fixes proposed to CAP | all 99 | — |
| Strict coverage: share of cell sets with an exact term, counting proposals (now 55%) | 75% | 76% (the most possible without adding state terms) |
| Type-level coverage: states mapped to their type count as covered (now about 67% before state decisions) | 95% | 96% (all except "not a single type") |
| New CL terms released | 200 | 350 |
| …of which fill atlas gaps (tier 1 + tier 2) | 50 | 70 |
| …of which location cross-products | 100 | 200 |
| …of which from finer levels, new atlases and the crosswalk gap scan | 50 | 80+ |
| Reference links from CL to CAP labels for exact matches (`cap_links.tsv`) | 500 | 600+ |

Some of these rest on others accepting our work:

- A cluster counts as covered once we have *proposed* the term. CAP edits
  are made by hand by our curators, and the atlas authors must accept them.
- New terms count once they are merged by CL editors (that's us, mostly) and
  released monthly.

## 2. Scope

**In (12 atlases, 794 cell sets):**

- gut HGCA (1070), lung HLCA core (684), liver (1045), breast (1035)
- RPE & choroid (1091), ocular surface (1077)
- retina (544) and optic nerve (1080), without amacrine cells
- PBMC Levels 1–3 (1090)
- kidney (1073), adipose (1089), trabecular meshwork (1078)

**Out:**

- amacrine cells (they need spatial and multimodal bridging data first);
- organoid atlases;
- PBMC Level_4.

**Ask the CAP team** whether kidney, adipose, optic nerve and trabecular
meshwork lost the HCA tag by mistake. Ocular surface, PBMC and RPE & choroid
were republished the same day and kept it.

## 3. Starting point

Columns:

- **Strict:** exact term, or one we've proposed.
- **+ fixes:** adds better terms that already exist in CL.
- **Type-level:** adds states mapped to their type.
- **Fixes, States, Gaps, Not a type:** counts of cell sets.

| Atlas | Cell sets | Strict | + fixes | Type-level | Fixes | States | Gaps | Not a type |
|---|---|---|---|---|---|---|---|---|
| Gut | 93 | 80% | 91% | 92% | 11 | 1 | 7 | 0 |
| Breast | 11 | 91% | 100% | 100% | 1 | 0 | 0 | 0 |
| PBMC (Levels 1–3) | 53 | 77% | 87% | 89% | 5 | 1 | 2 | 4 |
| Lung | 61 | 74% | 85% | 90% | 7 | 3 | 6 | 0 |
| Retina (no amacrine) | 34 | 74% | 79% | 79% | 2 | 0 | 6 | 1 |
| Liver | 49 | 67% | 71% | 96% | 2 | 12 | 0 | 2 |
| RPE & choroid | 95 | 38% | 43% | 93% | 5 | 47 | 5 | 2 |
| Ocular surface | 60 | 35% | 42% | 55% | 4 | 8 | 17 | 10 |
| Kidney | 184 | 35% | 61% | 88% | 47 | 50 | 14 | 8 |
| Adipose | 53 | 75% | 83% | 87% | 4 | 2 | 5 | 2 |
| Optic nerve (no amacrine) | 82 | 40% | 54% | 85% | 11 | 26 | 9 | 3 |
| Trabecular meshwork | 19 | 68% | 68% | 89% | 0 | 4 | 1 | 1 |
| **All** | **794** | **55%** | **67%** | **87%** | **99** | **154** | **72** | **33** |

**How the counts were made:**

- **States vs gaps:** the split for the first 8 atlases uses the literature
  sweep's verdicts. The 4 new atlases were scored on 2026-11-30 at step 2
  (labels taken at face value).
- **Strict ceiling (76%):** fixes plus filled gaps get strict coverage to
  about 76%. Going higher would mean adding terms for states, which CL should
  not do. This is why the type-level number is the better measure of CL's
  completeness.

## 4. Capacity and why the pool is the limit

**Capacity:**

- A trained curator made 20–30 terms a month before agents, doing everything
  by hand.
- With agents drafting the requests, ROBOT template rows and evidence
  dossiers, curator time shifts to review.
- **Assumption:** 40–60 reviewed terms per curator per month once the agents
  are tuned, at half that in months 1–2.
- With 2 curators, plus David on hard cases and design decisions: about 50 a
  month in months 1–2, then 80–120 a month. Over 7 months that's roughly
  500–700.

**Pool:** the atlas gaps total only about 70 tier 1 and tier 2 terms. Even with
cross-products, the CAP atlases alone won't fill that capacity. So the plan
adds sources in order of value (section 6).

**Review cost differs by kind of term.** Agents should be tuned to produce
mostly the cheap kinds:

| Kind of term | Review effort | Why |
|---|---|---|
| Cross-product (type × location, using a design pattern) | low; review the pattern once, then spot-check | Generated from a pattern; logic is fixed; text is templated |
| Family batch (e.g. corneal epithelial layers) | low–medium per term | One review covers the shared rationale |
| Single new type with multi-atlas evidence | medium | Needs evidence and a definition reviewed |
| Disputed or novel biology (Helios Tregs, contractile pericytes, HRGCs) | high | Keep few; David reviews |

## 5. Approach

**Start from the clusters.** Work through each atlas cluster by cluster, and
give every cluster a decision: mapping fix, new term, state, or not a single
type. Favour types that:

1. are reported by at least two independent atlases;
2. have spatial or multimodal support;
3. fit CL's design: types defined by location and lineage, not named by
   marker genes.

**Ladder:** triage → mapping check → annotation check (CAP DEGs, the source
atlas's own annotation, sibling clusters) → literature check (other atlases
and the spatial atlases in section 9). New-term requests need all four steps.
Cross-products need only the mapping check plus an anatomy check, because the
location *is* the definition.

**Fibroblasts.** There is no HCA-level standard yet.

- The widely reused cross-tissue scheme is the universal PI16+ / COL15A1+
  fibroblast (Buechler 2021, 10.1038/s41586-021-03549-5).
- The gut HGCA location scheme is the most mature tissue scheme, and CL has
  already adopted it.
- CL names fibroblasts by location, not by marker.

So:

1. Map clusters to the existing location terms (choroid, lung, gut, kidney
   cortex and medulla, portal).
2. Add location terms as cross-products: scleral, limbal stromal, ciliary
   body, muscularis propria, and the dura / arachnoid / pia fibroblasts from
   the optic nerve atlas.
3. Agree one PI16+ adventitial-type backbone term with the CL editors.
4. Treat marker-named and inflammatory clusters as states.

## 6. Work streams

### 6.1 Mapping fixes (99): months 1–2

The baseline lists them. The largest groups:

- **Kidney (47).** CL already has detailed kidney terms that the atlas doesn't
  use, such as proximal tubule S1–S3, early and late DCT, alpha- and
  beta-intercalated cells, vasa recta, glomerular capillary, cortical and
  medullary fibroblasts, and kidney resident macrophage. "ATL" (thin
  ascending limb) is mapped to a *thick* ascending limb term.
- **Optic nerve (11):** DB3b mapped to flat midget bipolar, DB4a/b, the
  four RGC ON/OFF terms, retinal astrocyte, and others.
- **Copy errors** in gut and lung (see the baseline).
- **The immune fixes** found in the sweep (gut CD8 effector memory and TRM,
  the PBMC HSC-like clusters, the RPE/choroid NK and monocyte clusters).

Two tracker rows to update:

- **Row 056:** Norn cell now exists (CL:0020120), so no new-term request is
  needed.
- **Row 055:** VSMC_REN has an exact term, CL:0019004.

### 6.2 State decisions (154): months 1–3

These are recorded in the tracker, with the state, its type and a reason. Most
are in RPE & choroid (47), kidney (50: the adaptive, degenerative and cycling
KPMP states) and optic nerve (26).

### 6.3 Atlas gaps: new terms (about 70): months 2–4

**Tier 1 (about 20):** support from several atlases plus spatial or
multimodal data.

- corneal and conjunctival epithelial layer terms (5–6)
- choriocapillaris endothelial cell
- adaptive NK cell
- general tissue-resident memory CD8 T cell, as parent of the lung terms; add
  a CD4 one too, since kidney has resident memory CD4 and CD8 T cells
- mature double-negative T cell
- AT0 and pre-terminal bronchiole secretory cell (via CL epic #3472)
- pulmonary and systemic venous endothelial cell
- medullary sinus lymphatic endothelial cell
- muscularis propria fibroblast
- scleral fibroblast

**Tier 2 (about 20–30):** need annotation or literature checks first.

- macular and peripheral RPE
- limbal basal epithelial cell
- nasal club and nasal multiciliated cells
- thymus-derived and peripherally induced Tregs
- LYVE1+ FOLR2+ resident macrophage (gut, kidney, choroid)
- PI16+ backbone fibroblast
- optic nerve and optic nerve head astrocytes
- dura, arachnoid and pia fibroblasts
- lamina cribrosa cell
- adipose progenitor subtypes (DPP4+ interstitial progenitor)
- afferent/efferent arteriole endothelial cell (kidney)
- REN+ mesangial cell
- retina HRGC clusters (annotation check against Yan 2020 and macaque types
  first)
- contractile pericyte vs vascular smooth muscle

**Treat as no-term after checking:** about 20 of the 72 will end up as states
or misannotations.

### 6.4 Location cross-products (100–200): months 2–7

These are simple "type *X* of location *Y*" terms, built with CL's design
patterns.

- **The grid:** for each atlas organ (gut regions, lung, liver, kidney,
  ocular parts, adipose depots, breast, optic nerve), take the general types
  its clusters map to: fibroblast, pericyte, smooth muscle cell, endothelial
  cells (arterial, capillary, venous, lymphatic), macrophage, mast cell,
  Schwann cell and melanocyte.
- **Fill only the cells of that grid that have:**
  1. a cluster in an HCA atlas, and
  2. a sensible anatomical parent in Uberon.
- **Examples:**
  - choroidal pericyte
  - conjunctival melanocyte
  - limbal stromal fibroblast
  - ciliary body fibroblast
  - optic nerve astrocyte
  - adipose (depot) endothelial cells
  - collector channel endothelial cell
- **Refine existing mappings.** Many exact mappings today (e.g. "Pericytes"
  in choroid → pericyte) would move to the located term. That adds no
  coverage, but makes the mappings more useful.
- **Month 1:** count the real size of the grid (cells already in CL vs
  missing) before fixing the commitment.

### 6.5 Going deeper: months 4–7

- **HuBMAP crosswalk gap scan.** HRA crosswalks map CellTypist, Azimuth and
  popV labels to CL (Vasilevsky et al. 2026, arXiv 2611.05888). Rows mapped
  only to a parent mark gaps; cross them with the HCA atlases. Not yet
  verified.
- **Finer annotation levels** in the source atlases (outside CAP's published
  labelsets), and other HCA Biological Network atlases that are not yet on
  CAP.
- **Reference links (`cap_links.tsv`, CL PR #3877):** every exact match is
  a candidate for a link from the CL term to the CAP label. That's about 435
  today, and over 600 after the fixes. Agents can generate these almost
  completely; review is a spot-check.

### 6.6 States: record a decision, don't add a term

This includes:

- RPE stress clusters (CST3+, TUBA1A+ and others), and melanocyte, Schwann,
  pericyte and smooth muscle subclusters
- inflammatory and senescent fibroblasts
- corneal endothelium C1/C2
- the ocular epithelial fate clusters
- the liver hepatocyte clusters (Ribosomal+ and Mito+ may be artefacts),
  cholangiocyte clusters and monocyte states
- the kidney adaptive, degenerative and cycling states
- the optic nerve oligodendrocyte, OPC, astrocyte, microglia and macrophage
  subclusters
- tolerogenic DCs and blood DP T cells

## 7. Timeline

| Month | Main output |
|---|---|
| 1 (Dec) | Build and tune the agent pipeline (mapping-check, triage, dossiers, NTR + ROBOT row drafting, cross-product generator). Pilot on ocular surface + kidney: time the review per kind of term. Draft all 99 mapping fixes. Count the cross-product grid. Ask the CAP team about the HCA tags. |
| 2 (Jan) | Mapping fixes go to CAP. State decisions for RPE & choroid, kidney and optic nerve. Tier 1 batch 1 (ocular layers, lung, immune) in the January release. First cross-product pattern batch. |
| 3 (Feb) | All state decisions recorded. Tier 1 finished. Tier 2 checks under way. Cross-products batch 2. Reference links batch 1. |
| 4 (Mar) | Every cluster in all 12 atlases has a decision. Tier 2 terms released, or closed as "no term". Start the HRA crosswalk scan. |
| 5–7 (Apr–Jun) | Cross-products to completion. Crosswalk and finer-level terms. Remaining reference links. Monthly re-pull to catch CAP republishes and CL id changes. |

## 8. Agent pipeline (what to build)

This follows `docs/reconciliation_plan.md` steps 2–5, plus:

- **Cross-product generator.** It proposes type × location terms from an
  atlas's clusters, checks the Uberon parent, checks CL for an existing term
  (OLS4), and writes ROBOT template rows. The output is reviewed as a batch.
- **Multi-atlas evidence step.** For each candidate it finds the type in other
  atlases and in the bridging spatial atlases, with DOIs and short quotes.
- **Review-light packaging.** Each candidate arrives with a proposed label,
  definition, parent, location, markers, references, the CAP labels it
  covers, and a "review effort" tag (section 4). Reviewers work through
  batches sorted by effort.
- **State-decision drafting.** It proposes "state of type X" with the reason
  (marker-only, cycling, stress, adaptive or degenerative, artefact). Curators
  accept these in bulk.
- **Monthly re-pull:** `cap-current-dataset` across all 12 atlases, the CL
  diff (renames and reused ids), and a check of which proposed CAP edits now
  show.

## 9. Bridging atlases: spatial and multimodal

| Organ | Atlases (DOI) |
|---|---|
| Lung | Madissoon 2023 Visium + smFISH (10.1038/s41588-022-01243-4); Kadur Lakshminarasimha Murthy 2022 (10.1038/s41586-022-04541-3); Duong 2025 (10.1101/2025.05.23.655666) |
| Gut | Hickey 2023 CODEX (10.1038/s41586-023-05915-x); Elmentaite 2021 with Visium (10.1038/s41586-021-03852-1) |
| Liver | Andrews 2022 (10.1002/hep4.1854), Andrews 2024 (10.1016/j.jhep.2023.12.023); Guilliams 2022 (10.1016/j.cell.2021.12.018); HLiCA's MERFISH, Xenium and Visium HD validation |
| Breast | Kumar 2023 HBCA spatial (10.1038/s41586-023-06252-9) |
| RPE & choroid | Shao 2026 Xenium (10.64898/2026.07.23.740352) |
| Ocular surface | Sasamoto 2026 Visium HD (10.21203/rs.3.rs-9948733/v1); Li 2025 limbus Visium (10.1167/iovs.66.3.52) |
| Trabecular meshwork | Jian 2026 Xenium (10.64898/2026.06.17.732980) |
| Meninges / optic nerve | Vinsland 2026 (10.1038/s41556-026-02074-9) |
| Retina | No cell-resolved human spatial atlas found |
| Immune | CellTypist (10.1126/science.abl5197); Tabula Sapiens (10.1126/science.abl4896); MoMac-VERSE (10.1016/j.immuni.2021.07.007); Azimuth / CITE-seq (Hao 2021) |

Kidney and adipose bridging atlases have not been searched yet.

## 10. Decisions needed

1. **Measure:** strict plus type-level, with type-level as the headline?
   Strict can't go much above 76% without adding state terms.
2. **Cross-products:** agree the design patterns and which locations count,
   and how deep to go (organ, or sub-region such as limbus or ciliary body).
3. **Fibroblast backbone:** raise a PI16+ term with the CL editors in month 1?
4. **Reference links:** commit to links for every exact match?
5. **Sources beyond CAP for months 5–7:** which HCA atlases or finer levels?
6. **PBMC terms:** these were scraped from CAP pages. Ask the cap-tools
   maintainers for a supported route.

## 11. Risks

- **Pool risk.** If the cross-product grid turns out small, we will have
  spare review capacity. Month 1 sizes it; sources in 6.5 are the fallback.
- **CAP edits don't stick.** Retina and kidney edits marked done in the
  tracker are not showing on CAP. Re-check monthly and follow up with the
  atlas owners.
- **Preprints and republishing.** Most source atlases are 2026 preprints.
  CAP republishes under new ids, so labels can change.
- **CL can change what an id means** (the gut colonocyte and enterocyte ids
  were relabelled). Check the CL diff each month.
- **The HCA tag set changes.** Four atlases lost the tag between October and
  November.
- **Disputed biology.** Helios for Treg lineage, contractile pericyte versus
  smooth muscle, HSC subtypes and HRGCs. Keep these in tier 2, reviewed by
  David.
