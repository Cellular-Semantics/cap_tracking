# Paneth Cells: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Paneth Cells", CAP label 951578, 468 cells
- **CAP term:** CL:0000510 *paneth cell*
- **Best term in CL v2026-11-13:** CL:0000510 *paneth cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | DEFA5, LYZ, PLA2G2A |
| marker genes | DEFA5, DEFA6, LYZ, PRSS2, ITLN2, REG3A, PLA2G2A |
| negative markers | none |
| rationale | "Paneth cells are found mostly in small intestine and are identified here with defensins DEFA* alongside high PLA2G2A. These are even rarer than tuft cells" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Paneth Cells |
| `hgca_celltype_v0` | Secretory Paneth Cells |
| Markers | DEFA5, DEFA6, LYZ, PRSS2, ITLN2, REG3A, PLA2G2A |
| Negative markers | none given |
| CL term | CL:0000510 paneth cell; anatomy UBERON:0006799 "glandular epithelium" |
| approvals | four 👍 |
| comment | none |

The parent "Secretory Epithelial" row maps to CL:1100001 secretory epithelial cell and has no markers or comments. On the top "Epithelial" row, JRT writes: "There are considerable differences across the cephalo-caudal axis in epitheial cells (both absoptive and secretory) at level 2 and 3 - the vast majority of markers here refer to the colon." and notes that "The SI data here is largely is derived from the ileum".

The CAP marker genes match this table exactly. CAP picks DEFA5, LYZ and PLA2G2A as canonical. The table cites no papers for them.

## HGCA preprint text

The preprint's main text has no sentence that mentions "Paneth cells" or any of the seven markers (none found in our extract).

## Literature (ASTA)

### DEFA5: direct support (human)

1. **He et al. 2022**, "Optimized human intestinal organoid model reveals interleukin-22-dependency of paneth cell formation", *Cell Stem Cell*. DOI 10.1016/j.stem.2022.08.002, PMC9438971, PMID 36002022. Section "Optimized culture of human intestinal organoids":
   > "We therefore calculated a module score using the Paneth cell-specific markers DEFA5, DEFA6, PLA2G2A, PRSS2, REG3A, and ITLN2 to subcluster Paneth cells from goblet cells (Figure S3B)."

   This is human organoid scRNA-seq. The list matches six of the seven HGCA markers. The same paragraph says DEFA5 mRNA was hard to detect in their knock-in line, for technical reasons.
2. **Oliver et al. 2024**, "Single-cell integration reveals metaplasia in inflammatory gut diseases", *Nature*. DOI 10.1038/s41586-024-07571-1, PMC11578898, PMID 39567783. Section "Article":
   > "we observed a distinct disease-specific cluster of cells in the large intestine, which we annotated as Paneth cells based on the marker genes DEFA5, DEFA6, REG3A and PLA2G2A"

   This is a human gut single-cell atlas from the same group of authors as the HGCA. It also says these cells were absent from healthy colon.
3. **Ho et al. 2012**, "Antimicrobial Peptides and Colitis", *Current pharmaceutical design* (review). DOI 10.2174/13816128130108, PMC3662473, PMID 22950497. Section "Human Alpha Defensin (HD5 and HD6)":
   > "Another group of human alpha defensin (HD5 and HD6) is expressed only in Paneth cells of the human duodenum, jejunum and ileum [3]. HD-5 and HD-6 are not expressed in normal adult colon, possibly due to the lack of Paneth cells [12]."

   HD5 is the DEFA5 protein. The primary source for HD5 in human Paneth cells is **Jones and Bevins 1992**, "Paneth cells of the human small intestine express an antimicrobial peptide gene.", *Journal of Biological Chemistry*. DOI 10.1016/s0021-9258(18)50079-x, PMID 1429669. Abstract: "This gene, designated human defensin-5, is highly expressed in Paneth cells of the small intestine." Ho et al.'s ref 3 is **Cunliffe 2003**, "Alpha-defensins in the gastrointestinal tract.", *Molecular Immunology*, PMID 14568393 (ASTA gives no DOI and no text, so not checked at source).
