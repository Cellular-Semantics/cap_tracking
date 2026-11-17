# Neutrophils: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Neutrophils", CAP label 951582, 251 cells
- **CAP term:** CL:0000775 *neutrophil*
- **Best term in CL v2026-11-13:** CL:0000775 *neutrophil*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | PROK2, IFIT2, CCL3L1 |
| marker genes | G0S2, CXCR2, S100A8, S100A9 |
| negative markers | none |
| synonyms | polymorphonuclear neutrophil, PMN |
| rationale | "Neutrophils by G0S2, CXCR2, S100A8 and S100A9. These are very sparse and low quality in dissociated data and bleed into monocytes" |
| rationale DOIs | none |

The canonical markers and the marker genes share no genes. The rationale names only the marker genes.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Myeloid › Granulocytes › Neutrophils |
| `hgca_celltype_v0` | Granulocytes Neutrophils |
| Markers | PROK2, IFIT2, CCL3L1, CXCR4, HCAR3, G0S2 |
| Negative markers | "CD14 only in Monocytes" |
| CL term | CL:0000775 neutrophil |

The comment column lists further genes:

- "CXCR2, MPO, FCGR3A (also monocytes)"
- "Cycling neutrophils CD15"
- A neutrophil gene list: "CEACAM8", "PROK2", "CXCR2", "S100A12", 'SPI1', 'KIT', 'GFI1', 'FUT4', 'FCGR3A', 'SELL'
- A quote attributed to Garrido et al., *Nat Commun* 2023 (PMC10372067): "the HCAR3, FCGR3B (CD16b), CMTM2 and PROK2 were specific neutrophil markers (Fig. 2b)."

Parent rows: "Granulocytes" (CL:0000094 granulocyte) with markers CLC, IL4, CPA3, FCGR2B; "Myeloid" (CL:0000763 myeloid cell) with markers C1QB, C1QA, CXCL5.

The CAP canonical markers (PROK2, IFIT2, CCL3L1) are the first three of the table's markers. Of the CAP marker genes, only G0S2 is in the table's marker list. CXCR2 is in the comment. S100A8 and S100A9 are not in the table at all.

## HGCA preprint text

None of the preprint sentences we extracted mention neutrophils. The only sentence that names one of the markers is about macrophages, not neutrophils: "perivascular resident macrophages engaging PAC/PVC/arteriolar endothelia via chemokine-ACKR1 and S100A9-CD36 axes ( Supplementary Fig. 13b )."

## Literature (ASTA)

### PROK2 (canonical): direct support, human colon

1. **Garrido-Trigo et al. 2023**, "Macrophage and neutrophil heterogeneity at single-cell spatial resolution in human inflammatory bowel disease", *Nat Commun*. DOI 10.1038/s41467-023-40156-6, PMC10372067, PMID 37495570. Section "Single-cell RNA sequencing reveals a marked heterogeneity of tissue neutrophils in inflammatory bowel disease colonic mucosa":
   > "Specific eosinophil markers included CLC, MS4A3, CCR3 and the "Th2" cytokines IL4 and IL13 (Supplementary Fig. 3a), while the HCAR3, FCGR3B (CD16b), CMTM2 and PROK2 were specific neutrophil markers (Fig. 2b)."

   This is human colonic mucosa, mostly IBD. It is the paper the authors quote in Supplemental Table 2. The marker panel itself is in Fig. 2b, which ASTA does not index.
2. **Itatani et al. 2020**, "Suppressing neutrophil-dependent angiogenesis abrogates resistance to anti-VEGF antibody in a genetic model of colorectal cancer", *PNAS*. DOI 10.1073/pnas.2008112117, PMC7474657, PMID 32817421. Section "G-CSF Causes Neutrophil Infiltration into Tumor Stroma":
   > "We found that polynuclear granulocytes in the tumors of DSStreated mice expressed both antigens (Fig. 3D and SI Appendix, Fig. S6A), as well as human CRC tissues (Fig. 3E)"

   The two antigens are Bv8/PROK2 and MPO. Mouse and human colorectal tumour, by immunohistochemistry.
