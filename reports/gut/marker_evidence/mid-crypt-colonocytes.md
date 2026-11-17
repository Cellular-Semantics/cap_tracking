# Mid Crypt Colonocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Mid Crypt Colonocytes", CAP label 951560, 5,431 cells
- **CAP term:** CL:1000347 *colonocyte*. In CL v2026-11-13 this id is renamed *crypt top colonocyte*.
- **Best term in CL v2026-11-13:** CL:0019042 *mid crypt colonocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | CEACAM5, LEFTY1, ADH1C |
| marker genes | CEACAM5, LEFTY1, ADH1C, SPINK5, AQP8 |
| negative markers | none |
| synonyms | colonocytes mid crypt |
| rationale | "Colonocytes partway up the crypt, these display CEACAM5, CA2 and AQP8 alongside PIGR, MUC1 and MUC4. They are placed clearly in the middle of the colonocyte maturation trajectory." |
| rationale DOIs | none |
| ontology assessment | "GCA supports an intermediate between early and late absorptive colonocytes and enterocytes, based on coexpression of early and late markers and middling positioning on the continuum of epithelia" |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Colonocytes › Mid Crypt Colonocytes |
| `hgca_celltype_v0` | Colonocytes |
| Markers | CEACAM5, LEFTY1, ADH1C, SPINK5, AQP8 |
| Negative markers | none given |
| CL term | none given on this row; the parent "Colonocytes" row gives CL:1000347 |
| comment | none |

On the parent "Colonocytes" row (markers "ADH1C, CD24?; VG: CA1, CA2, PLA2G2A; CL: PLAC8"), AA suggests "splitting into maturity groups like enterocytes". VG writes: "a possibility could be using AQP8+ as marker of the most differentiated/top-crypt colonocyte. In that sense, I think ADH1C is a marker of AQP8-/less differentiated colonocyte." JRT adds: "AQP8 is a marker of surface colonocytes".

The CAP markers match this table exactly. The table cites no papers for them.

Two of the five markers sit uneasily with the parent-row comments. Reviewers call ADH1C a marker of less mature colonocytes and AQP8 a marker of the top of the crypt. For a mid-crypt label, both may be read as "partly on", which fits the CAP ontology assessment ("coexpression of early and late markers").

## HGCA preprint text

The context file found no sentence in the preprint's main text that mentions "mid crypt colonocytes" or any of its five markers. The preprint says only that absorptive lineages were "resolved into five discrete cell states (TA, segment-committed progenitors, early, mid, and late) spanning the crypt-surface axis in the colon".

## Literature (ASTA)

### CEACAM5: direct support for colonocytes in general, not for a mid-crypt state

1. **Ilantzis et al. 2002**, "Deregulated expression of the human tumor marker CEA and CEA family member CEACAM6 disrupts tissue architecture and blocks colonocyte differentiation", *Neoplasia* 4(2):151-63. DOI 10.1038/SJ.NEO.7900201, PMID 11896570. Human. CEA is the protein made by CEACAM5. Abstract:
   > "Evidence against this view includes the common observation of increased CEA/CEACAM6 expression as normal colonocytes differentiate in their migration up colonic crypt walls."

   Introduction:
   > "it is cells with division potential at the base of colonic crypts which normally express very low levels of CEA / CEACAM6"

   So CEA protein is low at the crypt base and rises as colonocytes move up. That fits a mid-crypt label having more CEACAM5 than lower-crypt cells. But the paper calls this a "common observation" and gives no primary source in the indexed snippet. It also does not single out a mid-crypt state.
2. A second search for CEACAM5 as a marker of colonocyte subsets in single-cell studies found nothing useful. Hits were about cancer and inflammation. Single-cell papers in the index name CEACAM7, CA1, AQP8 and others for colonocyte subsets, not CEACAM5. Marker lists in single-cell papers are often in figures, which ASTA does not index.

### LEFTY1: indirect support only; nothing for a mid-crypt state

1. **Dong et al. 2019**, "Enhancing single-cell cellular state inference by incorporating molecular network features", *bioRxiv* preprint. DOI 10.1101/699959. Human ileum and colon. Section "The heterogeneity within stem/progenitor cells, goblet cells and M cells":
   > "Interestingly, the other M cell population highly expressed LEFTY1, which is also expressed in colonic M cells (Fig. 5g,h)."

   This ties LEFTY1 to M cells, not colonocytes. It fits this dataset, where Microfold Cells are among the labels with LEFTY1 (see the DE table; M cells are not in the top three for LEFTY1 here, but the HGCA authors also list SPINK5 for M cells).
