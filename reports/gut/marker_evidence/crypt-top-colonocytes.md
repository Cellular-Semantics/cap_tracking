# Crypt Top Colonocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Crypt Top Colonocytes", CAP label 951559, 18,075 cells
- **CAP term:** CL:1000347 *colonocyte*. In CL v2026-11-13 this id is renamed *crypt top colonocyte*.
- **Best term in CL v2026-11-13:** CL:1000347 *crypt top colonocyte*. See [below](#best-term-in-cl-v2026-11-13).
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
| CL term | CL:1000347, given in the table as "enterocyte of colon"; anatomy UBERON:0000397 colonic epithelium |
| comment | "VG: TFF1 seems more like a marker of maduration, works well as well to identify mature goblet cells. Shown nicely in this paper by IF doi: 10.1084/jem.20191130." |
| CL note | "Decided late colonocytes are what the CL term colonocyte is refering to in the ontology. added DUOX2" |

On the parent "Colonocytes" row, VG writes: "a possibility could be using AQP8+ as marker of the most differentiated/top-crypt colonocyte." JRT adds: "AQP8 is a marker of surface colonocytes".

The CAP markers match this table exactly. The CL note says DUOX2 was added, but DUOX2 is not in the table's marker list or on CAP. The only paper cited is the one in VG's TFF1 comment (DOI 10.1084/jem.20191130). It is Wang et al. 2019; see TFF1 below.

## HGCA preprint text

The preprint's main text never mentions "crypt top colonocytes" or any of the seven markers by name.

## Literature (ASTA)

### AQP8: direct support

1. **Fischer et al. 2001**, "Differential expression of Aquaporin 8 in human colonic epithelial cells and colorectal tumors", *BMC Physiology*. DOI 10.1186/1472-6793-1-1, PMC32180, PMID 11231887. Conclusion:
   > "Since mRNA-in situ hybridization showed a positive signal for mRNA expression of AQP8 in the normal columnar surface epithelial cells and no signal from the cells in the crypt (Fig. 3), this indicates that the expression of AQP8 is a marker only of fully differentiated surface colonic epithelial cells."

   Human. The in situ data are in Fig. 3; ASTA does not index figure legends.
2. **Mitrofanova et al. 2023**, "Bioengineered human colon organoids with in vivo-like complexity and function", *bioRxiv*. DOI 10.1101/2023.10.05.560991. Section "Diversity of enteroendocrine cells and mature colonocytes in human mini-colons":
   > "we also distinguished a subpopulation of crypt-top colonocytes, marked by the expression of markers AQP8, MS4A12, SLC26A2, SLC26A3, CA1, and CA2 23,29 , commonly observed in mature late colonocytes in vivo"

   Human organoids, a preprint. ASTA links ref 23 to Nyström et al. 2021, "An intercrypt subpopulation of goblet cells is essential for colonic mucus barrier function", *Science*, DOI 10.1126/science.abb1590, PMID 33859001. ASTA links ref 29 to a *Cell* 2020 macrophage paper (DOI 10.1016/j.cell.2020.08.048), which looks like a mismatch; I did not check it.
3. **Barkai et al. 2025**, "Transcriptomic profiling of shed cells enables spatial mapping of cellular turnover in human organs", *Mol Syst Biol*. DOI 10.1038/s44320-025-00154-w, PMC12673112, PMID 41039079. Section "External datasets":
   > "Inter-crypt epithelial cells were defined as cells from the large intestine of control subjects that were annotated as epithelial cells (level 1 annotation) with expression of the inter-crypt markers AQP8 and GUCA2B above 1e-3"

   Human. This is a method choice, not a finding, but it shows AQP8 in use as a surface (inter-crypt) colonocyte marker.

### CEACAM5: indirect support (location fits; not specific)

1. **Liu et al. 2025**, "The Icarian flight of antibody-drug conjugates: target selection amidst complexity and tackling adverse impacts", *Protein & Cell*. DOI 10.1093/procel/pwaf002, PMC12275097, PMID 39813112. Section "CEACAM5":
   > "CEACAM5 is predominantly localized within the columnar and goblet cells of the colon, especially in the upper third of the crypts and the luminal surface (Han et al., 2020)."

   A review. It cites Han et al. 2020, "The old CEACAMs find their new role in tumor immunotherapy", *Investigational New Drugs*, DOI 10.1007/s10637-020-00955-w, PMID 32488569, which is itself a review. Not checked at source.
2. **Rizeq et al. 2018**, "Towards understanding the mechanisms of actions of carcinoembryonic antigen‐related cell adhesion molecule 6 in cancer progression", *Cancer Science*. DOI 10.1111/cas.13437, PMC5765285, PMID 29110374. Section "Functions of CEA/CEACAM6":
   > "Carcinoembryonic antigen is expressed on the apical surface of columnar epithelial cells and mucus-secreting goblet cells of the human gastrointestinal tract, mainly in the upper one-third of the colonic crypts."

   Human; a review, primary source not traced.

Both reviews place CEACAM5 at the upper crypt and surface, but in both absorptive and goblet cells. No single-cell paper found naming CEACAM5 as a crypt-top colonocyte marker. Two searches were run.

### FABP1: direct support for surface location (not specific)

1. **Lawrie et al. 2004**, "Liver fatty acid binding protein expression in colorectal neoplasia", *Br J Cancer*. DOI 10.1038/sj.bjc.6601828, PMC2409459, PMID 15138477. Section "Normal colon":
   > "There was strong immunostaining of the surface epithelial cells of normal colon. Immunoreactivity for L-FABP extended down the upper half of the crypt epithelial cells while there was no staining of the basal crypt epithelial cells."

   Human, protein.
2. **Wice and Gordon 1992**, "A strategy for isolation of cDNAs encoding proteins affecting human intestinal epithelial cell growth and differentiation: characterization of a novel gut-specific N-myristoylated annexin", *J Cell Biol*. DOI 10.1083/jcb.116.2.405, PMC2289284, PMID 1530946:
   > "colonic expressionof L-FABP mRNA which first becomes detectable in mid-crypt-associated epithelial cells and is expressed at high levels as cells differentiate during their migration to the surface epithelial cuff (data not shown)."

   Human; the data are "not shown".
3. Tarapcsák et al. 2025 (*bioRxiv*, DOI 10.1101/2025.07.01.662516) call FABP1 "a key marker gene of colonocytes", citing Elmentaite et al. 2021 (*Nature*, DOI 10.1038/s41586-021-03852-1). The same paper calls it "a marker gene of early enterocytes". Indirect.

4. **Uhlitz et al. 2020**, "Single cell analysis of colorectal cancer identifies mitogen-activated protein kinase as a key driver of tumor cell plasticity", *bioRxiv*. DOI 10.1101/2020.01.10.901579. Section "Identification of tumor cells by somatic copy number aberrations":
   > "The goblet cell and enterocyte differentiation markers TFF3 and FABP1 stained preferentially cells in the lower and upper crypt of the normal colon, respectively."

   Human, a preprint.

FABP1 rises toward the surface, but it is also a small-intestine enterocyte gene (see the DE table).

### CEACAM7: direct support (single-cell, human)

1. **Kanke et al. 2022**, "Single-Cell Analysis Reveals Unexpected Cellular Changes and Transposon Expression Signatures in the Colonic Epithelium of Treatment-Naïve Adult Crohn's Disease Patients", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2022.02.005, PMC9046244, PMID 35158099. Discussion:
   > "Each of the major clusters that express mature colonocyte markers, CEACAM7þ cells, CA1þ late colonocytes, and SPIBþ cells, express a unique set of genes."

   The same Discussion adds: "Particularly notable is the dramatic decrease in AQP8 only in CEACAM7þ colonocytes." Human scRNA-seq. Kanke et al. name a "CEACAM7+" colonocyte cluster distinct from "CA1+ late colonocytes". Their preprint (*bioRxiv* 2021, DOI 10.1101/2021.01.13.426602) says a crypt-axis score was computed per cluster, but where CEACAM7+ cells fall on it is in Figure 1E, which ASTA does not index.
2. **Bian et al. 2019**, "Four targeted genes for predicting the prognosis of colorectal cancer: A bioinformatics analysis case", *Oncology Letters*. DOI 10.3892/ol.2019.10866, PMC6781647, PMID 31612015. Discussion:
   > "CEACAM7, also termed CGM2, is a member of the carcinoembryonic antigen family and is expressed on highly differentiated colorectal epithelial cells and within ducts of pancreas epithelial cells (28)."

   Ref 28 is **Schölzel et al. 2000**, "Carcinoembryonic antigen family members CEACAM6 and CEACAM7 are differentially expressed in normal tissues and oppositely deregulated in hyperplastic colorectal polyps and early adenomas", *Am J Pathol*, DOI 10.1016/S0002-9440(10)64764-5, PMID 10666389. ASTA holds no abstract or text for it, so this is not checked at source. Human.
3. Mitrofanova et al. 2023 (above) list CEACAM7 and GUCA2A as "typical in vivo colonocyte markers", not as crypt-top-specific ones.

### SLC26A3: direct support (mouse protein; human sorted cells)

1. **Schweinfest et al. 2006**, "slc26a3 (dra)-deficient Mice Display Chloride-losing Diarrhea, Enhanced Colonic Proliferation, and Distinct Up-regulation of Ion Transporters in the Colon", *J Biol Chem*. DOI 10.1074/jbc.M607527200, PMID 17001077. Results:
   > "In wild-type normal mice, slc26a3 expression was localized to the apical membrane of the upper crypt columnar epithelium (Fig. 5). slc26a3 expression was completely absent in KO mice (Fig. 5). Occasionally, dra expression was detected in a few cells descending into the crypt (data not shown). This localization is similar to that observed for human DRA in normal colon tissue (33,36)."

   Mouse. The human refs 33 and 36 were not resolved by ASTA.
2. **Dalerba et al. 2011**, "Single-cell dissection of transcriptional heterogeneity in human colon tumors", *Nat Biotechnol*. DOI 10.1038/nbt.2038, PMC3237928, PMID 22081019. Section "SINCE-PCR analysis of human normal colon epithelium":
   > "CA1 + /SLC26A3 + and GUCA2B + cells were preferentially observed in the EpCAM + / CD44 neg /CD66a high population (P11 orange sort gate)"

   The same text defines that gate as "top-of-the-crypt" cells. Human, single-cell qPCR.
3. Mitrofanova et al. 2023 (above) list SLC26A3 among crypt-top colonocyte markers in human organoids.

### TFF1: indirect, and points to goblet cells rather than colonocytes

1. **Wang et al. 2019**, "Single-cell transcriptome analysis reveals differential nutrient absorption functions in human intestine", *J Exp Med*. DOI 10.1084/jem.20191130, PMC7041720, PMID 31753849. Section "Characterization of PLCs in the human large intestine":
   > "TFF1 is expressed in a subset of human goblet cells, but not in mouse intestinal cells (Fig. 5 G and Fig. S5, H and I). Moreover, TFF1 protein was found only in the villus of the ileum and in the top zone of crypts of the colon and rectum (Fig. 5 H), suggesting that these cells may represent mature goblet cells."

   Human. This is the paper VG cites in Supplemental Table 2 for TFF1. It places TFF1 at the crypt top, but in goblet cells. It does not say colonocytes express TFF1. The immunofluorescence is in Fig. 5H; ASTA does not index figure legends.
2. The review by Wang et al. 2022, "Intestinal cellular heterogeneity and disease development revealed by single-cell technology", *Cell Regeneration*, DOI 10.1186/s13619-022-00127-6, PMID 36045190, repeats this: "Mature TFF1 + goblet cells are found only in the villus of the human ileum and in the top zone of crypts of the human colon and rectum".

No paper was found naming TFF1 as a colonocyte marker. Two searches were run.

### GUCA2A: direct, but shared with goblet and Paneth cells

1. **Brenna et al. 2016**, "Cellular localization of guanylin and uroguanylin mRNAs in human and rat duodenal and colonic mucosa", *Cell Tissue Res*. DOI 10.1007/s00441-016-2393-y, PMC4943973, PMID 27044258. Abstract:
   > "GUCA2A/Guca2a expression was localized to goblet cells and colonocytes in human and rat colon. In human duodenum, GUCA2A was expressed in Paneth cells and was scarce in villous epithelial cells."

   Human and rat, in situ hybridisation. It does not say where along the crypt.
2. **Ikpa et al. 2016**, "Guanylin and uroguanylin are produced by mouse intestinal epithelial cells of columnar and secretory lineage", *Histochem Cell Biol*. DOI 10.1007/s00418-016-1453-4, PMC5037145, PMID 27246004. Results:
   > "In colon, Guca2a transcript was found along the entire crypt-surface axis, but appeared to be most abundantly expressed by cells lining the lateral sides of the crypts and the surface. Strong expression was also found in cell clusters at the base of the crypts (Fig. 4d)."

   Mouse.
3. **Dye et al. 2019**, "Characterisation of proguanylin expressing cells in the intestine – evidence for constitutive luminal secretion", *Sci Rep*. DOI 10.1038/s41598-019-52049-0, PMC6821700, PMID 31666564. Discussion:
   > "we additionally observed expression in "mature" enterocytes at the small intestinal villus tips and the colonic surface epithelium."

   Mouse reporter.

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
| AQP8 (canonical) | listed; reviewers call it the marker of surface / top-crypt colonocytes | direct, human: surface-only mRNA (Fischer 2001); crypt-top marker (Mitrofanova 2023) | rank 1 (logFC) | 86%, 1st; next 16% | strong, specific; the defining marker |
| CEACAM5 (canonical) | listed | indirect, human reviews: upper crypt and surface, in columnar and goblet cells | rank 28 (logFC) | 97%, 3rd; ≥50% in 12 labels | right location, but not specific |
| FABP1 (canonical) | listed | direct, human: surface and upper crypt (Lawrie 2004; Wice and Gordon 1992; Uhlitz 2020) | rank 59 (logFC) | 99%, 5th; ≥50% in 22 labels | right location, not specific; also a small-intestine enterocyte gene |
| TFF1 | listed; VG calls it a maturation marker that also marks mature goblet cells | indirect: crypt-top goblet cells, human (Wang 2019, VG's own citation) | not in top 200 | 27%, 10th; Mature Goblet Cells 90% | weak; likely belongs to mature goblet cells, not this label |
| SLC26A3 | listed | direct: upper crypt, mouse (Schweinfest 2006); top-of-crypt sorted cells, human (Dalerba 2011) | rank 14 (logFC), 2 (score) | 96%, 1st; villus tip enterocytes 86% | good marker within colon |
| CEACAM7 | listed | direct, human: mature colonocyte cluster (Kanke 2022); differentiated colon epithelium (Schölzel 2000, via Bian 2019) | rank 2 (logFC), 1 (score) | 93%, 1st; BEST4 Colonocytes 64% | good marker |
| GUCA2A | listed | direct: colonocytes and goblet cells, human (Brenna 2016); surface-enriched, mouse (Ikpa 2016; Dye 2019) | rank 33 (logFC) | 93%, 3rd; villus tip enterocytes and Paneth cells 94% | right location, not specific |

- AQP8, CEACAM7 and SLC26A3 carry the label. They rank highest in this dataset's DE and have direct literature support.
- Two of the three canonical markers, CEACAM5 and FABP1, are broad absorptive-cell genes. They fit the location but do not set this label apart from other colonocytes or from small-intestine enterocytes. CEACAM7 or SLC26A3 would be stronger canonical markers alongside AQP8.
- TFF1 looks misplaced. The paper the authors cite for it puts TFF1 in mature goblet cells at the crypt top, and in this dataset TFF1 is far higher in Mature Goblet Cells (90%) than here (27%). It could be dropped from this label's markers, or kept with a note that it marks crypt-top position, not colonocyte identity.
- The CL note on Supplemental Table 2 says DUOX2 was added, but DUOX2 is in neither the table nor CAP. DUOX2 was not checked here.
- The mapping to CL:1000347 *colonocyte* was not assessed here; the authors chose it on purpose ("late colonocytes are what the CL term colonocyte is refering to").

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:1000347 *crypt top colonocyte*
- **Parents:** CL:0000584 *mature enterocyte*; CL:0019036 *colonocyte*
- **Against CAP:** No change. The CAP id was renamed in this release and now matches the label exactly. CL:1000347 was *colonocyte*.
- **Definition:** "A mature, surface colonocyte at the top of the crypt of Lieberkuhn. This cell is responsible for the absorption, transport, and metabolization of short-chain fatty acids (SCFAs) produced by gut bacteria, as well as the transport and absorption of water and electrolytes."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** AQP8, FABP1, SLC26A3, CEACAM7, GUCA2A
- **indirect:** CEACAM5, TFF1

## Gaps

- Schölzel et al. 2000 (CEACAM7) has no text or abstract in ASTA; the claim is checked only second-hand.
- The human DRA (SLC26A3) papers cited by Schweinfest et al. 2006 (their refs 33 and 36) were not resolved.
- CEACAM5's crypt-top location rests on reviews; no primary human source was traced.
- Kanke et al. 2022 Figure 2E (crypt-axis score per cluster) and Wang et al. 2019 Fig. 5H (TFF1 staining) are figures, which ASTA does not index.
- Mitrofanova et al. 2023 ref 29 appears mismatched in ASTA and was not checked.
- DUOX2, mentioned in the authors' CL note, was not checked in the literature or in this dataset.
