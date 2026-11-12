# Crypt Top Colonocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Crypt Top Colonocytes", CAP label 951559, 18,075 cells
- **CAP term:** CL:1000347 *colonocyte*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | CEACAM5, FABP1, AQP8 |
| marker genes | CEACAM5, FABP1, AQP8, TFF1, SLC26A3, CEACAM7, GUCA2A |
| negative markers | none |
| synonyms | colonocytes late, surface colonocyte |
| rationale | "Mature surface colonocytes at the crypt top, AQP8 high with SLC26A3, CEACAM5, CEACAM7, GUCA2A and TFF1." |
| rationale DOIs | none |
| ontology assessment | "No specific CL term for late/crypt top colonocytes - we separate these from other colonocytes to provide more resolution on epithelial subtypes" |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Colonocytes › Crypt Top Colonocytes |
| `hgca_celltype_v0` | Colonocytes Late |
| Markers | CEACAM5, FABP1, AQP8, TFF1, SLC26A3, CEACAM7, GUCA2A |
| Negative markers | none given |
| CL term | CL:1000347 (the table names it "enterocyte of colon"); tissue UBERON:0000397 colonic epithelium |
| comment | "VG: TFF1 seems more like a marker of maduration, works well as well to identify mature goblet cells. Shown nicely in this paper by IF doi: 10.1084/jem.20191130." |
| CL note | "Decided late colonocytes are what the CL term colonocyte is refering to in the ontology.   added DUOX2" |

On the parent "Colonocytes" row, VG writes: "a possibility could be using AQP8+ as marker of the most differentiated/top-crypt colonocyte." JRT adds: "AQP8 is a marker of surface colonocytes". The parent row's markers are ADH1C, CD24, CA1, CA2, PLA2G2A and PLAC8.

