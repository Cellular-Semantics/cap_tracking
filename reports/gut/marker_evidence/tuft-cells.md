# Tuft Cells: marker evidence

**Status:** in progress

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Tuft Cells", CAP label 951564, 2,993 cells
- **CAP term:** CL:0002204 *tuft cell*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | POU2F3, TRPM5, LRMP |
| marker genes | POU2F3, SH2D6, LRMP, TRPM5, SOX4, CD24, SPIB, IRAG2 |
| negative markers | none |
| rationale | "Tuft cells are rare in single cell data, these often have POU2F3 in gene lists but LRMP is a more distinct marker" |
| rationale DOIs | none |

LRMP is a previous HGNC symbol for IRAG2. The marker list names the same gene twice.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Tuft Cells |
| `hgca_celltype_v0` | Secretory Tuft Cells |
| Markers | POU2F3, SH2D6, LRMP (IRAG2), TRPM5, SOX4, CD24, SPIB |
| Negative markers | none given |
| CL term | CL:0019032 intestinal tuft cell |
| approvals | three 👍 |
| comment | none |

The authors' table maps this label to CL:0019032 *intestinal tuft cell*. CAP uses the broader CL:0002204 *tuft cell*. This is a mapping question, not a marker question; it is noted here and not checked further.

The parent "Secretory Epithelial" row maps to CL:1100001 and gives no markers. The top "Epithelial" row lists KRT19, KRT20, EPCAM and ELF3.

The CAP markers match this table, with IRAG2 added as a separate entry. The table cites no papers for them.

## HGCA preprint text

No sentence in the preprint's main text mentions "tuft cells" by this label or any of the markers.

## Literature (ASTA)

### POU2F3: direct support (mouse and human)

1. **Ting and von Moltke 2019**, "The Immune Function of Tuft Cells at Gut Mucosal Surfaces and Beyond", *Journal of Immunology* (review). DOI 10.4049/jimmunol.1801069, PMC6383804, PMID 30782851. Section on tuft cell markers (transcription factors):
   > "POU2F3 was first identified as being required for differentiation of taste receptor cells (112), but Pou2f3 2/2 mice are also completely tuft cell-deficient."

   > "POU2F3 is constitutively expressed in all tuft cells, including early tuft cells in intestinal crypts (38,39)."

   This is mouse work, cited second-hand by a review. The primary papers (refs 38, 39) were not looked up.
2. **Bomidi et al. 2026**, "Inducible POU Class 2 Homeobox 3 Expression in Human Intestinal Organoids as a Model of Human Tuft Cells", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2026.101784, PMC13196542, PMID 41956399. Opening text:
   > "They express genes canonically associated with taste signaling such as CHAT, TRPM5, and POU Class 2 Homeobox 3 (POU2F3). … [P]OU2F3 plays a role in cell fate specification of tuft cells and is essential for tuft cell differentiation."

   In human intestinal organoids, forcing POU2F3 on gave cells with "classic tuft morphology" that expressed "POU2F3, SUCNR1, TRPM5, PLCG2, ALOX5, KIT, and AVIL". This is human, but in organoids.
3. **Nadjsombati et al. 2018**, "Detection of succinate by intestinal tuft cells triggers a type 2 innate immune circuit", *Immunity* (ASTA lists the venue as bioRxiv). DOI 10.1016/j.immuni.2018.06.016, PMC6084797, PMID 30021144. Introduction:
   > "tuft cells and some taste cell lineages share a requirement for the transcription factor POU domain, class 2, transcription factor 3 (POU2F3) and these cells are all absent in Pou2f3 -/-mice (Gerbe et al., 2016;Matsumoto et al., 2011)."

   ASTA links the Gerbe et al. 2016 citation to a *Faculty Opinions* record (DOI 10.3410/f.726074056.793515916), not to the original paper. I have no checked identifier for the original Gerbe 2016 paper.

### TRPM5: direct support (mouse; human organoids); not fully specific

1. **Bezençon et al. 2008**, "Murine intestinal cells expressing Trpm5 are mostly brush cells and express markers of neuronal and inflammatory cells", *J Comp Neurol*. DOI 10.1002/cne.21768, PMID 18537122. This is the primary source. ASTA returned no snippet from it. Nadjsombati et al. 2018 (above), Introduction, summarise it:
   > "a Trpm5-GFP reporter mouse demonstrated that expression of Trpm5 in the intestinal tract is restricted to tuft cells (Bezençon et al., 2008)."
2. **Ting and von Moltke 2019** (above), section on chemosensing markers:
   > "Based on Trpm5-GFP reporter, all tuft cells in intestine (63,68) and nasal cavity (75, 80) express TRPM5."