3. **Zhang et al. 2023**, "Identifying neutrophil-associated subtypes in ulcerative colitis and confirming neutrophils promote colitis-associated colorectal cancer", *Front Immunol*. DOI 10.3389/fimmu.2023.1095098, PMC9950623, PMID 36845139. Discussion:
   > "Prokineticin 2 (PROK2) is an inflammatory cytokine-like molecule expressed primarily by macrophages and neutrophils infiltrating damaged tissues."

   This is a review-style statement. It also notes macrophages, so PROK2 may not be wholly neutrophil-specific.

### IFIT2 (canonical): direct in mouse colon, one subset only

1. **Huber et al. 2026**, "Phenotypic profiling of neutrophils in acute Clostridioides difficile infection identifies a TNF-induced activation signature associated with epithelial damage", *Gut Microbes*. DOI 10.1080/19490976.2026.2659430, PMC13108352, PMID 42023517. Section "Infiltrating colonic neutrophils exhibit a hyperinflammatory phenotype during CDI":
   > "Differential gene expression (DGE) analyses of these populations revealed increased expression of Rsad2, Ifit1, and Ifit2 transcripts in cNeu1; Retnlg, Ccl6, and S100a8 transcripts in cNeu2; and Nfkbia, Nfkb1, and Malt1 transcripts in cNeu3"

   This is mouse colon lamina propria during infection. Ifit2 marks one of three neutrophil subsets, not neutrophils as a whole.
2. **Garrido-Trigo et al. 2023** (above), same section, human IBD colon:
   > "N3 neutrophils displayed a marked IFN-response signature (e.g. GBP1, IRF1 and FCGR1A)."

   IFIT2 is an interferon-response gene, but this sentence does not name it. If it is in their N3 gene list, it would be in a figure (Fig. 6b), which ASTA does not index.

IFIT2 is a general interferon-stimulated gene. It is not a lineage marker for neutrophils. At best it marks an interferon-exposed neutrophil state.

### CCL3L1 (canonical): indirect only

No paper in the ASTA index was found naming CCL3L1 as a gut neutrophil marker. Two searches were run. What turned up concerns its close paralogues:

1. **Garrido-Trigo et al. 2023** (above), human IBD colon:
   > "Compared to N1 and N3, N2 neutrophils, instead expressed higher levels of CCL3, LGALS3 and CXCR4 (Fig. 6b, c)"
2. **Fraser et al. 2026**, "Mucosal Inflammation Shapes Human Neutrophil States in Tissue and Circulation", *bioRxiv*. DOI 10.64898/2026.03.21.713286, PMC13119313, PMID 42051301. Section "Oral specification results in distinct neutrophil transcriptional states":
   > "N9 neutrophils expressing additional regulatory (TNFAIP6, CD44, CD83), chemokine (CCL3, CCL3L3, CCL4, CCL4L2), and hypoxia/angiogenesis-related genes (HIF1A and VEGFA)"

   This is human oral mucosa, not gut.

CCL3 and its copies (CCL3L1, CCL3L3) are made by many myeloid cells, including monocytes and macrophages. They mark an activated tissue-neutrophil state at most.

### G0S2: indirect only (not gut)

No gut paper in the ASTA index was found naming G0S2 as a neutrophil marker. Two searches were run.

1. **Sun et al. 2026**, "Dual role of N4BP1 in neutrophil–epithelial crosstalk in periodontitis", *Front Immunol*. DOI 10.3389/fimmu.2026.1830039, PMC13253295, PMID 42292374. Section "Cell clustering and annotation":
   > "Neutrophils (FCGR3B, CSF3R, CXCR1, G0S2)"

   Human gingiva, not gut. They used G0S2 as one of four markers to call neutrophils.
