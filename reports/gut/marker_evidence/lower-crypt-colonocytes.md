# Lower Crypt Colonocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Lower Crypt Colonocytes", CAP label 951556, 21,199 cells
- **CAP term:** CL:4047018 *early colonocyte*. In CL v2026-11-13 this id is renamed *lower crypt colonocyte*.
- **Best term in CL v2026-11-13:** CL:4047018 *lower crypt colonocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | LEFTY1, ADH1C |
| marker genes | LEFTY1, ADH1C |
| negative markers | none |
| rationale | "Colonocytes down in the lower crypt. Absorptive markers like LGALS4, CA2, FABP1 and SLC26A2 are up with LEFTY1 and ADH1C, but AQP8 is still missing, which points to an early crypt-base colonocyte that hasn't differentiat[ed] …" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Colonocytes › Lower Crypt Colonocytes |
| `hgca_celltype_v0` | Colonocytes Early |
| Markers | LEFTY1, ADH1C |
| Negative markers | none given |
| CL term | CL:4047018 early colonocyte (links cell-ontology PR #2604) |
| approvals | one 👍 |
| comment | "VG: easier to identify them by the lack of expression of maturation markers" |

On the parent "Colonocytes" row, VG writes: "a possibility could be using AQP8+ as marker of the most differentiated/top-crypt colonocyte. In that sense, I think ADH1C is a marker of AQP8-/less differentiated colonocyte." JRT adds: "AQP8 is a marker of surface colonocytes".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "lower crypt colonocytes", LEFTY1 or ADH1C. It says only that absorptive lineages were "resolved into five discrete cell states (TA, segment-committed progenitors, early, mid, and late) spanning the crypt-surface axis in the colon".

## Literature (ASTA)

### ADH1C: direct support

1. **Zeineldin et al. 2026**, "ADH1C Down-Regulation Is a Key Hypoxia Response in Colon Epithelium", *Am J Pathol*. DOI 10.1016/j.ajpath.2025.12.008, PMC13084684, PMID 41539438. Section "ADH1C Transcripts Localize to Transit-Amplifying and Progenitor Cells in Normal Crypts":
   > "Immunohistochemistry of ischemic colitis and normal colonic mucosa revealed nonuniform ADH1C expression in colon crypts, with highest expression in the mid-lower portions of the crypt, corresponding to TA and absorptive progenitor cells … analysis of ADH1C transcripts from single-cell RNA sequencing of normal human colon epithelial cells similarly showed that transcripts were most enriched in cells mapping to the TA, stem cell, and absorptive lineages."

   The same paper adds: "ADH1C transcripts were relatively lower in differentiated cell types, including Paneth cells, goblet cells, and tuft cells".
2. **Li et al. 2024**, "Identification and multimodal characterization of a specialized epithelial cell type associated with Crohn's disease", *Nat Commun*. DOI 10.1038/s41467-024-51580-7, PMC11339313, PMID 39169060. Methods:
   > "early colonocytes were defined by high expression of B3GNT7, ABR, and ADH1C"

   Early colonocytes are placed at the crypt bottom by crypt-axis score. Li et al. cite Burclaff et al. 2022 (*CMGH*, DOI 10.1016/j.jcmgh.2022.02.007, PMC9043569) for these markers. I could not find ADH1C in Burclaff's indexed text; it may be in a figure, which ASTA does not index.

### LEFTY1: indirect support only

1. **Skok et al. 2021**, "Expression of Cytokine-Coding Genes BMP8B, LEFTY1 and INSL5 Could Distinguish between Ulcerative Colitis and Crohn's Disease", *Genes*. DOI 10.3390/genes12101477, PMC8535226, PMID 34680872. Discussion:
   > "an independent study showed an expression of LEFTY1 in the colon. The LEFTY1 mRNA was present in basal cells of the crypts, whereas LEFTY1 protein was localized in the apical region [41]."

   Their ref 41 is **Yashiro et al. 2000**, "Distinct transcriptional regulation and phylogenetic divergence of human LEFTY genes", *Genes to Cells*, DOI 10.1046/j.1365-2443.2000.00329.x, PMID 10886363. ASTA holds no text or abstract for it, so the claim is not checked at its source.
2. No single-cell paper in the ASTA index was found naming LEFTY1 as a marker of early, lower-crypt or immature colonocytes. Three searches were run, one restricted to Parikh et al. 2019 (DOI 10.1038/s41586-019-0992-y).

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| LEFTY1 | 8 | 38 | 57.6 | 2/27 | Colonocyte Progenitors 84% |
| ADH1C | not in top 200 | not in top 200 | 46.2 | 7/27 | Lower Villus Enterocytes 67%; Enterocyte Progenitors 60%; Colonocyte Progenitors 53% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| LEFTY1 | listed | indirect: basal crypt mRNA (Skok 2021 citing Yashiro 2000) | rank 8 (logFC) | 58%, 2nd; progenitors higher | plausible, weakly cited; not specific vs Colonocyte Progenitors |
| ADH1C | listed; reviewer calls it a marker of "less differentiated colonocyte" | direct: Zeineldin 2026; Li 2024 | not in top 200 | 46%, 7th | supported for early absorptive / lower crypt; not specific to this label |

- Both markers point to the progenitor end of the crypt.
- Neither separates this label from Colonocyte Progenitors or Mid Crypt Colonocytes. The authors list LEFTY1 and ADH1C for Mid Crypt Colonocytes too.
- The authors' comment and the CAP rationale both define the label by the absence of AQP8. AQP8 could be added as a negative marker on CAP; it is detected in 86% of Crypt Top Colonocytes and 13% of Mid Crypt Colonocytes. Its level in Lower Crypt Colonocytes has not been checked.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:4047018 *lower crypt colonocyte*
- **Parents:** CL:0019034 *immature enterocyte*; CL:0019036 *colonocyte*
- **Against CAP:** No change. The CAP id was renamed in this release and now matches the label exactly. CL:4047018 was *early colonocyte*.
- **Definition:** "A colonocyte located in the lower part of the colonic crypt of Lieberkuhn, which has withdrawn from the cell cycle but has not yet acquired the apical microvilli and absorptive transporter expression characteristic of the mature state."
- **Genes named in the definition:** None. The definition says the cell has "not yet acquired the apical microvilli and absorptive transporter expression characteristic of the mature state". That matches the CAP rationale, which defines the label by missing AQP8. AQP8 could be recorded as a negative marker.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** ADH1C
- **indirect:** LEFTY1

## Gaps

- Yashiro et al. 2000 has not been read in full.
- Burclaff et al. 2022 figures have not been checked for ADH1C.
- AQP8 detection in this label has not been measured.
