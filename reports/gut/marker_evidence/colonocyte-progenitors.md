# Colonocyte Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Colonocyte Progenitors", CAP label 951557, 13,609 cells
- **CAP term:** CL:4047018 *early colonocyte*. In CL v2026-11-13 this id is renamed *lower crypt colonocyte*.
- **Best term in CL v2026-11-13:** CL:0019039 *colonocyte progenitor cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | NOTCH1, EDN1 |
| marker genes | NOTCH1, EDN1 |
| negative markers | none |
| synonyms | absorptive progenitor, colonocyte early progenitor |
| rationale | "Absorptive colonic progenitors, NOTCH1 and EDN1 with some residual cycling, committed towards the colonocyte lineage but not yet showing surface maturation like AQP8. There isn't a colonocyte progenitor term so these map to early colonocyte." |
| ontology assessment | "No specific CL term for colonocyte progenitors - we separate these from early colonocytes to provide more resolution on epithelial subtypes" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Colonocytes › Colonocyte Progenitors |
| `hgca_celltype_v0` | none given |
| Markers | NOTCH1, EDN1 |
| Negative markers | none given |
| CL term | none given on this row |
| comment | none |

On the parent "Colonocytes" row (CL:1000347 *enterocyte of colon*), the markers are "ADH1C, CD24?", with VG adding CA1, CA2, PLA2G2A and CL adding PLAC8. VG writes: "a possibility could be using AQP8+ as marker of the most differentiated/top-crypt colonocyte. In that sense, I think ADH1C is a marker of AQP8-/less differentiated colonocyte." JRT adds: "AQP8 is a marker of surface colonocytes".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "colonocyte progenitors", NOTCH1 or EDN1 (no matching sentences were found).

## Literature (ASTA)

### NOTCH1: direct support in mouse; human support is about progenitors in general

1. **Castillo-Azofeifa et al. 2019**, "Atoh1+ secretory progenitors possess renewal capacity independent of Lgr5+ cells during colonic regeneration", *EMBO Journal* 38. DOI 10.15252/embj.201899984. Mouse colon, lineage tracing. Abstract:
   > "Notch1+ absorptive progenitor cells did not contribute to epithelial repair after injury, whereas Atoh1+ secretory progenitors did contribute to this process."

   The paper treats Notch1 as the mark of colonic absorptive progenitors. ASTA holds only the abstract, so where in the crypt these cells sit, and how they were defined, is not checked.
2. **Dali et al. 2025**, "Prenatal nicotine exposure induces epigenetic alterations in the Notch signaling genes in the proximal colon in rats", *BMC Genomics* 26. PMC12466058 (DOI not returned by ASTA). Section "The Notch signaling is altered in nicotine samples":
   > "NOTCH1-positive cells were detected in the colonic crypt in the absorptive progenitor cell population [40,41]."

   This is second-hand. Ref 40 resolves to Castillo-Azofeifa et al. 2019 (above). Ref 41 resolves in ASTA to a Faculty Opinions note on "Notch/gamma-secretase inhibition turns proliferative cells in intestinal crypts and adenomas into goblet cells" (2005), which is not a primary source for this claim.
3. **Garrido-Trigo et al. 2023**, "Macrophage and neutrophil heterogeneity at single-cell spatial resolution in human inflammatory bowel disease", *Nature Communications* 14. PMC10372067 (DOI not returned by ASTA). Human colon scRNA-seq and CosMx. Section "Inflammation-dependent alternative macrophages express neuregulin 1":
   > "In contrast to HES1, NOTCH1 expression was lower in fully differentiated epithelial cell types."

   > "we suggest a potential role of NOTCH signaling on expression of OLFM4, based on preferential expression of both OLFM4 and NOTCH1, to a progenitor cell type in healthy tissues (Epithelium Ribhi, Secretory Progenitors)"

   This supports NOTCH1 as a human crypt progenitor gene, but the progenitors named are not absorptive. The detail is in Supplementary Fig. 7, which ASTA does not index.
4. Two searches were run. No human single-cell paper in the ASTA index was found naming NOTCH1 as a marker of colonocyte progenitors specifically. The source paper for ref 41 of Dali et al. was not found.

### EDN1: indirect support only, and for stem cells rather than progenitors

