# Mature Goblet Cells: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Mature Goblet Cells", CAP label 951562, 17,419 cells
- **CAP term:** CL:0000160 *goblet cell*
- **Best term in CL v2026-11-13:** CL:0019031 *intestine goblet cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | MUC2, TFF3, SPINK4 |
| marker genes | CLCA1, TFF3, MUC2, SPINK4, REG4, ITLN1, FXYD3 |
| negative markers | none |
| synonyms | chalice cell |
| rationale | "Intestinal goblet cells which produce mucus. These are easily found in scRNA data with MUC2, TFF3, and REG4" |
| rationale DOIs | none |

The canonical markers, marker genes and rationale are identical to those on the "Goblet Cells" label. Nothing on CAP says what makes these goblet cells "mature".

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Goblet Cells › Mature goblet cells |
| `hgca_celltype_v0` | Secretory Goblet cells Mature |
| Markers | TFF1 |
| Negative markers | none given |
| CL term | CL:0019031 intestine goblet cell |
| approvals | none recorded |
| comment | "VG: I included this cluster although, maybe, we don't get to this level of resolution" |
| CL note | "CL term goblet cell refers to mature goblet cells" |

The parent "Goblet Cells" row lists "CLCA1, TFF3, MUC2, SPINK4, REG4, ITLN1, FXYD3", with three 👍. That is exactly the CAP marker list for this label. So CAP has copied the parent's markers, not this row's. The authors' only marker for this row, TFF1, is not on CAP.

The authors map this row to CL:0019031 *intestine goblet cell*; CAP uses the broader CL:0000160 *goblet cell*. The table cites no papers for any marker.

## HGCA preprint text

No sentence in the preprint's main text mentions "mature goblet cells" or links any of these markers to this label (the context file lists none).

## Literature (ASTA)

The question for this label is not "is this a goblet cell marker?" but "does it separate mature goblet cells from other goblet cells?". Each marker is judged on both.

### MUC2: direct support as a goblet marker; rises with maturation

1. **Serigado et al. 2022**, "Ulcerative Colitis: Novel Epithelial Insights Provided by Single Cell RNA Sequencing", *Frontiers in Medicine*. DOI 10.3389/fmed.2022.868508, PMC9068527, PMID 35530046. A review comparing two human colon scRNA-seq studies ("Broad" and "Oxford"). Section "Goblet Cells":
   > "GCs were sub-classified into immature or mature populations (Broad), or grouped into five transcriptionally distinct clusters (Oxford). … Both studies are concordant in that there is increasing expression of MUC2 and ZG16 along the crypt-surface differentiation axis, while TFF3, ITLN1, SPINK4, CLCA1, and WFDC2 expression is higher in immature GCs (Figure 2)."

   This is second-hand (a review). The primary data are in the cited studies' figures, which ASTA does not index. Human.
2. **Cuttitta et al. 2025**, "A scalable long-term in vitro model of human colonic epithelium with continuous barrier function", *bioRxiv*. DOI 10.1101/2025.09.24.677447, PMC12485924, PMID 41040326. Section "Time-series single nucleus RNA sequencing …":
   > "MUC2, a robust marker of goblet cells that encodes the primary secreted mucin (MUC2) from goblet cells in the colon, was not detected by snRNA-seq in LT epithelium goblet cell populations"

   The same section separates goblet stages with other genes: "A high percentage of immature goblet cells express TFF3, MUC5B and the crypt base marker IGFBP2 [45], while mature goblet cells express high MUC4, and low IGFBP2 and MUC5B." Human, organoid-derived.
3. **Kanke et al. 2022**, "Single-Cell Analysis Reveals Unexpected Cellular Changes and Transposon Expression Signatures in the Colonic Epithelium of Treatment-Naïve Adult Crohn's Disease Patients", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2022.02.005, PMC9046244, PMID 35158099. Section "Different Colonocyte Clusters Show Unique Changes in Gene Expression in CD":
   > "In mature goblet cells, classic gene markers of maturity and function, including MUC2, MUC4, and TFF1, are increased significantly in CD, whereas markers of immaturity, including KLF4, DLL1, and RETNLB, are reduced significantly in CD (Figure 4B)."

   Human colon scRNA-seq. This names MUC2 as a maturity marker.