4. Caveat. **Wang et al. 2023**, "Bile acid-dependent transcription factors and chromatin accessibility determine regional heterogeneity of intestinal antimicrobial peptides", *Nat Commun*. DOI 10.1038/s41467-023-40565-7, PMC10444805, PMID 37607912. The quote is from the authors' reply to reviewers (peer review file), "Reviewer #2 (Remarks to the Author)":
   > "DEFA5, DEFA6, REG3A, and PRSS2 are highly expressed in Paneth cells. DEFA5, DEFA6, and REG3A are widely expressed in other ileum epithelial cell types"

   and: "stem cells serve as an important source of α-defensins, REG3A and REG3G in the human proximal small intestine, besides Paneth cells". This fits the 42% DEFA5 detection in Secretory Progenitors in this dataset.
5. **Burclaff et al. 2022**, "A Proximal-to-Distal Survey of Healthy Adult Human Small Intestine and Colon Epithelium by Single-Cell Transcriptomics". DOI 10.1016/j.jcmgh.2022.02.007 (*CMGH*), PMC9043569, PMID 35176508. ASTA lists this record under *bioRxiv* 2021. Section "Paneth Cells":
   > "PCs were defined using DEFA5, DEFA6, ITLN2, and PLA2G2A (Figure 7A)."

   Human scRNA-seq, healthy adult small intestine and colon.

### LYZ: direct support, but not specific (human)

1. **Burclaff et al. 2022** (as above). Section "Paneth Cells":
   > "Surprisingly, the murine marker LYZ was not unique to human PCs, with expression also seen in BEST4 þ cells and high expression in FAE (Figure 7B). … Other human intestinal scRNAseq reports also have indicated that LYZ mRNA is not unique to PCs, with 1 report showing that LYZ is not a top PC DEG 8 and another showing LYZ as a DEG for M cells, 10 consistent with our findings"

   and: "although human PCs indeed express LYZ, the presence of this gene product alone is insufficient to determine PC identity or presence." FAE is follicle-associated epithelium, where M cells sit. This matches LYZ in 90% of Microfold Cells (M Cells) in this dataset.
2. **Yu et al. 2020**, "Paneth cell-derived lysozyme defines the composition of mucolytic microbiota and the inflammatory tone of the intestine", *Immunity*. DOI 10.1016/j.immuni.2020.07.010, PMC7461615, PMID 32814028. Introduction:
   > "In humans, macrophage-and Paneth cell-derived lysozyme is encoded by a single LYZ gene on chromosome 12q15."

   The paper adds that "Macrophages and neutrophils are major sources of lysozyme within the intestinal lamina propria (LP)." Mouse work; the quote is about human genetics.
3. **Wang et al. 2023** (as above, reply to reviewers): "LYZ was widely expressed in the epithelial cells of proximal SI". So LYZ is not Paneth-specific in duodenum either.
4. **He et al. 2022** (as above) used LYZ only as a check, not in their Paneth module score: "Cells in the Paneth cell cluster expressed high levels of LYZ, another commonly used marker to identify Paneth cells".

### PLA2G2A: direct support, not specific to small-intestine Paneth cells (human and mouse)

1. **Burclaff et al. 2022** and **He et al. 2022** (as above) both use PLA2G2A to define human Paneth cells. **Oliver et al. 2024** (as above) uses it for metaplastic Paneth cells in inflamed colon.
2. **Murata et al. 1993**, "Expression of group-II phospholipase A2 in malignant and non-malignant human gastric mucosa.", *British Journal of Cancer*. DOI 10.1038/bjc.1993.294, PMC1968315, PMID 8318399. Discussion:
   > "The expression of M-PLA2 in a granular pattern was observed among many secretory vesicles in almost all Paneth cells, behaving as secretory cells."

   Human tissue, immunostaining. M-PLA2 is their name for group II PLA2 (PLA2G2A). The Paneth cells here are in intestinal metaplasia of the stomach.
