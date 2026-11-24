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