4. **Uhlitz et al. 2020** (see TFF3 below), section "Cell type census in CRC versus normal colon":
   > "Further separate epithelial clusters were identified as immature and mature secretory goblet cells expressing MUC2 and TFF3"

   So MUC2 is on both stages in this human colon dataset.
5. **Owen et al. 2018** (see SPINK4 below) stained human colon and found "MUC2 staining was in cells toward the centre and top of the crypts, where terminally differentiated cells are found". This is the most direct support for MUC2 marking the later goblet stage. Human.

Verdict: MUC2 is a well-supported goblet cell marker (human). It rises toward the crypt surface, so it fits a mature goblet cell. But it is on both immature and mature goblet cells, so on its own it does not separate them.

### TFF3: direct support as a goblet marker; contradicts as a maturity marker

1. **Serigado et al. 2022** (above), section "Goblet Cells": "TFF3, ITLN1, SPINK4, CLCA1, and WFDC2 expression is higher in immature GCs". Review, human.
2. **Cuttitta et al. 2025** (above): "A high percentage of immature goblet cells express TFF3, MUC5B and the crypt base marker IGFBP2 [45], while mature goblet cells express high MUC4, and low IGFBP2 and MUC5B." Human organoid-derived epithelium.
3. **Uhlitz et al. 2020**, "Single cell analysis of colorectal cancer identifies mitogen-activated protein kinase as a key driver of tumor cell plasticity", *bioRxiv*. DOI 10.1101/2020.01.10.901579 (no PMID in ASTA). Section "Identification of tumor cells by somatic copy number aberrations":
   > "The goblet cell and enterocyte differentiation markers TFF3 and FABP1 stained preferentially cells in the lower and upper crypt of the normal colon, respectively."

   Human normal colon, staining.
4. **Wang et al. 2019** (see TFF1 below) notes that "TFF3 was found in mouse and human goblet cells".
5. **Asada et al. 2012**, "The Endoplasmic Reticulum Stress Transducer OASIS Is involved in the Terminal Differentiation of Goblet Cells in the Large Intestine", *J Biol Chem*. DOI 10.1074/jbc.M111.332593, PMID 22262831 (no PMCID in ASTA). Section "OASIS Was Highly Expressed in Immature Goblet Cells …":
   > "Interestingly, the expression of Trefoil factor 3 (Tff3), an early goblet cell marker, was significantly increased in Oasis Ϫ/Ϫ mice (Fig. 4A). Conversely, the mature goblet cell markers Muchin 2 (Muc2), Anterior gradient 2 (Agr2), and Resistin-like ␤ (Retnlb) were markedly decreased (Fig. 4B)."

   Mouse large intestine. This calls Tff3 an early marker and Muc2 a mature marker.

Verdict: TFF3 is a goblet cell marker in human and mouse. Three sources put it higher in immature or lower-crypt goblet cells. That runs against using it as a marker of mature goblet cells. It is also broad in this dataset (≥50% in 25 of 27 labels).

### SPINK4: direct support as a goblet marker; contradicts as a maturity marker

1. **Owen et al. 2018**, "Single cell RNA-seq reveals profound transcriptional similarity between Barrett's oesophagus and oesophageal submucosal glands", *Nat Commun*. DOI 10.1038/s41467-018-06796-9, PMC6189174, PMID 30323168. Results:
   > "ITLN1 and SPINK4 co-staining was consistently present near the crypt base, where undifferentiated cells occur, whereas MUC2 staining was in cells toward the centre and top of the crypts, where terminally differentiated cells are found (Fig. 4c). This suggests that ITLN1 and SPINK4 might mark an earlier stage of goblet cell differentiation than MUC2 in the intestine."

   Human colon, immunofluorescence on five samples.