1. **Mikuda et al. 2020**, "Deficiency in IκBα in the intestinal epithelium leads to spontaneous inflammation and mediates apoptosis in the gut", *Journal of Pathology*. DOI 10.1002/path.5437. Mouse. Section "Hyperplasia and Paneth cell loss in crypts":
   > "A recent single-cell survey of intestinal epithelium identified Lgr5+ and Endothelin 1 (Edn1) as stem-cell specific markers for the least differentiated stem cells (intestinal stem cells (ISC)-I), and Olfactomedin 4 (Olfm4) as a pan-stem cell marker [45]."

   > "Both Lgr5 and Edn1 are targets of Wnt signalling [49,50]."

   This is second-hand, and it places Edn1 in the least differentiated stem cells, not in committed absorptive progenitors. ASTA could not resolve ref 45, so the single-cell survey is not named here. Refs 49 and 50 resolve to "Identification of stem cells in small intestine and colon by marker gene Lgr5" (*Nature*, 2007) and "beta-Catenin activates the growth factor endothelin-1 in colon cancer cells." (*Oncogene*, 2005). Identifiers for these were not returned by ASTA.
2. Two searches were run. No paper in the ASTA index was found naming EDN1 as a marker of colonocyte progenitors, absorptive progenitors or early colonocytes, in human or mouse.
3. This fits our data: EDN1 is detected about as often in Intestinal Stem Cells (ISC) (41.9%) as in this label (42.0%).

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| NOTCH1 | not in top 200 | not in top 200 | 47.9 | 1/27 | Intestinal Stem Cells (ISC) 39% |
| EDN1 | not in top 200 | not in top 200 | 42.0 | 1/27 | Intestinal Stem Cells (ISC) 42%; BEST4 Enterocytes 41%; Crypt Top Colonocytes 37% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| NOTCH1 | listed | direct in mouse: "Notch1+ absorptive progenitor cells" (Castillo-Azofeifa 2019); human: lower in differentiated cells (Garrido-Trigo 2023) | not in top 200 | 48%, 1st; ISC 39% | plausible for absorptive progenitors; not specific vs ISC |
| EDN1 | listed | indirect: mouse stem-cell (ISC-I) marker, second-hand (Mikuda 2020) | not in top 200 | 42%, 1st; ISC 42%, BEST4 Enterocytes 41%, Crypt Top Colonocytes 37% | weak; not specific to this label |

- Both markers point to the stem and progenitor end of the crypt. Neither is in the top 200 DE genes for this label.
- Neither separates this label from Intestinal Stem Cells (ISC). EDN1 is also detected in BEST4 Enterocytes and Crypt Top Colonocytes at similar rates.
- The CAP rationale defines the label partly by "some residual cycling" and the absence of AQP8. Neither is captured in the marker fields. AQP8 could be added as a negative marker on CAP.
- The CAP rationale says there is no CL term for colonocyte progenitors, so the label maps to CL:4047018 *early colonocyte*. Lower Crypt Colonocytes maps to the same term. If a progenitor term is wanted, NOTCH1 has mouse support; EDN1 would need better evidence.

## Update 2026-11-19: DE against colon siblings

The vs-rest DE above compares against a background that is 65% ileum. The DE skill cannot filter by tissue, so these comparisons use colon siblings instead (`cap degs --vs`, on-demand, both directions, ranked by logFC and by score). Colonocyte Progenitors are 98.9% colorectum, Lower Crypt Colonocytes 97.6% and Mid Crypt Colonocytes 95.9%, so ileum drops out of those two comparisons. ISC is only 23.6% colorectum, so CP vs ISC still mixes in colon-versus-ileum genes. Raw output: `reports/gut/raw/markers_3546/degs/colonocyte_progenitors_vs/`.

**NOTCH1 and EDN1 are in none of the 12 top-200 lists.** Neither CAP marker separates this label from its neighbours.

| comparison | higher in Colonocyte Progenitors | higher in the sibling |
|---|---|---|
| vs Lower Crypt Colonocytes | DNA replication and cell cycle (CDC45, MCM10, GINS2, CDT1, CDK1, PCNA, MCM7, TYMS); stem-zone genes LGR5 (logFC rank 14), OLFM4 (score rank 11), SMOC2, ASCL2 | colonocyte differentiation: CA1, SLC26A3, KRT20, DHRS9, CEACAM7, MS4A12, FABP1, CA2, SLC26A2 |
| vs Mid Crypt Colonocytes | the same cycling genes; MSI1 (6), SMOC2 (10), ASCL2 (17) by logFC; OLFM4 (19) by score | mature colonocyte genes: TMIGD1, SCNN1G, CA1, SLC26A3, CLDN8, MS4A12, SLC26A2, KRT20 |
| vs ISC (tissue-confounded) | cell cycle (UBE2C, CCNA2, MKI67, TOP2A); early colonocyte genes CA2 (score rank 5), LGALS4 (8), FABP1 (23) | stem genes OLFM4, LGR5, ASCL2, SMOC2 (score ranks 6-30); small-intestine genes (CCL25, APOC3, DEFA5/6, ALDOB, FABP6, SI) from the tissue mix |