3. **Miki et al. 2022**, "Group IIA secreted phospholipase A2 controls skin carcinogenesis and psoriasis by shaping the gut microbiota", *JCI Insight*. DOI 10.1172/jci.insight.152611, PMC8855835, PMID 35076024. Results:
   > "it has been reported that sPLA 2 -IIA is expressed almost exclusively in Paneth cells in the small intestine of BALB/c mice (25,26,29). Indeed, we confirmed that Pla2g2a was abundantly expressed in the small intestine (jejunum = ileum > duodenum) and to a lesser extent in the large intestine"

   Mouse. Many common lab mouse strains carry a Pla2g2a mutation, so mouse data are strain-dependent (not checked here).
4. Caveat. **Wang et al. 2023** (as above, reply to reviewers): "PLA2G2A is an AMP co-expressed in SI and LI, not an SI-specific AMP." **Dotti et al. 2016**, "Alterations in the epithelial stem cell compartment could contribute to permanent changes in the mucosa of patients with ulcerative colitis", *Gut*. DOI 10.1136/gutjnl-2016-312609, PMC5749340, PMID 27803115, section "Inflammatory bowel disease", writes of "The downregulation of PLA2G2A in secretory cells" in UC-derived colon epithelium. So colon epithelium expresses PLA2G2A outside Paneth cells. Both fit PLA2G2A in 69% of Colonocyte Progenitors in this dataset.

### DEFA6: direct support (human)

1. **Márkász et al. 2018**, "Diminished DEFA6 Expression in Paneth Cells Is Associated with Necrotizing Enterocolitis", *Gastroenterology Research and Practice*. DOI 10.1155/2018/7345426, PMC6215571, PMID 30420878. Abstract:
   > "Defensin alpha-6 (DEFA6) is a specific marker for Paneth cells acting as part of the innate immunity in the human intestines."

   Human tissue, immunostaining.
2. **Burclaff et al. 2022**, **He et al. 2022** and **Oliver et al. 2024** (all as above) use DEFA6 to define human Paneth cells, and **Ho et al. 2012** (as above) says HD6 is "expressed only in Paneth cells of the human duodenum, jejunum and ileum".
3. Caveat. **Wang et al. 2023** (as above, reply to reviewers) says DEFA6 is "widely expressed in other ileum epithelial cell types". In this dataset DEFA6 is in 29% of Secretory Progenitors.

### PRSS2: direct but thin support (human)

1. **Wang et al. 2023** (as above, reply to reviewers): "DEFA5, DEFA6, REG3A, and PRSS2 are highly expressed in Paneth cells. … PRSS2 is expressed at a lower level in other ileum epithelial cell types."
2. **He et al. 2022** (as above) includes PRSS2 in its "Paneth cell-specific markers" module.
3. **Shirafuji et al. 2003**, "Structural Determinants of Procryptdin Recognition and Cleavage by Matrix Metalloproteinase-7*", *Journal of Biological Chemistry*. DOI 10.1074/JBC.M210600200, PMID 12482850. Discussion:
   > "human Paneth cells release the ␣-defensin HD5 precursor, pro-HD5-(20 -94), into the small intestinal lumen (11), and pro-HD5(20 -94) is processed rapidly after secretion by anionic and meso isoforms of trypsin and not by MMP-7, which human Paneth cells lack"

   Anionic trypsin is the PRSS2 product (Barresi et al. 2023, *iScience*, says "PRSS2 (anionic trypsin or trypsin-2)"; identifiers not looked up). The source for trypsin in Paneth cells is **Ghosh et al. 2002**, "Paneth cell trypsin is the processing enzyme for human defensin-5", *Nature Immunology*. DOI 10.1038/ni797, PMID 12021776. ASTA has no abstract or text for it, so it is cited by title only. **Gassler 2017**, "Paneth cells in intestinal physiology and pathophysiology", *World Journal of Gastrointestinal Pathophysiology*, DOI 10.4291/wjgp.v8.i4.150, PMC5696613, PMID 29184701, section "PEPTIDES", repeats it: "In contrast to mice, trypsin is found in human Paneth cells as an activating protease for prodefensins and the antimicrobial protein Reg3A [41]" (ref 41 is Ghosh 2002).

   No paper found that names PRSS2 by gene symbol as a Paneth marker in a peer-reviewed main text. The single-cell claims may sit in figures, which ASTA does not index.