2. **Anbazhagan et al. 2024**, "PTGER4 signaling regulates class IIa HDAC function and SPINK4 mRNA levels in rectal epithelial cells", *Cell Commun Signal*. DOI 10.1186/s12964-024-01879-1, PMC11472582, PMID 39396982. Section "SPINK4 expression is localized to a subset of goblet cells …":
   > "We stained ileo-cecal surgical tissue sections with antibodies for SPINK4, finding expression along the entire length of the crypt (Fig. 2 A). Co-staining for SPINK4 and MUCIN-2 in rectal biopsy tissue sections, we found co-expression of these signals in many of the goblet cells, but not all the MUCIN-2 positive cells were"

   (The snippet is cut off at a page break.) Human.
3. **Serigado et al. 2022** (above) lists SPINK4 among genes "higher in immature GCs". Review, human.

Verdict: SPINK4 is a goblet cell marker in human gut. Owen 2018 and Serigado 2022 both put it at the early, crypt-base stage. Anbazhagan 2024 finds it along the whole crypt but not in every MUC2+ cell. None supports SPINK4 as a mature goblet marker.

### CLCA1: direct support as a goblet marker; species conflict on maturity

1. **Erickson et al. 2015**, "The Goblet Cell Protein Clca1 (Alias mClca3 or Gob-5) Is Not Required for Intestinal Mucus Synthesis, Structure and Barrier Function in Naive or DSS-Challenged Mice", *PLoS ONE*. DOI 10.1371/journal.pone.0131991, PMC4498832, PMID 26162072. Results:
   > "Previous studies have identified the highest levels of murine Clca1 expression as being located in the intestinal tract where it is restricted to mucin producing goblet cells in the upper half of the colonic crypts and to villus goblet cells of the small intestine [10,13]."

   The same paragraph confirms "co-localization of Clca1 to Muc2 producing goblet cells". Mouse.
2. **Vornewald et al. 2023**, "Mmp17-deficient mice exhibit heightened goblet cell effector expression in the colon and increased resistance to chronic Trichuris muris infection", *Front Immunol* (ASTA lists the venue as bioRxiv). DOI 10.3389/fimmu.2023.1243528, PMC10587605, PMID 37869014. Discussion:
   > "CLCA1 is a marker for upper crypt goblet cells that are among the main mucus producers in the colon. The presence of CLCA1 towards the bottom of the crypt may indicate a more mature goblet cell state."

   Mouse. Their Results section (cecum) adds: "CLCA1 signal was mainly present in the upper crypt in WT animals, suggesting that CLCA1 is produced by mature goblet cells (7)."
3. **Serigado et al. 2022** (above) lists CLCA1 among genes "higher in immature GCs" in two human scRNA-seq studies. Review, human.
4. **Wang et al. 2022** (review; see TFF1 below), section "Goblet cells":
   > "mitotic goblet cells were identified by the co-expression of MKI67, UBE2C, ZG16, TFF3, and CLCA1 in the human colon (Huang et al., 2019)."

   Second-hand, human. CLCA1 and TFF3 are on dividing (so not terminally mature) goblet cells.

Verdict: CLCA1 is a goblet cell marker in human and mouse. In mouse it marks upper-crypt, more mature goblet cells. In human scRNA-seq, as summarised by Serigado 2022, it is higher in immature goblet cells. The evidence for CLCA1 as a mature marker is mouse-only and the human evidence points the other way.

### REG4: indirect support; points to crypt-base goblet cells, not mature ones

1. **Harnack et al. 2019**, "R-spondin 3 promotes stem cell recovery and epithelial regeneration in the colon", *Nat Commun*. DOI 10.1038/s41467-019-12349-5, PMC6761174, PMID 31554819. Section "Axin2 marks crypt base stem cells and secretory progenitors":
   > "These cells expressed less Ki67, but instead Atoh1, c-kit, and Reg4, known markers of crypt base goblet cells (Fig. 1f)."

   Mouse colon.
2. **Širvinskas et al. 2022**, "Single-cell atlas of the aging mouse colon", *iScience*. DOI 10.1016/j.isci.2022.104202, PMC9035718, PMID 35479413. Section "Changes in aging epithelial secretory cells":
   > "ProxCol had a lower number of Reg4-positive goblet cells than Cecum and DistCol, as reported previously (Sasaki et al., 2016)."

   The Discussion calls these "Deep Secretory Cell Reg4". Mouse.