The logFC list against Mid Crypt starts with a block at 25-27 (DTL to TICRR), the near-ceiling artefact described in the cap-degs skill; the ranks above are read below it.

What this suggests:

- **The label sits between ISC and Lower Crypt Colonocytes.** It cycles more than both colonocyte labels, keeps some stem-zone genes (LGR5, OLFM4, ASCL2, SMOC2) at lower levels than ISC, and has more early colonocyte genes (CA2, LGALS4, FABP1) than ISC. That fits the CAP rationale ("residual cycling, committed towards the colonocyte lineage") and the CL:0019039 definition.
- **Candidate markers** that separate it from colon siblings: cycling genes (PCNA, MCM7, GINS2, TYMS) and OLFM4 against the colonocyte labels; CA2 or LGALS4 against ISC. Per-label detection for these has not been measured, and cycling genes will also be high in TA, which was not compared (TA is only 12.7% colon).
- **LEFTY1 is higher here than in Lower Crypt Colonocytes** (score rank 77 on this side), although it is a canonical Lower Crypt marker on CAP. That matches the earlier detection result (84% here).

## Update 2026-11-26: colon-only detection, and comparison with TA

Detection of 20 candidate markers was measured with `cap expression --group-by tissue`, and the seven colorectal sites (ascending, transverse, descending and sigmoid colon, colon, rectum, caecum) were pooled. So these numbers are **colon cells only**, for every label. Rank is this label's place among the 20 labels with at least 100 colon cells. Raw output: `reports/gut/raw/markers_3546/expression/cp_candidates_by_tissue.json`.

Colon cells per label: Colonocyte Progenitors 13,462; TA 2,333; ISC 2,289; Lower Crypt 20,690; Mid Crypt 5,209; Crypt Top 17,366; Secretory Progenitors 1,069; Goblet 7,809.

| gene | CP | TA | ISC | Lower Crypt | Mid Crypt | Crypt Top | Secretory Prog. | rank | highest other label (colon) |
|---|---|---|---|---|---|---|---|---|---|
| OLFM4 | 77.3 | 56.6 | 64.6 | 47.9 | 21.4 | 6.6 | 28.1 | 1 | Enterocyte Prog. 74 |
| GINS2 | 47.7 | 33.5 | 14.1 | 13.1 | 1.4 | 0.7 | 20.0 | 1 | TA 34 |
| CDT1 | 37.8 | 30.7 | 8.8 | 10.4 | 0.9 | 0.4 | 26.7 | 1 | TA 31 |
| MCM10 | 14.8 | 11.4 | 1.1 | 3.0 | 0.2 | 0.8 | 11.5 | 1 | Brunners 15 |
| CDC45 | 15.9 | 10.2 | 1.3 | 3.1 | 0.2 | 0.3 | 11.3 | 1 | Secretory Prog. 11 |
| EDN1 | 42.3 | 39.2 | 35.1 | 35.8 | 27.1 | 36.7 | 8.6 | 1 | Enterocyte Prog. 39 |
| PCNA | 65.8 | 46.1 | 36.1 | 35.9 | 23.7 | 13.4 | 47.8 | 2 | Brunners 66 |
| MCM7 | 60.8 | 53.3 | 33.6 | 27.5 | 12.1 | 7.0 | 48.2 | 2 | Brunners 65 |
| TYMS | 48.7 | 49.2 | 10.8 | 18.5 | 4.2 | 1.3 | 38.6 | 2 | TA 49 |
| NOTCH1 | 48.0 | 43.4 | 54.3 | 33.8 | 23.2 | 3.6 | 36.1 | 2 | ISC 54 |
| LEFTY1 | 84.4 | 56.2 | 87.5 | 57.8 | 39.4 | 2.5 | 26.8 | 2 | ISC 88 |
| MKI67 | 33.0 | 73.3 | 4.2 | 21.3 | 2.7 | 1.4 | 52.5 | 4 | TA 73 |
| TOP2A | 26.5 | 68.2 | 4.0 | 17.2 | 1.5 | 1.1 | 45.3 | 4 | TA 68 |
| LGR5 | 18.0 | 12.2 | 62.9 | 4.8 | 0.7 | 1.0 | 5.3 | 4 | ISC 63 |
| SMOC2 | 16.8 | 12.6 | 74.7 | 4.4 | 0.5 | 0.8 | 13.1 | 4 | ISC 75 |
| MSI1 | 8.9 | 6.4 | 12.8 | 2.9 | 0.4 | 0.2 | 6.4 | 4 | EEC Prog. 18 |
| ASCL2 | 27.3 | 18.3 | 80.8 | 6.9 | 0.7 | 0.4 | 15.9 | 8 | ISC 81 |
| CA2 | 82.4 | 70.9 | 42.1 | 87.8 | 97.5 | 95.5 | 23.7 | 4 | Mid Crypt 97 |
| FABP1 | 89.6 | 89.6 | 58.1 | 93.8 | 97.7 | 98.4 | 55.6 | 8 | Villus Tip 99 |
| LGALS4 | 100.0 | 98.8 | 99.3 | 99.9 | 100.0 | 99.0 | 99.3 | 3 | Foveolar 100 |