### ITLN2: direct support (human)

1. **Nonnecke et al. 2022**, "Human intelectin-2 (ITLN2) is selectively expressed by secretory Paneth cells", *The FASEB Journal*. DOI 10.1096/fj.202101870R, PMC9262044, PMID 35182405. Discussion:
   > "Within the small intestine, ITLN2 expression is restricted to Paneth cells and localized to their secretory granules. ITLN2 mRNA levels mirror the highly abundant human αdefensins, DEFA5 (HD5) and DEFA6 (HD6) … Together, our data identify ITLN2 as a specific marker for both Paneth cells of the small intestine, as well as metaplastic Paneth cells in the descending colon, sigmoid, and rectum."

   Abstract: "ITLN2 mRNA expression was undetectable in control colon tissue". Mice have no ITLN2 ortholog, so this marker is human-only.
2. **Burclaff et al. 2022** (as above) uses ITLN2 to define Paneth cells. **Wang et al. 2023** (as above, reply to reviewers): "ITLN2 is specifically expressed in Paneth cells."

### REG3A: direct support, not specific (human)

1. **George et al. 2008**, "In vivo gene expression profiling of human intestinal epithelial cells: analysis by laser microdissection of formalin fixed tissues", *BMC Genomics*. DOI 10.1186/1471-2164-9-209, PMC2394537, PMID 18457593. Section "Transcriptional profiling of ileal crypt epithelium":
   > "Reg3A was transcribed, on average, at >4000 fold higher levels in crypt epithelial cells than measured in villus epithelial cells (Figures 5 and 6A). Reg3A has been shown previously to be expressed in intestinal Paneth cells [22][23][24] … Our findings indicate that Reg3A is constitutively transcribed at substantial levels, similar to HD5 and trypsin in Paneth cells of the human ileum."

   Human ileum, microdissected crypts (not single cells).
2. **Weber et al. 2017**, "The association between acute graft-versus-host disease and antimicrobial peptide expression in the gastrointestinal tract after allogeneic stem cell transplantation", *PLoS ONE*. DOI 10.1371/journal.pone.0185265, PMC5608405, PMID 28934349. Section "Expression of Paneth cell AMPs differs between stomach, small intestine and large intestine":
   > "For all three Paneth cell AMPs (Reg3α, HD5 und HD6), we found significant differences in relative expression between stomach, small intestine and large intestine according to the physiological distribution of Paneth cells in the GI tract."
3. **He et al. 2022** and **Oliver et al. 2024** (as above) use REG3A to define human Paneth cells.
4. Caveat. **Wang et al. 2023** (as above, reply to reviewers): REG3A is "widely expressed in other ileum epithelial cell types", and stem cells are "an important source of α-defensins, REG3A and REG3G in the human proximal small intestine, besides Paneth cells". **Zhou et al.** ("Inducible, but not constitutive, pancreatic REG/Reg isoforms are regulated by intestinal microbiota and pancreatic diseases"; identifiers not looked up), reanalysing Burclaff's data, says "REG3A and REG3G were also expressed by small intestinal stem cells". Fits REG3A in 30% of Secretory Progenitors here.

## This dataset: DE and expression