3. No human paper in the ASTA index was found naming REG4 as a goblet cell marker, mature or not. Two searches were run. REG4 is in the CAP rationale ("easily found in scRNA data with MUC2, TFF3, and REG4") without a citation.

Verdict: REG4 marks a crypt-base (deep secretory) goblet subset in mouse. That is the opposite end of the crypt from mature goblet cells. In this dataset it is also high in Foveolar Cells (92%) and enterochromaffin cells (87%).

### ITLN1: direct support as a human goblet marker; contradicts as a maturity marker

1. **Wang et al. 2019**, "Single-cell transcriptome analysis reveals differential nutrient absorption functions in human intestine", *J Exp Med*. DOI 10.1084/jem.20191130, PMC7041720, PMID 31753849. Section "Characterization of PLCs in the human large intestine":
   > "ITLN1 (interectin-1/omentin-1), which binds to microbial glycans and is involved in innate immunity (Wesener et al., 2017), was specifically expressed in all goblet cells of the ileum, colon, and rectum (Fig. 5, E and F; and Fig. S5 F). Immunofluorescence analysis revealed that ITLN1 + cells were costained with MUC2 and distributed along the villus in the ileum and crypts in the colon and rectum (Fig. 5 F), suggesting that ITLN1 is a potential new marker of human goblet cells. However, unexpectedly, Itln1 was only found in mouse PCs"

   Human.
2. **Nonnecke et al. 2021**, "Human intelectin-1 (ITLN1) genetic variation and intestinal expression", *Sci Rep*. DOI 10.1038/s41598-021-92198-9, PMC8213764, PMID 34145348. Section "Intestinal intelectin-1 expression …":
   > "Together, our results demonstrate that human ITLN1 is expressed in goblet cells, both in the ileum and colon."

   Human, protein staining.
3. **Owen et al. 2018** (above) found ITLN1 with SPINK4 "near the crypt base", marking "an earlier stage of goblet cell differentiation than MUC2". **Serigado et al. 2022** (above) lists ITLN1 as "higher in immature GCs". Human.

Verdict: ITLN1 is a strong human goblet cell marker (not mouse; mouse Itln1 is in Paneth cells). Two human sources place it in early or immature goblet cells. It fits this dataset: ITLN1 is higher in Goblet Cells (89%) than in Mature Goblet Cells (65%), and ranks only 189 by logFC here.

### FXYD3: direct support as a goblet-expressed gene (mouse); nothing on maturity

1. **Yang et al. 2025**, "Goblet cell-expressed microprotein FXYD3 determines gut homeostasis by maintaining mucus barrier integrity.", *Cell Reports*. DOI 10.1016/j.celrep.2025.116502, PMID 41187059 (no PMCID in ASTA). Abstract:
   > "This study identifies a function for the microprotein FXYD domain-containing transport regulator 3 (FXYD3) in goblet cells in regulating mucus layer formation to maintain intestinal homeostasis. Deficiency of FXYD3 in mouse intestinal epithelial cells results in a damaged mucus barrier"

   Mouse, with a human ulcerative colitis cohort. ASTA returned only the title and abstract, so where FXYD3 sits along the crypt was not checked.
2. No paper was found linking FXYD3 to goblet cell maturity. One search was run.

Verdict: FXYD3 has a goblet cell role in mouse. But in this dataset it is detected in ≥50% of 26 of 27 labels and is not in the top 200 by logFC. It does not separate goblet cells from other epithelium, let alone mature from other goblet cells.

### TFF1 (the authors' marker, not on CAP): direct support as a mature goblet marker

TFF1 is not in `markers_to_check`, but it is the only marker the authors give for this row, so one search was run.

1. **Wang et al. 2019** (above), section "Characterization of PLCs in the human large intestine":
   > "TFF1 is expressed in a subset of human goblet cells, but not in mouse intestinal cells (Fig. 5 G and Fig. S5, H and I). Moreover, TFF1 protein was found only in the villus of the ileum and in the top zone of crypts of the colon and rectum (Fig. 5 H), suggesting that these cells may represent mature goblet cells."

   Human, protein staining. Restated in the review **Wang et al. 2022**, "Intestinal cellular heterogeneity and disease development revealed by single-cell technology", *Cell Regeneration*, DOI 10.1186/s13619-022-00127-6, PMC9433512, PMID 36045190: "Mature TFF1 + goblet cells are found only in the villus of the human ileum and in the top zone of crypts of the human colon and rectum".