2. **Skok et al. 2021**, "Expression of Cytokine-Coding Genes BMP8B, LEFTY1 and INSL5 Could Distinguish between Ulcerative Colitis and Crohn's Disease", *Genes* 12. DOI 10.3390/genes12101477, PMC8535226, PMID 34680872. Human. Re-run search (LEFTY1 at the crypt base or in immature absorptive cells). Section "Discussion":
   > "While the BMP8B expression in the colon is unknown, an independent study showed an expression of LEFTY1 in the colon. The LEFTY1 mRNA was present in basal cells of the crypts, whereas LEFTY1 protein was localized in the apical region [41]."

   Reference [41] resolves to **Yashiro et al. 2000**, "Distinct transcriptional regulation and phylogenetic divergence of human LEFTY genes", *Genes to Cells* 5. DOI 10.1046/j.1365-2443.2000.00329.x, PMID 10886363. Its text was not searched here. So LEFTY1 mRNA points to the crypt base, not the middle. "Apical region" is not defined in the snippet; it may mean the top of the cell, not the top of the crypt.
3. The same search found no paper placing LEFTY1 in immature absorptive cells or colonocyte subsets. Hits were about colon single-cell atlases and organoids that name other markers. None found after 1 search.

No paper was found naming LEFTY1 as a marker of mid-crypt or intermediate colonocytes. In this dataset LEFTY1 is higher in Colonocyte Progenitors (84%) and Lower Crypt Colonocytes (58%) than here (39%). That fits a gene that falls as cells move up the crypt.

### ADH1C: direct support for lower and mid-lower crypt absorptive cells; one single-cell paper calls it an early-colonocyte marker

1. **Zeineldin et al. 2026**, "ADH1C Down-Regulation Is a Key Hypoxia Response in Colon Epithelium", *Am J Pathol* 196:853-867. DOI 10.1016/j.ajpath.2025.12.008, PMC13084684, PMID 41539438. Human. Section "ADH1C Transcripts Localize to Transit-Amplifying and Progenitor Cells in Normal Crypts":
   > "Immunohistochemistry of ischemic colitis and normal colonic mucosa revealed nonuniform ADH1C expression in colon crypts, with highest expression in the mid-lower portions of the crypt, corresponding to TA and absorptive progenitor cells (Figure 3D)."

   Introduction:
   > "Archival human colon biopsies showed that ADH1C is robustly expressed in normal colon transit-amplifying (TA) epithelial cells 38 and associated absorptive progenitor cells."

   "Mid-lower portions of the crypt" overlaps a mid-crypt label. But the authors tie the signal to TA and progenitor cells, not to a mid-crypt colonocyte state.
   The same paper also checked single-cell data. Same section:
   > "Furthermore, analysis of ADH1C transcripts from single-cell RNA sequencing of normal human colon epithelial cells similarly showed that transcripts were most enriched in cells mapping to the TA, stem cell, and absorptive lineages (Figure 5C and Supplemental Figure S6)."

   Section "ADH1C in Epithelial Hypoxia Response":
   > "ADH1C transcripts were relatively lower in differentiated cell types, including Paneth cells, goblet cells, and tuft cells (Figure 5D)."
2. **Li et al. 2024**, "Identification and multimodal characterization of a specialized epithelial cell type associated with Crohn's disease", *Nature Communications* 15. DOI 10.1038/s41467-024-51580-7, PMC11339313, PMID 39169060. Human single-cell. Section "Single-cell RNAseq data analysis":
   > "Similarly, early colonocytes were defined by high expression of B3GNT7, ABR, and ADH1C, intermediate colonocytes by ATP5G1 and PCNP, and mature colonocytes by AQP8, GUCA2A, CA4, and CEACAM1 13 (Supplementary Fig. 10)."

   This is a methods sentence, citing their ref 13 for the markers. It puts ADH1C in *early* colonocytes, not intermediate ones. It also names an intermediate colonocyte state with its own markers (ATP5G1, PCNP), which may be the closest published match to a mid-crypt label. Those two genes were not checked in this dataset. It agrees that AQP8 marks mature colonocytes.