Brunners Gland Cells and Enterocyte Progenitors appear because some of their cells are from colon.

**DE against TA** (`--vs`, both directions). TA is 85% ileum, so the whole-label comparison is dominated by tissue: the TA side leads with small-intestine genes (APOC3, CCL25, REG1A, ALDOB, DEFA5/6, SI) and the CP side with colon genes (SATB2, CEACAM5, CA12, MUC4, VSIG2) plus LEFTY1 (logFC rank 10, score 3) and CA2 (21, 8). MKI67 and TOP2A rank 38-39 by score on the TA side. The colon-only detection above is the cleaner comparison.

What this shows:

- **Against colon TA, the difference is cell-cycle phase.** Colon TA cells detect the mitosis genes much more (MKI67 73% vs 33%, TOP2A 68% vs 27%). Colonocyte Progenitors detect the DNA replication genes more (GINS2 48% vs 34%, PCNA 66% vs 46%, CDT1 38% vs 31%, CDC45 16% vs 10%). They also detect OLFM4 (77% vs 57%) and LEFTY1 (84% vs 56%) more. One reading is that the two labels partly split one cycling compartment by phase (S-phase vs G2/M), rather than by lineage. This needs an annotation check (step 3); it is not shown here.
- **Against ISC:** LGR5, SMOC2 and ASCL2 are 3-4 times lower in Colonocyte Progenitors, and CA2 is twice as high (82% vs 42%). LEFTY1 and NOTCH1 are similar.
- **Against Lower Crypt Colonocytes:** GINS2 (48% vs 13%), CDT1 (38% vs 10%), PCNA (66% vs 36%), OLFM4 (77% vs 48%) and LEFTY1 (84% vs 58%) are all higher here.
- **The CAP markers are weak.** EDN1 tops the colon ranking but only just: 42% here against 35-39% in TA, ISC, Lower Crypt and Crypt Top. NOTCH1 is higher in ISC (54% vs 48%).
- **Not useful:** LGALS4 is in nearly every colon cell, and FABP1 is high in all colonocytes.

**Candidate markers for this label in colon** (data only; not searched in the literature): OLFM4, GINS2 and CDT1 as positives; LGR5 and SMOC2 as negatives against ISC. LEFTY1 is high here too, but higher in ISC. No gene separates this label cleanly from TA; the split is quantitative and looks phase-related.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019039 *colonocyte progenitor cell*
- **Parents:** CL:0019037 *enterocyte progenitor cell*
- **Against CAP:** **Change needed.** The CAP id was renamed in this release and now means a different cell type. CAP's CL:4047018 was *early colonocyte* and is now *lower crypt colonocyte*. CL:0019039 is new in this release.
- **Definition:** "An enterocyte progenitor cell that is part of the epithelium of the colon."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** NOTCH1
- **indirect:** EDN1

## Gaps

- Castillo-Azofeifa et al. 2019 was read only as an abstract. How Notch1+ absorptive progenitors were defined and where they sit is not checked.
- The single-cell survey behind Mikuda et al.'s EDN1 claim (their ref 45) was not identified.
- Garrido-Trigo et al. 2023 Supplementary Fig. 7 (NOTCH1 by epithelial type) was not checked; ASTA does not index figures.
- Cycling genes (e.g. MKI67) and AQP8 detection in this label have not been measured.
- No human evidence was found for EDN1 in colonocyte progenitors.
