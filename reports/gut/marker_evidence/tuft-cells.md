# Tuft Cells: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Tuft Cells", CAP label 951564, 2,993 cells
- **CAP term:** CL:0002204 *tuft cell*
- **Best term in CL v2026-11-13:** CL:0019032 *mature intestinal tuft cell*. See [below](#best-term-in-cl-v2026-11-13).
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

LRMP is a previous HGNC symbol for IRAG2. The marker list therefore names the same gene twice, as LRMP and as IRAG2. The literature search below used both names.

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

The authors' table writes "LRMP (IRAG2)", so it lists one gene under both names. CAP has split this into two entries.

The authors' table maps the label to CL:0019032 *intestinal tuft cell*. CAP uses the broader CL:0002204 *tuft cell*. The two do not match.

The parent "Epithelial" row lists KRT19, KRT20, EPCAM and ELF3. Its comments are about splitting small and large intestine, not about tuft cells.

The CAP markers match this table, apart from the extra IRAG2 entry. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "tuft cells" or any of these markers, in the sentences we extracted.

## Literature (ASTA)

### POU2F3: direct support (mouse, and human organoids)

1. **Gerbe et al. 2016**, "Intestinal epithelial tuft cells regulate type 2 mucosal responses required for expulsion of helminth parasites", *Nature*. DOI 10.1038/nature16527, PMC7614903, PMID 26762460. Main text (section labelled "Letter reSeArCH" in ASTA). Mouse:
   > "Pou2f3 represents the first identified transcription factor that is specifically required to specify the tuft cell lineage in the intestinal epithelium … Expectedly, Pou2f3 −/− mice completely lacked tuft cells"
2. **Ting and von Moltke 2019**, "The Immune Function of Tuft Cells at Gut Mucosal Surfaces and Beyond", *J Immunol*. DOI 10.4049/jimmunol.1801069, PMC6383804, PMID 30782851. Review, marker table (section "UEA-1" in ASTA). Mouse:
   > "POU2F3 is constitutively expressed in all tuft cells, including early tuft cells in intestinal crypts (38,39)."

   "Early tuft cells in intestinal crypts" fits the HGCA "Tuft Progenitors" label, where POU2F3 is detected in 59% of cells.
3. **Bomidi et al. 2026**, "Inducible POU Class 2 Homeobox 3 Expression in Human Intestinal Organoids as a Model of Human Tuft Cells", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2026.101784, PMC13196542, PMID 41956399. Human organoids, main text (no section name in ASTA):
   > "They express genes canonically associated with taste signaling such as CHAT, TRPM5, and POU Class 2 Homeobox 3 (POU2F3). … POU2F3 plays a role in cell fate specification of tuft cells and is essential for tuft cell differentiation."

   Forcing POU2F3 on in human organoids gave cells with tuft shape that expressed "POU2F3, SUCNR1, TRPM5, PLCG2, ALOX5, KIT, and AVIL".

### TRPM5: direct support (mouse), with a caveat about enteroendocrine cells

1. **Ting and von Moltke 2019** (as above). Marker table (section "UEA-1" in ASTA). Mouse:
   > "Based on Trpm5-GFP reporter, all tuft cells in intestine (63,68) and nasal cavity (75, 80) express TRPM5."
2. **Nadjsombati et al. 2018**, "Detection of succinate by intestinal tuft cells triggers a type 2 innate immune circuit". DOI 10.1016/j.immuni.2018.06.016, PMC6084797, PMID 30021144 (ASTA lists the venue as bioRxiv). Introduction. Mouse:
   > "a Trpm5-GFP reporter mouse demonstrated that expression of Trpm5 in the intestinal tract is restricted to tuft cells (Bezençon et al., 2008)."
3. Caveat. **Gerbe et al. 2011**, "Distinct ATOH1 and Neurog3 requirements define tuft cells as a new secretory cell type in the intestinal epithelium", *J Cell Biol*. DOI 10.1083/jcb.201010127, PMC3051826, PMID 21383077. Introduction:
   > "Similarly, -gustducin, Trpm5, and Ulex europaeus lectin 1 expression have also been reported in subtypes of enteroendocrine cells"

   **Campillo Poveda et al. 2023** (*Cells*, DOI 10.3390/cells12202477, PMC10605326, PMID 37887321), section "Tuft Cell Differentiation and Gene Expression", says the same for mouse: "enteroendocrine cells also express functional TRPM5, meaning that this product is not a specific marker for tuft cells". In this dataset TRPM5 is still most detected in Tuft Cells (89%); enteroendocrine labels are not in the top other label.
4. Human. **Banerjee et al. 2019** (bioRxiv preprint, "Commensal-derived succinate enhances tuft cell specification and suppresses ileal inflammation", DOI 10.1101/776724; ASTA gave no PMID) used TRPM5 to mark human ileal tuft cells in scRNA-seq. Results:
   > "our single-cell RNA sequencing (scRNA-seq) data from the normal human ileum showed that the DCLK1 gene was not significantly expressed in human tuft cells, demarcated by TRPM5, compared to murine tuft cells"

### LRMP (IRAG2): direct support (mouse); human evidence not found in text

LRMP is the previous HGNC symbol for IRAG2. I searched under both names. Newer papers use IRAG2; the key mouse paper uses Lrmp.

1. **Chang et al. 2021**, "Tumor suppressor p53 regulates intestinal type 2 immunity", *Nat Commun*. DOI 10.1038/s41467-021-23587-x, PMC8184793, PMID 34099671. Results. Mouse scRNA-seq and immunofluorescence:
   > "Notably, 87% of Lrmp-expressing cells were tuft cells (n = 101), which accounts for 99% (101 out of 102 cells) of the tuft cells sequenced in this dataset. … confirming that Lrmp is specifically expressed at high levels in tuft cells. Similar results were obtained with IF staining of mouse intestinal tissues; positive staining of Lrmp was observed in 98.3% of tuft cells with Dclk1-positive staining (294 out of 299 cells)"
2. **Prüschenk et al. 2023**, "Novel Functional Features of cGMP Substrate Proteins IRAG1 and IRAG2", *Int J Mol Sci*. DOI 10.3390/ijms24129837, PMC10298018, PMID 37372987. Review, section "IRAG2 as a Substrate of cGMP-Dependent Protein Kinase I". Second-hand, citing Chang 2021:
   > "IRAG2 is expressed in intestinal tuft cells and interacts with the IP 3 R-II in MEF cells [63]"

   The same group notes IRAG2 is also found in "B-cell lines, T-cell lines, spleen, thymus" and taste cells. So it is not tuft-specific outside the epithelium.
3. No paper in ASTA's indexed text named LRMP or IRAG2 as a human intestinal tuft cell marker. Human tuft cell scRNA-seq studies (for example Huang et al. 2024, *Nature*, DOI 10.1038/s41586-024-07952-6) show marker genes in figures, which ASTA does not index.

The CAP rationale says LRMP is "a more distinct marker" than POU2F3. In this dataset that holds for DE (IRAG2 is rank 1 by score) but both genes are also high in Tuft Progenitors.

### SH2D6: indirect support only (mouse, tuft-2 subset)

1. **Huang, Peng and Yu 2025**, "Tuft cell-mediated pathogen sensing and inflammation resolution", *Biochem Soc Trans*. DOI 10.1042/BST20253057, PMC12751055, PMID 41288617. Review, section "Tuft cell heterogeneity":
   > "tuft-2 cells express immune-associated genes, including the marker protein tyrosine phosphatase receptor type C (CD45/PTPRC) and SH2 domain-containing 6 (SH2D6) [17]."

   Their ref 17 is **Xiong et al. 2022**, "Intestinal Tuft-2 cells exert antimicrobial immunity via sensing bacterial metabolite N-undecanoylglycine", *Immunity*, DOI 10.1016/j.immuni.2022.03.001, PMID 35320705. ASTA returned no SH2D6 text from it, so the claim is not checked at its source. This is mouse work.
2. A second search for SH2D6 in human tuft cells found no text naming the gene. Human tuft single-cell papers likely show it in figures, which ASTA does not index.

The literature ties SH2D6 to one tuft subset (tuft-2), not all tuft cells. In this dataset it is detected in 97% of Tuft Cells and 91% of Tuft Progenitors, so here it behaves as a pan-tuft gene.

### SOX4: direct support for a role in tuft lineage (mouse), but marks progenitors

1. **Gracz et al. 2018**, "SOX4 Promotes ATOH1-independent Intestinal Secretory Differentiation Toward Tuft and Enteroendocrine Fates", *Gastroenterology*. DOI 10.1053/j.gastro.2018.07.023, PMC6232678, PMID 30055169. Abstract. Mouse:
   > "In scRNA-seq analysis, Sox4+/Atoh1− cells were enriched for ISCs, progenitors, and tuft cells; 12.5% of Sox4- expressing cells co-expressed Atoh1 and were enriched for enteroendocrine cells. In organoids, overexpression of SOX4 was sufficient to induce differentiation of tuft and enteroendocrine cells"

   The same paper's Discussion ties SOX4 to the crypt and to progenitors:
   > "This role would be consistent with the crypt-restricted expression of Sox4 … SOX4 high cells may represent a tuft cell progenitor population."

So SOX4 drives the tuft fate, but the literature places it in stem cells and progenitors, not mature tuft cells. That matches this dataset: SOX4 is higher in EEC Progenitors (93%) and ISC (90%) than in Tuft Cells (77%).

### CD24: direct support (mouse), not specific

1. **Buissant des Amorie et al. 2025**, "Intestinal tuft cell subtypes represent successive stages of maturation driven by crypt-villus signaling gradients", *Nat Commun*. DOI 10.1038/s41467-025-61878-9, PMC12284190, PMID 40695798. Section "Cytokines drive the generation of new tuft-1 cells but are insufficient to advance their maturation". Mouse organoids:
   > "we performed live imaging with fluorescent anti-CD24, a known tuft cell marker 7,26 that is already expressed in tuft-p cells"

   Their refs 7 and 26 are "Tuft cell-derived acetylcholine promotes epithelial chloride secretion and intestinal helminth clearance" (*Immunity* 2024, DOI 10.1016/j.immuni.2024.03.023, PMID 38744291) and "Tuft cell IL-17RB restrains IL-25 bioavailability and reveals context-dependent ILC2 hypoproliferation" (bioRxiv 2024, DOI 10.1101/2024.03.04.583299, PMID 38496438). I did not fetch their authors or check the CD24 claim at source.
2. **Valenti et al. 2025** (*Cell Rep*, below) lists Cd24a among "tuft cell markers" in mouse pancreatic tuft-like cells. This is not gut.

CD24 is a tuft marker in mouse, and is already on in tuft precursors. In this dataset it is broad: detected in at least half the cells of 15 of 27 labels, and highest in Brunners Gland Cells (96%). It does not pick out tuft cells here.

### SPIB: direct support (human organoids and tissue), shared with M cells

1. **Tsukamoto et al. 2026**, "Unique Human Intestinal Tuft Cell Features Revealed by Pluripotent Stem Cell-Derived Mini-Guts", *Gastro Hep Advances*. DOI 10.1016/j.gastha.2026.101062, PMC13508624, PMID 42657340. Section "Tuft Cells in Organoids Recapitulate Key Expression Profiles Observed in the Human Intestine". Human:
   > "SPIB, which encodes the Spi-B transcription factor (SPI-B), emerged as one of the most highly upregulated genes in organoidderived tuft cells (Figure 4D). Although SPI-B is a master regulator of M cell differentiation, 30 other canonical M cell markers were not detected (Figure 4F). This selective expression pattern was corroborated by analysis of human SI tuft cells (Figure 4G), indicating that SPIB was expressed in human intestinal tuft cells"
2. **Cao et al. 2026**, "Peyer's patch M cells organize an epithelial niche that sustains group 3 innate lymphoid cells and IL-22", *Nat Immunol*. DOI 10.1038/s41590-026-02606-3, PMC13506346, PMID 42601474. Main text (no section name in ASTA). Mouse SPI-B reporter:
   > "Unsupervised clustering of SPI-B-tdTomato + IECs resolved seven transcriptionally distinct clusters comprising four tuft cell clusters and three M cell clusters"
3. **Valenti et al. 2025**, "Regulatory network analysis of Dclk1 gene expression reveals a tuft cell-ILC2 axis that inhibits pancreatic tumor progression", *Cell Rep*. DOI 10.1016/j.celrep.2025.115734, PMC12270461, PMID 40408246. Mouse pancreas, not gut. It notes that SPIB "was also included in tuft cell gene signatures of other organs".

SPIB is a real tuft gene in human and mouse gut. But it is shared with M cells. In this dataset it is higher in Microfold Cells (99%), BEST4 Enterocytes (98%) and BEST4 Colonocytes (95%) than in Tuft Cells (87%).

### IRAG2

IRAG2 is the current HGNC symbol for LRMP. The evidence is under LRMP above. In this dataset the IRAG2 numbers are the LRMP numbers.

## This dataset: DE and expression

- DE is vs-rest, computed on demand on CAP for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.
- LRMP is not in the dataset. Its numbers below are for IRAG2.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| POU2F3 | 42 | 18 | 88.0 | 1/27 | Tuft Progenitors 59% |
| TRPM5 | 45 | 15 | 89.1 | 1/27 | Tuft Progenitors 70% |
| LRMP (as IRAG2) | 27 | 1 | 97.9 | 1/27 | Tuft Progenitors 90% |
| SH2D6 | 29 | 2 | 97.3 | 1/27 | Tuft Progenitors 91% |
| SOX4 | not in top 200 | 86 | 76.6 | 7/27 | EEC Progenitors 93%; Intestinal Stem Cells (ISC) 90%; Enterocyte Progenitors 84%; at least 50% in 18 of 27 labels |
| CD24 | not in top 200 | 84 | 73.5 | 6/27 | Brunners Gland Cells 96%; Foveolar Cells 94%; Mid Crypt Colonocytes 82%; at least 50% in 15 of 27 labels |
| SPIB | 102 | 24 | 87.3 | 4/27 | Microfold Cells (M Cells) 99%; BEST4 Enterocytes 98%; BEST4 Colonocytes 95% |
| IRAG2 | 27 | 1 | 97.9 | 1/27 | Tuft Progenitors 90% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| POU2F3 | listed | direct: Gerbe 2016 (mouse, lineage-defining); Ting 2019; Bomidi 2026 (human organoids) | rank 42 (logFC), 18 (score) | 88%, 1st; Tuft Progenitors 59% | supported; the core tuft gene |
| TRPM5 | listed | direct: Ting 2019, Nadjsombati 2018 (mouse); Banerjee 2019 (human ileum, preprint); also reported in some EECs (Gerbe 2011) | rank 45, 15 | 89%, 1st; Tuft Progenitors 70% | supported |
| LRMP (IRAG2) | listed as "LRMP (IRAG2)" | direct: Chang 2021 (mouse); human not found in text | rank 27, 1 | 98%, 1st; Tuft Progenitors 90% | supported in mouse; top DE gene here; duplicate of IRAG2 |
| SH2D6 | listed | indirect: tuft-2 subset (review citing Xiong 2022, mouse) | rank 29, 2 | 97%, 1st; Tuft Progenitors 91% | plausible; works as a pan-tuft gene in this dataset |
| SOX4 | listed | direct for tuft fate, but in stem and progenitor cells (Gracz 2018, mouse) | score rank 86 only | 77%, 7th; broad | weak marker for mature tuft cells; better for progenitors |
| CD24 | listed | direct (mouse, Buissant des Amorie 2025), not specific | score rank 84 only | 74%, 6th; broad | not useful as a marker in this dataset |
| SPIB | listed | direct: Tsukamoto 2026 (human); Cao 2026 (mouse); shared with M cells | rank 102, 24 | 87%, 4th; M cells 99%, BEST4 cells 95-98% | real tuft gene, not specific; flag for M cells and BEST4 cells |
| IRAG2 | (as LRMP) | see LRMP | rank 27, 1 | 98%, 1st | same gene as LRMP |

- The three canonical markers (POU2F3, TRPM5, LRMP/IRAG2) are well supported and are each most detected in this label. LRMP/IRAG2 and SH2D6 lead the DE list.
- LRMP and IRAG2 are the same gene. The CAP marker list could drop one entry, or write "IRAG2 (LRMP)" as the authors did.
- No marker separates Tuft Cells from Tuft Progenitors well. All four top genes are detected in 59-91% of Tuft Progenitors. The literature says POU2F3 is on in "early tuft cells in intestinal crypts" and CD24 in tuft precursors, so this is expected.
- SOX4, CD24 and SPIB are weak markers here. Each is higher in at least three other labels.
- The authors' Supplemental Table 2 maps this label to CL:0019032 *intestinal tuft cell*. CAP uses the broader CL:0002204 *tuft cell*. This should be checked at step 2 (mapping check), with OLS4.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019032 *mature intestinal tuft cell*
- **Parents:** CL:0019046 *intestinal tuft cell*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:0002204 *tuft cell* is not gut-specific. CL:0019032 existed as *intestinal tuft cell* and was renamed *mature intestinal tuft cell* in this release.
- **Definition:** "An intestinal tuft cell that is no longer proliferative and has developed a mature chemosensory apparatus, including a fully formed apical tuft and lateral cytospinules connecting to neighbouring cells. This cell senses luminal stimuli via taste receptors and succinate signalling, initiating type 2 immune responses through the secretion of interleukin-25 while modulating epithelial regeneration through prostaglandin synthesis. It expresses doublecortin-like kinase 1 (DCLK1) in mice (Hendel et al., 2022), and KIT proto-oncogene in humans (Huang et al., 2024). In human, this cell expresses the mature tuft markers TRPM5 and LRMP."
- **Genes named in the definition:** TRPM5 and LRMP (human), KIT (human) and DCLK1 (mouse). This report found direct support for TRPM5 and LRMP (IRAG2), and both are detected most in this label. They are also detected in Tuft Progenitors (TRPM5 70.4%, IRAG2 89.5%), so they do not mark the mature state alone. KIT and DCLK1 were not checked.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** POU2F3, TRPM5, LRMP, SOX4, CD24, SPIB, IRAG2
- **indirect:** SH2D6

## Gaps

- No human text source found for LRMP/IRAG2 or SH2D6 in tuft cells. Human tuft single-cell papers (for example Huang et al. 2024, Tsukamoto et al. 2026) probably show them in figures, which ASTA does not index.
- Xiong et al. 2022 (SH2D6, tuft-2) and the two CD24 sources cited by Buissant des Amorie 2025 were not checked at source.
- Banerjee et al. 2019 is a preprint; I did not look for a published version.
- CL mapping checked in OLS4 (2026-11-17): CL:0019032 *intestinal tuft cell* is a subclass of CL:0002204 *tuft cell*, so the authors' term is the more specific correct one. See `cl_term_check.md`.
- Markers that might separate Tuft Cells from Tuft Progenitors (for example, mature tuft-2 genes such as CHAT, or proliferation genes in progenitors) have not been checked in this dataset.