3. **Campillo Poveda et al. 2023**, "Tuft Cells: Detectors, Amplifiers, Effectors and Targets in Parasite Infection", *Cells* (review). DOI 10.3390/cells12202477, PMC10605326, PMID 37887321. Section "Tuft Cell Differentiation and Gene Expression":
   > "taste receptors and TRPM5 are expressed by other cell subsets. In mice, enteroendocrine cells also express functional TRPM5, meaning that this product is not a specific marker for tuft cells [25,26]."

   This partly contradicts the Bezençon summary. It says TRPM5 is also in enteroendocrine cells in mouse.
4. Human: Bomidi et al. 2026 (above) lists TRPM5 among tuft genes switched on in POU2F3-induced human organoids.

### LRMP (IRAG2): direct support (mouse; human organoids)

LRMP is a previous HGNC symbol for IRAG2. I searched under both names ("LRMP tuft cells" and "IRAG2 tuft cell"). Older tuft cell papers use LRMP or Lrmp; newer ones use IRAG2.

1. **Chang et al. 2021**, "Tumor suppressor p53 regulates intestinal type 2 immunity", *Nat Commun*. DOI 10.1038/s41467-021-23587-x, PMC8184793, PMID 34099671. Results, mouse small intestine scRNA-seq (GSE92332) and staining:
   > "Notably, 87% of Lrmp-expressing cells were tuft cells (n = 101), which accounts for 99% (101 out of 102 cells) of the tuft cells sequenced in this dataset."

   > "positive staining of Lrmp was observed in 98.3% of tuft cells with Dclk1-positive staining (294 out of 299 cells) whereas no obvious Lrmp staining was observed in paneth cells"
2. **Huang et al. 2024**, "Tuft cells act as regenerative stem cells in the human intestine", *bioRxiv* preprint. DOI 10.1101/2024.03.17.585165. Section "IL-4 signaling shifts the balance in tuft cell subtypes/states", human ileum organoids:
   > "All four tuft cell clusters shared a unique tuft cell core gene expression program (absent from the non-tuft cell fraction), including the genes ALOX5AP, POU2F3, LRMP, GNG13, BMX, AVIL, and KIT"

   This is human, in organoids. It also supports POU2F3.
3. Under the IRAG2 name, **Prüschenk et al. 2021**, "IRAG2 Interacts with IP3-Receptor Types 1, 2, and 3 and Regulates Intracellular Ca2+ in Murine Pancreatic Acinar Cells", *Int J Mol Sci*. DOI 10.3390/ijms222413409, PMC8707672, PMID 34948204. Introduction:
   > "Expression of IRAG2 was found in B-cell lines, T-cell lines, spleen, thymus, and intestinal tuft cells [6,9,13,14]."

   Its tuft cell claim cites Chang et al. 2021. This snippet also shows IRAG2 is not unique to tuft cells across the body: it is in lymphoid cells, taste cells and pancreatic acinar cells.

The CAP rationale says LRMP is "a more distinct marker" than POU2F3. Chang et al. 2021 supports high specificity within mouse gut epithelium. I found no paper that compares LRMP and POU2F3 specificity head to head in human gut.

### SH2D6: indirect support (mouse, tuft-2 subset)

1. **Huang, Peng and Yu 2025**, "Tuft cell-mediated pathogen sensing and inflammation resolution", *Biochem Soc Trans* (review). DOI 10.1042/BST20253057, PMC12751055, PMID 41288617. Section "Tuft cell heterogeneity":
   > "tuft-2 cells express immune-associated genes, including the marker protein tyrosine phosphatase receptor type C (CD45/PTPRC) and SH2 domain-containing 6 (SH2D6) [17]."

   Its ref 17 is **Xiong et al. 2022** (as cited), "Intestinal Tuft-2 cells exert antimicrobial immunity via sensing bacterial metabolite N-undecanoylglycine", *Immunity*. DOI 10.1016/j.immuni.2022.03.001, PMID 35320705. ASTA returned no snippet from this paper, so the claim is not checked at source. It is mouse work. The tuft-1 / tuft-2 split itself comes from **Haber et al. 2017**, "A single-cell survey of the small intestinal epithelium", *Nature*, DOI 10.1038/nature24489, PMC6022292, PMID 29144463.
2. The same review notes that tuft-1 and tuft-2 "may represent the same subtype at different developmental stages rather than distinct subtypes [18]".

The ASTA service was slow and dropped calls during this search. Two queries were tried; one returned results. I found no human gut paper naming SH2D6 as a tuft cell marker. Such a claim may sit in single-cell atlas figures, which ASTA does not index.

### SPIB: direct support in human tuft cells; shared with M cells