ADH1C is not specific here. It is detected in 50% of this label's cells, ranks 5th of 27, and is higher in Lower Villus Enterocytes, Enterocyte Progenitors and Colonocyte Progenitors. The authors list it for Lower Crypt Colonocytes too. Reviewer VG calls it a marker of "AQP8-/less differentiated colonocyte".

### SPINK5: none found for colonocytes

1. **Li et al. 2026**, "Epithelial cell–based multi-omics integration identifies SPINK5 and SRI as novel diagnostic biomarkers for ulcerative colitis", *Frontiers in Pharmacology* 17. DOI 10.3389/fphar.2026.1797539, PMC13290905, PMID 42358364. Human. Section "Expression levels of SPINK5 and SRI in colonic mucosa of UC patients":
   > "Western blot analysis revealed that SPINK5 was upregulated, whereas SRI was downregulated in UC tissues compared to healthy controls (Figures 7A,B)."

   This shows SPINK5 in colonic epithelium, raised in colitis. It does not say which epithelial cell type expresses it in health. A re-run search inside this paper for the cell subtype shows why: its single-cell step did not split epithelial cells into subtypes. Section "Single-cell sequencing analysis":
   > "Cell type annotation using SingleR classified these subclusters into eight major cell types (Figure 1C): B cells (B_cell), common myeloid progenitors (CMP), endothelial cells (Endothelial_cells), epithelial cells (Epithelial_cells), monocytes (Monocyte), neurons (Neurons), T cells (T_cells), and tissue stem cells (Tissue_stem_cells)."

   So this paper cannot say which epithelial cell type makes SPINK5.
2. No paper was found naming SPINK5 as a marker of colonocytes, or of a mid-crypt state.

In this dataset SPINK5 is the best DE hit of the five (rank 3 by logFC, 89 by score; 42% detected, 2nd of 27). Only Microfold Cells (M Cells) are higher, at 55%. So the dataset supports it, but the literature does not yet.

### AQP8: contradicts its use as a mid-crypt marker

1. **Fischer et al. 2001**, "Differential expression of Aquaporin 8 in human colonic epithelial cells and colorectal tumors", *BMC Physiology* 1:1. DOI 10.1186/1472-6793-1-1, PMC32180, PMID 11231887. Human, mRNA in situ hybridisation. Conclusion:
   > "Since mRNA-in situ hybridization showed a positive signal for mRNA expression of AQP8 in the normal columnar surface epithelial cells and no signal from the cells in the crypt (Fig. 3), this indicates that the expression of AQP8 is a marker only of fully differentiated surface colonic epithelial cells."
2. **Yde et al. 2016**, "Characterization of AQPs in Mouse, Rat, and Human Colon and Their Selective Regulation by Bile Acids", *Frontiers in Nutrition* 3. DOI 10.3389/fnut.2016.00046, PMC5056181, PMID 27777930. Rat and human, immunohistochemistry. Section "AQP8":
   > "Labeling was abundant in the apical brush border of surface epithelial cells, with additional labeling of supra nuclear vesicles in the surface and crypt epithelia (Figures 9A,B,D,E)."

   The crypt labelling here is in rat. For human, the paper says only that "labeling of AQP8 was apparent at the apical brush border of epithelial cells in both proximal and distal colon".