2. **Ma et al. 2023**, "Dissecting the effect of ileal faecal diversion on the intestine using single‐cell sequencing", *Clin Transl Med*. DOI 10.1002/ctm2.1321, PMC10318127, PMID 37400975. Section "Ileal faecal diversion impairs the differentiation and maturation of goblet cells …":
   > "Goblet cells3 were the most differentiated goblet cells with a high expression of MXD1, a high crypt-villus axis score and enriched Fas signalling pathway (Figures 2D and 4D,E), which was similar to the inter-crypt goblet cells found by Nyström et al."

   Human ileum. The same section lists "MUC2, ZG16 and TFF1" among mucus genes in goblet cells.
3. **Kanke et al. 2022** (above) names TFF1, with MUC2 and MUC4, among "classic gene markers of maturity and function" in mature goblet cells. Human colon. The Nyström paper is **Nyström et al. 2021**, "An intercrypt subpopulation of goblet cells is essential for colonic mucus barrier function", *Science*, DOI 10.1126/science.abb1590, PMC8542866, PMID 33859001 (mouse; its text was not searched).

Verdict: TFF1 is the best-supported marker for mature, crypt-top goblet cells in human colon of all the genes here. It is human-specific. Other candidates from the same searches are ZG16 (rises with MUC2 along the crypt axis, Serigado 2022), MUC4 (Cuttitta 2025) and MXD1 (Ma 2023). None of these is on CAP. Their detection in this dataset has not been measured.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| MUC2 | 3 | 23 | 80.5 | 2/27 | Foveolar Cells 97% |
| TFF3 | 7 | 5 | 99.9 | 1/27 | Secretory Progenitors 99%; Paneth Cells 99%; Goblet Cells 98%; ≥50% in 25 of 27 labels |
| SPINK4 | 6 | 8 | 96.1 | 1/27 | Secretory Progenitors 93%; Goblet Cells 91% |
| CLCA1 | 2 | 6 | 97.4 | 1/27 | Goblet Cells 93%; Secretory Progenitors 80% |
| REG4 | 5 | 4 | 95.6 | 1/27 | Foveolar Cells 92%; EEC Enterochromaffin (EC) 87%; EEC N 83% |
| ITLN1 | 189 | 123 | 65.0 | 3/27 | Goblet Cells 89%; Secretory Progenitors 79% |
| FXYD3 | not in top 200 | 65 | 95.9 | 7/27 | Foveolar Cells 98%; Brunners Gland Cells 98%; EEC N 97% (+3 more); ≥50% in 26 of 27 labels |

TFF1, the authors' marker, was not measured.

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| MUC2 | parent row only | direct goblet marker; rises toward crypt top and called a maturity marker (Owen 2018; Serigado 2022; Kanke 2022; Asada 2012, mouse); also on immature goblet cells (Uhlitz 2020) | rank 3 (logFC) | 81%, 2nd; Foveolar 97% | goblet marker that fits maturity, but also on immature goblet cells |
| TFF3 | parent row only | direct goblet marker; early / lower-crypt (Serigado 2022; Cuttitta 2025; Uhlitz 2020; Asada 2012, mouse) | rank 7 | 100%, 1st; ≥50% in 25 of 27 labels | contradicts as a maturity marker; broad |
| SPINK4 | parent row only | direct goblet marker; crypt-base / early (Owen 2018; Serigado 2022) | rank 6 | 96%, 1st; Secretory Progenitors 93% | contradicts as a maturity marker |
| CLCA1 | parent row only | direct goblet marker; upper crypt in mouse (Erickson 2015; Vornewald 2023), immature or mitotic in human (Serigado 2022; Wang 2022) | rank 2 | 97%, 1st; Goblet Cells 93% | species conflict; not a clear maturity marker in human |
| REG4 | parent row only | indirect: crypt-base goblet subset, mouse (Harnack 2019; Širvinskas 2022); no human source found | rank 5 | 96%, 1st; Foveolar 92%, EC 87% | points away from maturity; not goblet-specific here |
| ITLN1 | parent row only | direct human goblet marker (Wang 2019; Nonnecke 2021); early stage (Owen 2018; Serigado 2022) | rank 189 | 65%, 3rd; Goblet Cells 89% | contradicts as a maturity marker; higher in Goblet Cells |
| FXYD3 | parent row only | direct goblet role, mouse (Yang 2025); nothing on maturity | not in top 200 | 96%, 7th; ≥50% in 26 of 27 labels | goblet-expressed but not specific; no maturity evidence |
| TFF1 (not on CAP) | **listed for this row** | direct: crypt-top mature goblet cells, human (Wang 2019; Kanke 2022) | not measured | not measured | best-supported mature goblet marker; should be checked |