1. **Tsukamoto et al. 2026**, "Unique Human Intestinal Tuft Cell Features Revealed by Pluripotent Stem Cell-Derived Mini-Guts", *Gastro Hep Advances*. DOI 10.1016/j.gastha.2026.101062, PMC13508624, PMID 42657340. Section "Tuft Cells in Organoids Recapitulate Key Expression Profiles Observed in the Human Intestine":
   > "SPIB, which encodes the Spi-B transcription factor (SPI-B), emerged as one of the most highly upregulated genes in organoidderived tuft cells (Figure 4D). Although SPI-B is a master regulator of M cell differentiation, 30 other canonical M cell markers were not detected (Figure 4F). This selective expression pattern was corroborated by analysis of human SI tuft cells (Figure 4G), indicating that SPIB was expressed in human intestinal tuft cells"

   Human; organoids, checked against primary human small intestine tuft cells.
2. **Cao et al. 2026**, "Peyer's patch M cells organize an epithelial niche that sustains group 3 innate lymphoid cells and IL-22", *Nat Immunol*. DOI 10.1038/s41590-026-02606-3, PMC13506346, PMID 42601474. Mouse SPI-B reporter:
   > "Unsupervised clustering of SPI-B-tdTomato + IECs resolved seven transcriptionally distinct clusters comprising four tuft cell clusters and three M cell clusters"

   So in mouse gut, SPI-B reporter cells are tuft cells and M cells.
3. **Valenti et al. 2025**, "Regulatory network analysis of Dclk1 gene expression reveals a tuft cell-ILC2 axis that inhibits pancreatic tumor progression", *Cell Rep*. DOI 10.1016/j.celrep.2025.115734, PMC12270461, PMID 40408246. Mouse pancreas, not gut:
   > "In the intestine, SPIB promotes the differentiation of Lgr5 + stem cells into microfold cells"

SPIB is expressed in gut tuft cells, but it is better known as the M cell master regulator. This fits our data: M cells (99%) and BEST4 cells (95-98%) detect it more often than tuft cells (87%).

### SOX4: indirect support (mouse; a progenitor and fate factor, not a mature tuft marker)

1. **Gracz et al. 2018**, "SOX4 Promotes ATOH1-independent Intestinal Secretory Differentiation Toward Tuft and Enteroendocrine Fates", *Gastroenterology*. DOI 10.1053/j.gastro.2018.07.023, PMC6232678, PMID 30055169. Abstract:
   > "In scRNA-seq analysis, Sox4+/Atoh1− cells were enriched for ISCs, progenitors, and tuft cells; 12.5% of Sox4- expressing cells co-expressed Atoh1 and were enriched for enteroendocrine cells."

   Discussion:
   > "This role would be consistent with the crypt-restricted expression of Sox4"

   > "SOX4 high cells may represent a tuft cell progenitor population."

   This is mouse work. It ties SOX4 to tuft fate, but places it in crypt stem and progenitor cells. That matches our data: SOX4 is detected more often in EEC Progenitors (93%) and ISCs (90%) than in Tuft Cells (77%).

_Searching remaining markers..._

## This dataset: DE and expression

- DE is vs-rest, computed on demand on CAP for this label (ranked by logFC and by score). A blank means the gene was not in the ranked list.
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.
- LRMP is not in the dataset under that name. Its row uses IRAG2, so the LRMP and IRAG2 rows show the same expression.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| POU2F3 | 42 | 18 | 88.0 | 1/27 | Tuft Progenitors 59% |
| TRPM5 | 45 | 15 | 89.1 | 1/27 | Tuft Progenitors 70% |
| LRMP (as IRAG2) | see IRAG2 | see IRAG2 | 97.9 | 1/27 | Tuft Progenitors 90% |
| SH2D6 | 29 | 2 | 97.3 | 1/27 | Tuft Progenitors 91% |
| SOX4 | not ranked | 86 | 76.6 | 7/27 | EEC Progenitors 93%; Intestinal Stem Cells (ISC) 90%; Enterocyte Progenitors 84% (+3 more); 50% or more in 18 of 27 labels |
| CD24 | not ranked | 84 | 73.5 | 6/27 | Brunners Gland Cells 96%; Foveolar Cells 94%; Mid Crypt Colonocytes 82% (+2 more); 50% or more in 15 of 27 labels |
| SPIB | 102 | 24 | 87.3 | 4/27 | Microfold Cells (M Cells) 99%; BEST4 Enterocytes 98%; BEST4 Colonocytes 95% |
| IRAG2 | 27 | 1 | 97.9 | 1/27 | Tuft Progenitors 90% |

## Summary

_To follow._

## Gaps

_To follow._