The CAP markers match this table exactly. The table cites one paper (for TFF1, given as a DOI in VG's comment). It cites no papers for the other markers. The CL note says DUOX2 was "added", but DUOX2 is not in the Markers cell or on CAP.

## HGCA preprint text

No sentence in the preprint's main text mentions "crypt top colonocytes" or any of the seven markers by name (per the extracted context).

## Literature (ASTA)

### AQP8: direct support

1. **Fischer et al. 2001**, "Differential expression of Aquaporin 8 in human colonic epithelial cells and colorectal tumors", *BMC Physiology*. DOI 10.1186/1472-6793-1-1, PMC32180, PMID 11231887. Human. Conclusion:
   > "Since mRNA-in situ hybridization showed a positive signal for mRNA expression of AQP8 in the normal columnar surface epithelial cells and no signal from the cells in the crypt (Fig. 3), this indicates that the expression of AQP8 is a marker only of fully differentiated surface colonic epithelial cells."
2. **Mitrofanova et al. 2023**, "Bioengineered human colon organoids with in vivo-like complexity and function", *bioRxiv*. DOI 10.1101/2023.10.05.560991. Human organoids, compared with in vivo data. Section "Diversity of enteroendocrine cells and mature colonocytes in human mini-colons":
   > "Furthermore, we also distinguished a subpopulation of crypt-top colonocytes, marked by the expression of markers AQP8, MS4A12, SLC26A2, SLC26A3, CA1, and CA2 23,29 , commonly observed in mature late colonocytes in vivo"

   Their ref 23 is matched by ASTA to **Nyström et al. 2021**, "An intercrypt subpopulation of goblet cells is essential for colonic mucus barrier function", *Science*, DOI 10.1126/science.abb1590, PMID 33859001. ASTA matches ref 29 to a *Cell* 2020 paper on macrophages and fungal products (DOI 10.1016/j.cell.2020.08.048); this match looks doubtful and was not checked.
3. **Barkai et al. 2025**, "Transcriptomic profiling of shed cells enables spatial mapping of cellular turnover in human organs", *Mol Syst Biol*. DOI 10.1038/s44320-025-00154-w, PMC12673112, PMID 41039079. Human. Section "External datasets":
   > "Inter-crypt epithelial cells were defined as cells from the large intestine of control subjects that were annotated as epithelial cells (level 1 annotation) with expression of the inter-crypt markers AQP8 and GUCA2B above 1e-3"
4. **Kanke et al. 2022**, *CMGH*, DOI 10.1016/j.jcmgh.2022.02.005, PMC9046244, PMID 35158099 (full title below, under CEACAM7). Human. AQP8 falls in Crohn's disease mainly in CEACAM7+ colonocytes, one of their mature colonocyte clusters (Discussion):
   > "Particularly notable is the dramatic decrease in AQP8 only in CEACAM7þ colonocytes."

### CEACAM5: indirect support (rises with differentiation; not a crypt-top marker as such)

1. **Screaton et al. 1997**, "Carcinoembryonic Antigen, a Human Tumor Marker, Cooperates with Myc and Bcl-2 in Cellular Transformation", *J Cell Biol*. DOI 10.1083/jcb.137.4.939, PMC2139844, PMID 9151695. Human colon (second-hand). Section "Relevance In Vivo":
   > "CEA is expressed at low levels in the proliferative zone of the colonic crypt epithelium in normal adult colonocytes (Ahnen et al., 1987;Jothy et al., 1993). As colonocytes differentiate, losing division potential, they migrate up the sides of the crypt towards the lumen of the gut. During this process, CEA is upregulated on the luminal (apical) surface of these cells (Ahnen et al., 1987;Jothy et al., 1993)."

   CEA is the protein made by CEACAM5. The primary sources, as matched by ASTA, are **Ahnen et al. 1987**, "Differential expression of carcinoembryonic antigen and secretory component during colonic epithelial cell differentiation and in colonic carcinomas" (DOI 10.1016/0016-5085(87)90263-0; venue not given by ASTA), and **Jothy et al. 1993**, "Transcription of carcinoembryonic antigen in normal colon and colon carcinoma. In situ hybridization study and implication for a new in vivo functional model.", *Am J Pathol*, PMID 8317550 (no DOI in ASTA). Neither was read here.
2. **Ilantzis et al. 2002**, "Deregulated expression of the human tumor marker CEA and CEA family member CEACAM6 disrupts tissue architecture and blocks colonocyte differentiation.", *Neoplasia*. DOI 10.1038/SJ.NEO.7900201, PMID 11896570. Abstract:
   > "Evidence against this view includes the common observation of increased CEA/CEACAM6 expression as normal colonocytes differentiate in their migration up colonic crypt walls."
3. No single-cell paper in the ASTA index was found naming CEACAM5 as a marker of crypt-top or late colonocytes specifically. Two searches were run.

### FABP1: indirect support (surface-biased, but a general absorptive marker)

1. **Dum et al. 2022**, "FABP1 expression in human tumors: a tissue microarray study on 17,071 tumors", *Virchows Archiv*. DOI 10.1007/s00428-022-03394-5, PMC9734244, PMID 35951102. Human, immunostaining. Section "FABP1 in normal tissues":
   > "In the entire intestine, the staining was strongest in the surface epithelium and sometimes low or even inexistent in the crypt bases."
2. **Tarapcsák et al. 2025**, "Single-cell RNA sequencing in Hirschsprung's disease tissues reveals lack of neuronal differentiation in the aganglionic colon segment", *bioRxiv*. DOI 10.1101/2025.07.01.662516, PMC12236654, PMID 40631286. Human. Section on transcriptomic changes in stroma cells:
   > "FABP1 is a key marker gene of colonocytes, a specific intestinal epithelial cell type (26)"

   ASTA matches their ref 26 to **Elmentaite et al. 2021**, "Cells of the human intestinal tract mapped across space and time", *Nature*, DOI 10.1038/s41586-021-03852-1, PMID 34497389. The same paper also calls FABP1 "a marker gene of early enterocytes", citing a 2022 organoid paper (*BMC Research Notes*, DOI 10.1186/s13104-022-05925-4).
3. FABP1 marks colonocytes and small-intestine enterocytes in general. Nothing found ties it to the crypt-top stage beyond the surface-biased staining in Dum et al. Two searches were run.

### TFF1: contradicts (marks mature goblet cells at the crypt top, not colonocytes)

1. **Wang et al. 2019**, "Single-cell transcriptome analysis reveals differential nutrient absorption functions in human intestine", *J Exp Med*. DOI 10.1084/jem.20191130, PMC7041720, PMID 31753849. Human (TFF1 not seen in mouse). This is the paper VG cites in the authors' table. Section "Characterization of PLCs in the human large intestine":
   > "TFF1 is expressed in a subset of human goblet cells, but not in mouse intestinal cells (Fig. 5 G and Fig. S5, H and I). Moreover, TFF1 protein was found only in the villus of the ileum and in the top zone of crypts of the colon and rectum (Fig. 5 H), suggesting that these cells may represent mature goblet cells."

   The staining itself is in Fig. 5H, which ASTA does not index.
2. **Madsen et al. 2013**, "A Variant Form of the Human Deleted in Malignant Brain Tumor 1 (DMBT1) Gene Shows Increased Expression in Inflammatory Bowel Diseases and Interacts with Dimeric Trefoil Factor 3 (TFF3)", *PLoS ONE*. DOI 10.1371/journal.pone.0064441, PMC3654909, PMID 23691218. Human. Section "TFF Staining in Colon Epithelial Cells from Patients with Inflammatory Bowel Disease":
   > "TFF1-positive goblet cells were found in 13 out of 13 normal tissue sections … The TFF1 staining was seen as a gradient of staining intensity with no staining at the bottom of the crypts, increasing towards the lumen"

Both papers place TFF1 at the crypt top, but in goblet cells. Neither reports it in colonocytes. This matches VG's comment and our data: TFF1 is detected in 27% of this label against 90% of Mature Goblet Cells. Two searches were run (one by DOI lookup).

### SLC26A3: direct support

1. **Mitrofanova et al. 2023** (above) lists SLC26A3 among the markers of "crypt-top colonocytes" in human mini-colons, next to AQP8.
2. **Schweinfest et al. 2006**, "slc26a3 (dra)-deficient Mice Display Chloride-losing Diarrhea, Enhanced Colonic Proliferation, and Distinct Up-regulation of Ion Transporters in the Colon", *J Biol Chem*. DOI 10.1074/jbc.M607527200, PMID 17001077. Mouse, immunostaining. Results:
   > "In wild-type normal mice, slc26a3 expression was localized to the apical membrane of the upper crypt columnar epithelium (Fig. 5). … This localization is similar to that observed for human DRA in normal colon tissue (33,36)."

   The human references (33, 36) were not matched by ASTA and were not checked.
3. **Dalerba et al. 2011**, "Single-cell dissection of transcriptional heterogeneity in human colon tumors", *Nat Biotechnol*. DOI 10.1038/nbt.2038, PMC3237928, PMID 22081019. Human, single-cell qPCR on sorted cells. Section "SINCE-PCR analysis of human normal colon epithelium":
   > "CA1 + /SLC26A3 + and GUCA2B + cells were preferentially observed in the EpCAM + / CD44 neg /CD66a high population (P11 orange sort gate)"

   In the same passage that gate is defined as the "top-of-the-crypt" epithelial cells. This text sits in a figure-legend-like passage; the figure itself is not indexed.

### CEACAM7: direct support (as a mature colonocyte marker)

1. **Kanke et al. 2022**, "Single-Cell Analysis Reveals Unexpected Cellular Changes and Transposon Expression Signatures in the Colonic Epithelium of Treatment-Naïve Adult Crohn's Disease Patients", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2022.02.005, PMC9046244, PMID 35158099. Human scRNA-seq. Discussion:
   > "Each of the major clusters that express mature colonocyte markers, CEACAM7þ cells, CA1þ late colonocytes, and SPIBþ cells, express a unique set of genes."

   The bioRxiv version (DOI 10.1101/2021.01.13.426602) adds that they scored cells on a crypt axis and that "Colonic epithelial cells from the crypt-bottom to the crypt-top represent a gradient of maturation". It also lists AQP8, GUCA2A and GUCA2B among genes falling in CD in CEACAM7+ colonocytes, so these genes are expressed in that cluster.
2. **Mitrofanova et al. 2023** (above), same section:
   > "We also characterized the colonocytes in human mini-colons using the expression of typical in vivo colonocyte markers such as CEACAM7 and GUCA2A 23,29 ."

   This names CEACAM7 as a colonocyte marker in general, not a crypt-top marker.

CEACAM7 was found in the same two searches as AQP8 and CEACAM5.

### GUCA2A: direct support (colonocytes and surface epithelium; also goblet and Paneth cells)

1. **Brenna et al. 2016**, "Cellular localization of guanylin and uroguanylin mRNAs in human and rat duodenal and colonic mucosa", *Cell Tissue Res*. DOI 10.1007/s00441-016-2393-y, PMC4943973, PMID 27044258. Human and rat, in situ hybridization. Abstract:
   > "GUCA2A/Guca2a expression was localized to goblet cells and colonocytes in human and rat colon. In human duodenum, GUCA2A was expressed in Paneth cells and was scarce in villous epithelial cells."
2. **Dye et al. 2019**, "Characterisation of proguanylin expressing cells in the intestine – evidence for constitutive luminal secretion", *Sci Rep*. DOI 10.1038/s41598-019-52049-0, PMC6821700, PMID 31666564. Mouse reporter. Discussion:
   > "In the remainder of the gut, these cell types were also fluorescent, but we additionally observed expression in \"mature\" enterocytes at the small intestinal villus tips and the colonic surface epithelium."
3. **Ikpa et al. 2016**, "Guanylin and uroguanylin are produced by mouse intestinal epithelial cells of columnar and secretory lineage", *Histochem Cell Biol*. DOI 10.1007/s00418-016-1453-4, PMC5037145, PMID 27246004. Mouse, in situ. Results:
   > "In colon, Guca2a transcript was found along the entire crypt-surface axis, but appeared to be most abundantly expressed by cells lining the lateral sides of the crypts and the surface."

GUCA2A favours the colonic surface, but it is also made by goblet cells (and Paneth cells in the small intestine). One search was run.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| CEACAM5 | 28 | 8 | 96.7 | 3/27 | Foveolar Cells 100%; BEST4 Colonocytes 98%; ≥50% in 12 of 27 labels |
| FABP1 | 59 | 22 | 98.5 | 5/27 | Mid Villus Enterocytes 100%; Villus Tip Enterocytes 99%; Lower Villus Enterocytes 99%; ≥50% in 22 of 27 labels |
| AQP8 | 1 | 5 | 85.8 | 1/27 | BEST4 Colonocytes 16% |
| TFF1 | not in top 200 | not in top 200 | 26.8 | 10/27 | Foveolar Cells 97%; Mature Goblet Cells 90%; Brunners Gland Cells 72% (+6 more) |
| SLC26A3 | 14 | 2 | 96.3 | 1/27 | Villus Tip Enterocytes 86%; Mid Villus Enterocytes 84%; EEC S 79% |
| CEACAM7 | 2 | 1 | 93.2 | 1/27 | BEST4 Colonocytes 64% |
| GUCA2A | 33 | 19 | 92.5 | 3/27 | Villus Tip Enterocytes 94%; Paneth Cells 94% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| AQP8 | listed; reviewers call it the marker of "most differentiated/top-crypt" and "surface" colonocytes | direct: Fischer 2001 (human ISH, surface only); Mitrofanova 2023; Barkai 2025 | rank 1 (logFC), 5 (score) | 86%, 1st; next 16% | strong, specific; the best marker for this label |
| CEACAM7 | listed | direct as a mature colonocyte marker: Kanke 2022; Mitrofanova 2023 | rank 2, 1 | 93%, 1st; BEST4 Colonocytes 64% | supported; good second marker |
| SLC26A3 | listed | direct: Mitrofanova 2023 (crypt-top); Schweinfest 2006 (mouse upper crypt); Dalerba 2011 (human crypt-top sort) | rank 14, 2 | 96%, 1st; villus enterocytes 84-86% | supported; specific within colon, not vs small-intestine enterocytes |
| GUCA2A | listed | direct: Brenna 2016 (colonocytes and goblet cells); Dye 2019 and Ikpa 2016 (mouse, surface-biased) | rank 33, 19 | 93%, 3rd; Villus Tip Enterocytes and Paneth Cells 94% | supported as surface marker; not specific |
| CEACAM5 | listed | indirect: Screaton 1997 citing Ahnen 1987 and Jothy 1993 (CEA rises up the crypt) | rank 28, 8 | 97%, 3rd; ≥50% in 12 labels | plausible maturation marker; not specific |
| FABP1 | listed | indirect: Dum 2022 (strongest in surface epithelium); Tarapcsák 2025 (general colonocyte marker) | rank 59, 22 | 99%, 5th; ≥50% in 22 labels | general absorptive marker; weak for this label |
| TFF1 | listed; VG says it marks maturation and mature goblet cells | contradicts for colonocytes: Wang 2019 (the paper VG cites) and Madsen 2013 place TFF1 in crypt-top goblet cells | not in top 200 | 27%, 10th; Mature Goblet Cells 90% | not a colonocyte marker; consider removing |

- AQP8, CEACAM7 and SLC26A3 carry this label. All three are top-ranked in our DE and most detected in this label.
- CEACAM5, FABP1 and GUCA2A are mature absorptive markers in general. They rise toward the surface but do not pick out this label.
- TFF1 is the weak point. The literature, the authors' own reviewer comment, and our data all point to mature goblet cells. It could be dropped from CAP's marker genes, or kept with a note that it marks crypt-top position rather than colonocyte identity.
- The CL note in the authors' table says DUOX2 was "added", but DUOX2 is not in the marker list or on CAP. It was not checked here.
- The CAP mapping to CL:1000347 (colonocyte) is in line with the authors' note that late colonocytes are what that term means. No narrower CL term is named in the context file; this was not checked further.

## Gaps

- The human DRA (SLC26A3) papers cited by Schweinfest 2006 (their refs 33, 36) were not identified or read.
- Ahnen et al. 1987 and Jothy et al. 1993 (CEACAM5 along the crypt) were not read; ASTA gave no venue for Ahnen and no DOI for Jothy.
- Mitrofanova 2023 ref 29 was matched by ASTA to a paper that looks unrelated; the true source was not identified.
- The TFF1 claim in Wang 2019 rests on Fig. 5H, which ASTA does not index.
- DUOX2, named in the authors' CL note, was not searched or checked in our data.
- No search was run for CEACAM5 or FABP1 in a single-cell crypt-top or late colonocyte context beyond the two searches each.