- **Duplication.** The CAP markers and rationale for this label are copied from the parent "Goblet Cells" row. They describe goblet cells in general. Nothing on CAP says what makes these cells mature.
- **The markers point the wrong way.** Of the seven CAP markers, four (TFF3, SPINK4, ITLN1, and in human CLCA1) are reported as higher in immature or crypt-base goblet cells. REG4 marks a crypt-base goblet subset in mouse. Only MUC2 rises toward the crypt top, and it is on both stages.
- **The authors' own marker is missing.** The authors list only TFF1 for this row. Wang et al. 2019 places TFF1+ goblet cells at the crypt top in human colon and rectum and calls them mature. Kanke et al. 2022 lists TFF1 among "classic gene markers of maturity". TFF1 could replace the copied list on CAP, after its expression here is checked.
- **This dataset agrees in part.** ITLN1 is higher in Goblet Cells than in this label, as expected if Goblet Cells are less mature. CLCA1, SPINK4 and TFF3 are slightly higher here, which does not fit the human literature.
- **CL term.** CAP uses CL:0000160 *goblet cell*; the authors map the row to CL:0019031 *intestine goblet cell* and note that "CL term goblet cell refers to mature goblet cells". This report did not check the mapping (step 2).
- The authors' own comment ("maybe, we don't get to this level of resolution") suggests the split from Goblet Cells may not be robust.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019031 *intestine goblet cell*
- **Parents:** CL:0000160 *goblet cell*; CL:0002563 *intestinal epithelial cell*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:0000160 *goblet cell* is not gut-specific. CL:0019031 is not new; the release adds no immature or mature goblet terms, so this label and Goblet Cells map to the same term.
- **Definition:** "Goblet cells reside throughout the length of the small and large intestine and are responsible for the production and maintenance of the protective mucus blanket by synthesizing and secreting high-molecular-weight glycoproteins known as mucins. Human intestinal goblet cells secrete the MUC2 mucin, as well as a number of typical mucus components: CLCA1, FCGBP, AGR2, ZG16, and TFF3."
- **Genes named in the definition:** MUC2, CLCA1, FCGBP, AGR2, ZG16 and TFF3. This report found MUC2 and CLCA1 supported as goblet markers, and TFF3 contradicted as a maturity marker. FCGBP, AGR2 and ZG16 were not checked.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** MUC2, CLCA1
- **indirect:** REG4, FXYD3
- **contradicts:** TFF3, SPINK4, ITLN1

## Gaps

- TFF1, ZG16, MUC4 and MXD1 detection in this label and in Goblet Cells has not been measured.
- The primary scRNA-seq data behind Serigado 2022 (the "Broad" and "Oxford" studies) are in figures, which ASTA does not index. The immature-vs-mature claims for TFF3, ITLN1, SPINK4 and CLCA1 rest on the review's reading of those figures.
- No human source was found for REG4 in goblet cells.
- Yang et al. 2025 (FXYD3) was seen as abstract only.
- Nyström et al. 2021 (intercrypt goblet cells) was not searched; it may name mature goblet markers.
- CL mapping checked in OLS4 (2026-11-17): CL:0019031 *intestine goblet cell* is a subclass of CL:0000160 *goblet cell*, so the authors' term is the more specific correct one. See `cl_term_check.md`.