2. **Gonzalez et al. 2022**, "Loss of G0/G1 switch gene 2 (G0S2) promotes disease progression and drug resistance in chronic myeloid leukaemia (CML) by disrupting glycerophospholipid metabolism". Section "G0S2 expression correlates with myeloid development…":
   > "murine G0s2 mRNA expression was lowest in primitive populations, and highest in mature granulocytes, lymphocytes and natural killer cells"

   Mouse blood cells, from microarray data. It is high in lymphocytes and NK cells too, so it is not neutrophil-specific. Venue, DOI and PMID were not looked up for this paper.

G0S2 is the only gene shared by the authors' marker list and the CAP marker genes.

### CXCR2: direct support, human colon

1. **Garrido-Trigo et al. 2023** (above). Discussion:
   > "Compared to available data on periphery, intestinal neutrophils, including a subset that shows a signature of IFN-inducible genes, express the maturation marker CXCR2"
2. **Eshghi et al. 2024**, "Molecular characterization of response to etrolizumab and anti-TNF reveals treatment resistance in ulcerative colitis is associated with an abundance of residual neutrophil subsets and inflammatory fibroblast populations", *bioRxiv*. DOI 10.1101/2024.07.02.601267. No PMID or PMCID was returned by ASTA. Abstract:
   > "PADI4hi and OSMhi neutrophils exhibited high levels of proteases (MMP9, LYZ), inflammatory cytokines (CXCL1, IL1B, OSM), and abundant cytokine or chemokine receptors (CXCR1, CXCR2)."

   Human UC colon biopsies. The same abstract says the most mature neutrophils switch to high CXCR4, so CXCR2 may not cover every state.

The authors' table also lists CXCR2 in its comment, with MPO and FCGR3A.

### S100A8 and S100A9: direct for neutrophils, but not specific

1. **Zhang et al. 2023**, "Interleukin 17 B regulates colonic myeloid cell infiltration in a mouse model of DSS-induced colitis", *Front Immunol*. DOI 10.3389/fimmu.2023.1055256, PMC9940313, PMID 36814913. Discussion:
   > "neutrophils were characterized by expression of a series of inflammatory markers, such as S100a9, S100a8, Il1f9, Mmp8, Mmp9, Tnf, Il1b, and Il1a"

   > "In this study, S100A9 is exclusive expressed in neutrophils, suggesting it is also a good biomarker of neutrophils"

   Mouse colon lamina propria, colitis model.
2. **Shimagami et al. 2026**, "Granulocyte heterogeneity in immune-mediated and inflammatory diseases: insights from single-cell transcriptomic analyses", *Int Immunol*. DOI 10.1093/intimm/dxag026, PMC13628270, PMID 42186818. Section "Neutrophil heterogeneity in autoimmune and autoinflammatory diseases":
   > "In inflammatory bowel disease, scRNA-seq and spatial transcriptomics of colon tissues have identified three subsets of infiltrating neutrophils, designated as N1, N2, and N3, which are characterized by the high expression of CXCL8/S100A9, CCL3, and ISGs, respectively (39)."

   Their ref 39 is Garrido-Trigo et al. 2023. This is a second-hand citation; I did not find the S100A9 claim in Garrido-Trigo's indexed text, so it is likely in a figure.

Both genes are also made by other cells. This matters here:

3. **Siddiqui et al. 2017**, "Update on clinical and research application of fecal biomarkers for gastrointestinal diseases", *World J Gastrointest Pharmacol Ther*. DOI 10.4292/wjgpt.v8.i1.39, PMC5292605, PMID 28217373. Section "Markers of inflammatory bowel disease":
   > "These proteins are released by cells of innate immunity and GI epithelial cells in condition of inflammation."
4. **Azizian-Farsani et al. 2020**, "Receptor for Advanced Glycation End Products Acts as a Fuel to Colorectal Cancer Development", *Front Oncol*. DOI 10.3389/fonc.2020.552283, PMC7551201, PMID 33117687. Section "S100A8/A9":
   > "S100A8/A9 is expressed in various cells of myeloid lineage, containing monocytes, granulocytes, early-stage macrophages, neutrophils, myeloid-derived suppressor cells (MDSCs), cancer cells, and myeloid-derived suppressor cells."