Both papers place AQP8 at the surface. That matches the HGCA reviewers (JRT: "AQP8 is a marker of surface colonocytes") and this dataset: 86% in Crypt Top Colonocytes, 13% here. AQP8 fits as a low or partial marker that marks the upper edge of this state, not as a positive marker of it.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| CEACAM5 | not in top 200 | 92 | 83.1 | 6/27 | Foveolar Cells 100%; BEST4 Colonocytes 98%; Crypt Top Colonocytes 97% (+2 more); ≥50% in 12 of 27 labels |
| LEFTY1 | 178 | not in top 200 | 39.0 | 4/27 | Colonocyte Progenitors 84%; Lower Crypt Colonocytes 58%; BEST4 Colonocytes 44% |
| ADH1C | not in top 200 | not in top 200 | 50.2 | 5/27 | Lower Villus Enterocytes 67%; Enterocyte Progenitors 60%; Colonocyte Progenitors 53% (+1 more) |
| SPINK5 | 3 | 89 | 42.0 | 2/27 | Microfold Cells (M Cells) 55% |
| AQP8 | not in top 200 | not in top 200 | 12.9 | 3/27 | Crypt Top Colonocytes 86%; BEST4 Colonocytes 16% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| CEACAM5 | listed (canonical on CAP) | direct, human: CEA rises as colonocytes move up the crypt (Ilantzis 2002) | rank 92 (score) | 83%, 6th; ≥50% in 12 labels | general colonocyte / maturation marker; not specific to this label |
| LEFTY1 | listed (canonical on CAP) | indirect: M cells (Dong 2019 preprint); mRNA "in basal cells of the crypts" (Skok 2021, citing Yashiro 2000) | rank 178 (logFC) | 39%, 4th; progenitors 84%, lower crypt 58% | points to the crypt base, not the middle; weak for this label |
| ADH1C | listed (canonical on CAP); reviewer: marker of "less differentiated colonocyte" | direct, human: highest in "mid-lower portions of the crypt", TA and absorptive lineages in single-cell data (Zeineldin 2026); early-colonocyte marker (Li 2024) | not in top 200 | 50%, 5th; higher in 3 other labels | marks early / lower crypt cells; partial at best here; not specific |
| SPINK5 | listed | none found for colonocytes; raised in UC epithelium, cell subtype not resolved (Li 2026) | rank 3 (logFC), 89 (score) | 42%, 2nd; M cells 55% | best dataset marker of the five; no literature support |
| AQP8 | listed; reviewers call it a surface / top-crypt marker | contradicts: surface cells only, "no signal from the cells in the crypt" (Fischer 2001); surface (Yde 2016) | not in top 200 | 13%, 3rd; Crypt Top 86% | marks the next state up; better read as low here, not as a positive marker |

- No marker in the list is specific to a mid-crypt state, in the literature or in this dataset. The label is defined by position on a gradient, as the CAP ontology assessment says ("coexpression of early and late markers").
- The marker list mixes genes that fall up the crypt (LEFTY1, ADH1C) with genes that rise (CEACAM5, AQP8). That fits an intermediate state, but each gene on its own picks out a neighbour better than this label.
- SPINK5 is the only marker with a strong DE rank here. It is also high in M cells. No paper was found linking it to colonocytes.
- The CAP rationale names CA2, PIGR, MUC1 and MUC4, which are not in the marker list. These were not searched.
- On CAP, AQP8 might be better described as "low" than as a positive marker. LEFTY1 and ADH1C are shared with Lower Crypt Colonocytes.
- Li 2024 defines an "intermediate colonocytes" state by ATP5G1 and PCNP. That is the closest published state found for this label. Those genes are not on CAP and were not checked in this dataset.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019042 *mid crypt colonocyte*
- **Parents:** CL:0019036 *colonocyte*; CL:0019040 *intermediate enterocyte*
- **Against CAP:** **Change needed.** The CAP id was renamed in this release and now means a different cell type. CAP's CL:1000347 was *colonocyte* and is now *crypt top colonocyte*. CL:0019042 is new in this release.
- **Definition:** "A colonocyte located partway up the colonic crypt of Lieberkuhn, in which the apical microvilli and absorptive transporter expression characteristic of the mature state are partially but not fully developed."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** CEACAM5, ADH1C
- **indirect:** LEFTY1
- **none found:** SPINK5
- **contradicts:** AQP8

## Gaps

- Re-run searches (previously timed out) are done: LEFTY1 crypt base (1 search), SPINK5 cell subtype within Li 2026 (1 search), ADH1C single-cell (2 searches). No new LEFTY1 or SPINK5 support for colonocyte subsets was found.
- Yashiro 2000 was identified as Skok 2021's ref [41] by ASTA, but its text was not searched. Li 2024's marker sentence cites its own ref 13, which was not looked up.
- ATP5G1 and PCNP (Li 2024 intermediate colonocyte markers) were not checked in this dataset.
- No source was found for CEACAM5 as a single-cell marker of colonocyte subsets. Single-cell marker lists are often in figures, which ASTA does not index.
- Rationale genes (CA2, PIGR, MUC1, MUC4) were not checked.
- Dong et al. 2019 is a preprint; its published version was not looked up.
