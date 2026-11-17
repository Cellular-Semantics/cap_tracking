# Lower Villus Enterocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Lower Villus Enterocytes", CAP label 951577, 18,149 cells
- **CAP term:** CL:4047019 *early enterocyte*. In CL v2026-11-13 this id is renamed *lower villus enterocyte*.
- **Best term in CL v2026-11-13:** CL:4047019 *lower villus enterocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | ALDOB, ANPEP, PRAP1 |
| marker genes | ALDOB, ANPEP, PRAP1, FABP1 |
| negative markers | none |
| synonyms | enterocytes early, lower villus enterocyte |
| rationale | "Enterocytes low on the villus. Early absorptive markers ALDOB, ANPEP, PRAP1 and FABP1 are up together with the villus marker PTGR1, but the mature apolipoprotein program isn't there yet. Position on the villus axis is really what separates these from the mid and tip enterocytes." |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Enterocytes › Lower Villus Enterocytes |
| `hgca_celltype_v0` | Enterocytes Early |
| Markers | ALDOB, ANPEP, PRAP1, FABP1 |
| Negative markers | none given |
| CL term | CL:4047019 early enterocyte (links cell-ontology PR #2604) |
| approvals | none recorded |
| comment | "IA_group: make difference to TA clear (TA markers: MCM5, TOP2A, CCNA2, PCLAF, HELLS, PCNA, MKI67)" |

On the parent "Enterocytes" row (markers REG1A, CCL25), AA writes: "I don't think REG1A is a pan-enterocyte marker. Added CCL25 as is a good differentiator between colonocytes and enterocytes". On the "Epithelial" row, JRT notes that "The SI data here is largely is derived from the ileum and differentiated subtypes are functionally different to the duodenum/jejunum."

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

No sentence in the preprint's main text mentions "lower villus enterocytes", "early enterocytes", ALDOB, ANPEP, PRAP1 or FABP1 (none found in our extract).

## Literature (ASTA)

### ALDOB: indirect support (pan-enterocyte, mouse)

1. **Caracci et al. 2026**, "Proliferation and differentiation in intestinal organoids are balanced by ligand-modulated EGFR trafficking", *Life Science Alliance*. DOI 10.26508/lsa.202603733, PMC13524303, PMID 42660654. Section "EGF promotes crypt proliferation and EREG promotes villus differentiation" (mouse small intestinal organoids):
   > "we stained organoids with CD44, a bona fide crypt marker (Sumigray et al, 2018), and enterocyte marker AldoB to identify the differentiated villus region (Serra et al, 2019)."

   They cite **Serra et al. 2019**, "Self-organization and symmetry breaking in intestinal organoid development", *Nature*, DOI 10.1038/s41586-019-1146-y, PMC6544541, PMID 31019299. The Serra text was not searched; the AldoB use there is likely shown in figures, which ASTA does not index.
2. This supports ALDOB as a marker of differentiated (villus) enterocytes in mouse. It does not place ALDOB in the lower villus specifically. Two searches found no human single-cell paper naming ALDOB as an early or lower-villus enterocyte marker.

### ANPEP: direct support for villus enterocytes (human and mouse), not for the lower villus

1. **Lou et al. 2024**, "Identification of feature genes in intestinal epithelial cell types", *Cell Regeneration*. DOI 10.1186/s13619-024-00208-8, PMC11564585, PMID 39542983. Section "The location of specific membrane proteins in mouse and human intestine":
   > "In the intestine, ANPEP shows a specific higher expression in absorptive enterocytes (Fig. 1). The heightened levels of ANPEP predominantly localized to the apical membrane of enterocytes in the villus region in both mouse and human intestine tissues (Fig. 2E, H and Fig. S1F)."
2. **Zhao et al. 2026**, "Optimized protocol for dissociation of mouse intestinal epithelium to viable single-cells", *STAR Protocols*. DOI 10.1016/j.xpro.2026.104431, PMC12990343, PMID 41824447. Mouse; uses Anpep as a gene "specific for mature enterocytes":
   > "Reduced marker for anoikis-sensitive mature enterocytes (Anpep) …"
3. **Kim et al. 2025**, "Functional maturation of preterm intestinal epithelium through CFTR activation", *Communications Biology*. DOI 10.1038/s42003-025-07944-w, PMC11961738, PMID 40169914. Human fetal and pediatric/adult single-cell data; this is a caution on specificity:
   > "well-known enterocyte marker genes such as FABP2, APOA4, RBP2, and ANPEP showed expression across various intestinal cell types, with the exception for APOA4"

   The search for ANPEP at lower-villus position was re-run (2 searches, 2026-11-17): none found after 2 searches. The hits only placed ANPEP in villus enterocytes in general (Lou 2024 again) or in the brush border, with no position on the villus. No paper found places ANPEP in the lower villus specifically. Several sources call it a mature-enterocyte marker.

   A human paper on villus zonation turned up in the re-run. It does not mention ANPEP, but it names other lower-villus genes. **Barkai et al. 2026**, "Spatial Rewiring of Enterocyte Identity in Celiac Disease" (preprint; DOI 10.64898/2026.02.14.705877, CorpusId 285799892). Section "Enterocytes in CeD undergo zonal reprogramming":
   > "These gradients included crypt-restricted expression of OLFM4, expression of REG1A in the crypt and lower villus zones, mid-villus enrichment of the luminal glucose transporter SLC5A1, and villus tip-specific expression of the water channel AQP10. In the VisiumHD data, zonal enterocyte markers such as the bottom-to-mid villus gene SLC2A2 and the villus tip gene AQP10 showed clear spatial segregation (Fig. 2c)."

   Their full list of villus-bottom, mid and tip genes is in their Supplementary Table 2, which ASTA does not index.

### PRAP1: direct support for small intestinal enterocytes (human and mouse), not for the lower villus

1. **Wolfarth et al. 2020**, "Proline-Rich Acidic Protein 1 (PRAP1) Protects the Gastrointestinal Epithelium From Irradiation-Induced Apoptosis", *Cellular and Molecular Gastroenterology and Hepatology*. DOI 10.1016/j.jcmgh.2020.06.011, PMC7498829, PMID 32629119. Section "PRAP1 Is Highly Expressed in the Epithelium of the Gastrointestinal Tract in Mice and Human Beings":
   > "Immunohistochemical staining showed high PRAP1 expression in the enterocytes of the human small intestine, consistent with the expression pattern we detected in mice. A human colonic biopsy specimen served as a negative control and showed dramatically lower levels of PRAP1 staining in this tissue (Figure 3F)."

   Same section: "Prap1 expression was highest in the proximal small intestine with expression diminishing along the caudal axis, becoming nearly undetectable in the distal large intestine."
2. **Peng et al. 2020**, "PRAP1 is a novel lipid-binding protein that promotes lipid absorption by facilitating MTTP-mediated lipid transport", *J Biol Chem*. DOI 10.1074/jbc.RA120.015002, PMC7949078, PMID 33168624. Mouse; a caution on cell-type specificity. Section "PRAP1-deficient mice manifest increased length of the small intestine":
   > "Immunohistochemical analysis of the small intestinal sections from the control mice with PRAP1-specific antibody revealed that the PRAP1 protein was expressed in nearly all epithelial cell lineages (Fig. S2A)."
3. PRAP1 is a small-intestine (vs colon) marker more than a villus-position marker. Two searches found no paper placing PRAP1 in the lower villus or in early enterocytes.

### FABP1: direct support for enterocytes; one human paper places it mid-villus, not lower villus

1. **Gomez-Martinez et al. 2022**, "A Planar Culture Model of Human Absorptive Enterocytes Reveals Metformin Increases Fatty Acid Oxidation and Export", *Cellular and Molecular Gastroenterology and Hepatology*. DOI 10.1016/j.jcmgh.2022.04.009, PMC9305019, PMID 35489715. Human jejunum, scRNA-seq plus in situ hybridization. Section "Computational Lineage Trajectory Analyses Show Human Absorptive Enterocytes Progress Through Maturation Stages With Increasing Fatty Acid-Handling Gene Expression":
   > "OLFM4 (ISC marker) localized to the crypt base, DMBT1 (antimicrobial function) was found in the upper crypt and lower villus, FABP1 (lipid chaperone) was enriched in the midvillus region, and APOA4 (chylomicron assembly) was enriched at the villus tip (Figure 1K)."

   This is the most position-specific statement found for any of the four markers. It puts FABP1 one step higher than this label (mid villus, not lower villus). It fits our data, where FABP1 detection is highest in Mid Villus Enterocytes.
2. **Gajda and Storch 2014**, "Enterocyte Fatty Acid Binding Proteins (FABPs): Different Functions of Liver- and Intestinal- FABPs in the Intestine", *Prostaglandins, Leukotrienes and Essential Fatty Acids*. DOI 10.1016/j.plefa.2014.10.001, PMC4323920, PMID 25458898. Abstract (review):
   > "In the intestinal enterocyte, both Liver- (LFABP; FABP1) and Intestinal-fatty acid binding proteins (IFABP; FABP2) are expressed."
3. **Wu et al. 2022**, "Gut Microbiota and Phenotypic Changes Induced by Ablation of Liver- and Intestinal-Type Fatty Acid-Binding Proteins", *Nutrients*. DOI 10.3390/nu14091762, PMC9099671, PMID 35565729. Introduction: LFABP "is highly expressed in the liver and also found abundantly in the proximal small intestine", citing **Gordon et al. 1985**, *J Biol Chem*, DOI 10.1016/s0021-9258(18)89501-1, PMID 2579065 (rat).

## Literature: general note on villus-bottom markers

Several papers that score enterocyte position use the villus-zonation landmark genes from **Moor et al. 2018**, "Spatial reconstruction of single enterocytes uncovers broad zonation along the intestinal villus axis" (ASTA lists the bioRxiv version, DOI 10.1101/261529, PMID 30270040; mouse). None of the snippets found lists ALDOB, ANPEP, PRAP1 or FABP1 among the villus-bottom genes. One mouse paper (Xin et al., CorpusId 282764390, not looked up further) names "bottom villi genes (Reg3a, Il18, and Plac8)". The full Moor gene lists are in supplementary tables, which ASTA does not index.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| ALDOB | 25 | 19 | 97.5 | 3/27 | Villus Tip Enterocytes 100%; Mid Villus Enterocytes 100%; ≥50% in 10 of 27 labels |
| ANPEP | 31 | 20 | 97.7 | 3/27 | Villus Tip Enterocytes 100%; Mid Villus Enterocytes 100%; ≥50% in 12 of 27 labels |
| PRAP1 | 183 | 86 | 91.8 | 3/27 | Villus Tip Enterocytes 99%; Mid Villus Enterocytes 97%; ≥50% in 12 of 27 labels |
| FABP1 | 107 | 120 | 99.0 | 3/27 | Mid Villus Enterocytes 100%; Villus Tip Enterocytes 99%; ≥50% in 22 of 27 labels |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| ALDOB | listed | indirect: mouse organoid villus/enterocyte marker (Caracci 2026 citing Serra 2019) | rank 25 (logFC), 19 (score) | 98%, 3rd; Mid and Tip Villus 100% | good enterocyte marker; not specific to lower villus |
| ANPEP | listed | direct for villus enterocytes, human and mouse (Lou 2024); called "mature" in mouse (Zhao 2026); no lower-villus support after 2 more searches | rank 31 (logFC), 20 (score) | 98%, 3rd; Mid and Tip Villus 100% | good enterocyte marker; not specific to lower villus |
| PRAP1 | listed | direct for small intestinal enterocytes, human and mouse (Wolfarth 2020); mouse protein in "nearly all epithelial cell lineages" (Peng 2020) | rank 183 (logFC), 86 (score) | 92%, 3rd; Tip Villus 99% | small intestine vs colon marker; not specific to lower villus |
| FABP1 | listed (not canonical) | direct for enterocytes; human ISH puts it mid-villus (Gomez-Martinez 2022) | rank 107 (logFC), 120 (score) | 99%, 3rd; detected in ≥50% of cells in 22 of 27 labels | broad; literature places it above the lower villus |

- All four markers are well supported as enterocyte or small intestine markers. None is supported as a marker of the lower villus or of early enterocytes.
- In this dataset all four are detected in more cells of Mid Villus and Villus Tip Enterocytes than of this label. They mark the enterocyte lineage, not this position.
- The CAP rationale says position on the villus axis is what defines the label, and that the "mature apolipoprotein program isn't there yet". That is a definition by absence. APOA4 at the villus tip (Gomez-Martinez 2022) could be a candidate negative marker, and DMBT1 (upper crypt and lower villus in the same paper) a candidate positive one. Neither has been checked in this dataset.
- The authors' only comment asks for a clear difference from TA cells. None of the four markers addresses that; the TA markers listed (MKI67, TOP2A etc.) could be added as negative markers.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:4047019 *lower villus enterocyte*
- **Parents:** CL:0019034 *immature enterocyte*; CL:1000335 *enterocyte of epithelium of intestinal villus*
- **Against CAP:** No change. The CAP id was renamed in this release and now matches the label exactly. CL:4047019 was *early enterocyte*.
- **Definition:** "An enterocyte located in the lower part of the intestinal villus, which has withdrawn from the cell cycle but has not yet acquired the apical microvilli and absorptive transporter expression characteristic of the mature state."
- **Genes named in the definition:** None. The definition says the cell "has withdrawn from the cell cycle" and lacks mature transporter expression, which a negative or low marker could capture.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** ANPEP, PRAP1, FABP1
- **indirect:** ALDOB

## Gaps

- The search for ANPEP at lower-villus position was re-run: none found after 2 searches.
- Barkai et al. 2026 (human, preprint) has a villus-bottom gene list in its Supplementary Table 2, not checked. REG1A (crypt and lower villus in that paper) and SLC2A2 (bottom-to-mid villus) are candidate positive markers; neither has been measured in this label.
- Serra et al. 2019 and Moor et al. 2018 supplementary gene lists were not checked; figures and supplements are not indexed by ASTA.
- APOA4, DMBT1, PTGR1 and TA markers have not been measured in this label.
- No HGCA preprint sentence mentions this label or its markers.