So S100A8 and S100A9 do not separate neutrophils from monocytes. The CAP rationale already says these cells "bleed into monocytes". In an epithelial dataset, inflamed epithelial cells may also express them.

## This dataset: DE and expression

- Neutrophils were excluded from the DE background and from the expression ranks for this dataset. We have no DE or detection results for this label.
- This is the epithelial dataset. 251 cells is small, and the CAP rationale says these cells are "very sparse and low quality in dissociated data and bleed into monocytes".

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| all | not computed | not computed | not computed | not computed | not computed |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| PROK2 (canonical) | listed | direct, human colon: Garrido-Trigo 2023; also mouse and human CRC (Itatani 2020) | not computed | not computed | best-supported marker; some macrophage expression reported |
| IFIT2 (canonical) | listed | direct but mouse only, one interferon-exposed subset (Huber 2026) | not computed | not computed | a state marker, not a neutrophil marker |
| CCL3L1 (canonical) | listed | indirect: only its paralogues CCL3 / CCL3L3 in tissue neutrophil subsets | not computed | not computed | weak; shared with monocytes and macrophages |
| G0S2 | listed | indirect: used to call neutrophils in human gingiva (Sun 2026); high in mouse lymphocytes too | not computed | not computed | plausible, not gut-tested, not specific |
| CXCR2 | in comment only | direct, human colon: Garrido-Trigo 2023; Eshghi 2024 | not computed | not computed | supported |
| S100A8 | not listed | direct, mouse colon (Zhang 2023); also monocytes, macrophages and inflamed epithelium | not computed | not computed | supported but not specific |
| S100A9 | not listed | direct, mouse colon (Zhang 2023); human colon via review (Shimagami 2026 citing Garrido-Trigo 2023) | not computed | not computed | supported but not specific |

- The literature supports neutrophils in the human gut, mostly in inflamed IBD colon. PROK2 and CXCR2 are the best-backed markers here. CL:0000775 *neutrophil* looks a fair mapping, taking the annotation at face value.
- The two CAP marker fields disagree. The canonical markers come from the authors' table. The marker genes (and the rationale) use a different, more generic set. Only G0S2 is in both the table and the CAP marker genes. S100A8 and S100A9 are in neither the table's markers nor its comment.
- Two of the three canonical markers are weak. IFIT2 marks an interferon response. CCL3L1 is a chemokine shared with monocytes. Better-backed neutrophil genes in the authors' own table are HCAR3 and CXCR4 (markers) and CXCR2, FCGR3B and CMTM2 (comment, Garrido-Trigo quote). CXCR4 marks only one tissue state (Garrido-Trigo N2; Eshghi CXCR4hi).
- We cannot say from this dataset whether the 251 cells are real neutrophils. They are excluded from DE and expression ranks. In an epithelial dataset they may be contaminants, doublets with epithelium, or monocytes, as the CAP rationale hints. S100A8 and S100A9 cannot rule out monocytes or inflamed epithelium.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0000775 *neutrophil*
- **Parents:** CL:0000094 *granulocyte*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "Any of the immature or mature forms of a granular leukocyte that in its mature form has a nucleus with three to five lobes connected by slender threads of chromatin, and cytoplasm containing fine inconspicuous granules and stainable by neutral dyes."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** PROK2, IFIT2, CXCR2, S100A8, S100A9
- **indirect:** CCL3L1, G0S2

## Gaps

- No DE or expression results exist for this label. Neutrophils were excluded from the background and ranks. Detection of PROK2, CXCR2, FCGR3B, HCAR3 and CD14 (the authors' negative marker) in these 251 cells has not been checked.
- Garrido-Trigo et al. 2023 Fig. 2b and Fig. 6b, c hold the marker panels. ASTA does not index figure legends, so IFIT2, CCL3L1 and S100A9 there have not been checked.
- The S100A9 claim for human colon neutrophils is second-hand (Shimagami 2026 citing Garrido-Trigo 2023).
- The Gonzalez et al. 2022 citation lacks venue and identifiers; they were not looked up.
- Which donors, regions and disease states these cells come from has not been checked (obs context).