- DE is vs-rest, computed on demand on CAP for this label, ranked by logFC and by score.
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| DEFA5 | 5 | 2 | 98.9 | 1/27 | Secretory Progenitors 42% |
| LYZ | 11 | 5 | 98.1 | 1/27 | Microfold Cells (M Cells) 90%; Brunners Gland Cells 87% |
| PLA2G2A | 10 | 4 | 97.9 | 1/27 | Colonocyte Progenitors 69% |
| DEFA6 | 6 | 1 | 99.2 | 1/27 | Secretory Progenitors 29% |
| PRSS2 | 16 | 140 | 23.7 | 1/27 | Intestinal Stem Cells (ISC) 5% |
| ITLN2 | 8 | 6 | 89.7 | 1/27 | Intestinal Stem Cells (ISC) 6% |
| REG3A | 7 | 3 | 98.3 | 1/27 | Secretory Progenitors 30% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| DEFA5 | listed; CAP canonical | direct, human: Jones and Bevins 1992; Burclaff 2022; He 2022; Oliver 2024 | rank 5 (logFC), 2 (score) | 99%, 1st; Secretory Progenitors 42% | supported; the classic human Paneth marker |
| LYZ | listed; CAP canonical | direct, human, but Burclaff 2022 says it is "not unique to human PCs" (also BEST4+ cells, FAE / M cells) | rank 11, 5 | 98%, 1st; M cells 90%, Brunners Gland Cells 87% | expressed, but weak as a canonical marker; consider demoting |
| PLA2G2A | listed; CAP canonical | direct, human and mouse: Burclaff 2022; He 2022; Murata 1993; Miki 2022 (mouse). Also in colon epithelium (Wang 2023 reply; Dotti 2016) | rank 10, 4 | 98%, 1st; Colonocyte Progenitors 69% | supported in small intestine; not specific in colon |
| DEFA6 | listed | direct, human: Márkász 2018; Burclaff 2022; He 2022; Oliver 2024 | rank 6, 1 | 99%, 1st; Secretory Progenitors 29% | supported; top-scoring DE gene, a better canonical choice than LYZ |
| PRSS2 | listed | direct but thin, human: He 2022; Wang 2023 reply; trypsin in Paneth cells (Ghosh 2002, by title) | rank 16, 140 | 24%, 1st; ISC 5% | specific but low detection; a supporting marker only |
| ITLN2 | listed | direct, human: Nonnecke 2022 ("specific marker"); Burclaff 2022 | rank 8, 6 | 90%, 1st; ISC 6% | supported; the most specific marker in this dataset |
| REG3A | listed | direct, human: George 2008; Weber 2017; He 2022; Oliver 2024. Also in stem cells (Wang 2023 reply) | rank 7, 3 | 98%, 1st; Secretory Progenitors 30% | supported; not fully specific |

- All seven markers have direct literature support for human Paneth cells. Six of the seven match the Paneth module used by He et al. 2022.
- The CAP mapping to CL:0000510 *paneth cell* fits the marker evidence. The annotation was taken at face value; no annotation check was run.
- LYZ is the weakest canonical marker. It is high in M cells and Brunners Gland Cells in this dataset, as Burclaff 2022 predicts. DEFA6 or ITLN2 would be a stronger canonical choice.
- DEFA5, DEFA6 and REG3A are also seen in 30-42% of Secretory Progenitors. This fits reports of these genes in human stem cells (Wang 2023 reply to reviewers).
- PLA2G2A is shared with colonocytes. In the colon, Paneth cells are rare and mostly metaplastic (Oliver 2024; Nonnecke 2022). If this label holds colon cells, they may be metaplastic Paneth cells; region of origin has not been checked.
- The CAP rationale calls these cells "even rarer than tuft cells". This was not checked.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0000510 *paneth cell*
- **Parents:** CL:0000150 *glandular secretory epithelial cell*; CL:0000323 *lysozyme secreting cell*; CL:0002563 *intestinal epithelial cell*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "An epithelial cell found in the basal part of the intestinal glands (crypts of Lieberkuhn) including the appendix. Paneth cells synthesize and secrete lysozyme and cryptdins. Numerous in the deeper parts of the intestinal crypts, particularly in the duodenum, rich in zinc, contain large acidophilic granules, with irregular apical microvilli and prominent membrane-bound vacuoles containing matrix."
- **Genes named in the definition:** Lysozyme (LYZ), named as a product. LYZ is supported but is not unique to Paneth cells; in this dataset it is high in M cells and Brunners Gland Cells.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** DEFA5, LYZ, PLA2G2A, DEFA6, PRSS2, ITLN2, REG3A

## Gaps

- Ghosh et al. 2002 (trypsin in human Paneth cells) has no text in ASTA. Its link to PRSS2 by gene name is inferred.
- Cunliffe 2003 has not been read.
- The Wang et al. 2023 quotes come from the reply to reviewers, not the main paper. The main-text claims are likely in figures, which ASTA does not index.
- Tissue region (small intestine vs colon) and disease status of the 468 cells have not been checked.
- Tuft cell vs Paneth cell counts have not been checked against the rationale.
