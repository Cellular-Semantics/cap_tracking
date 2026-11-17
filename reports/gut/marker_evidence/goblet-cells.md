# Goblet Cells: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Goblet Cells", CAP label 951558, 20,309 cells
- **CAP term:** CL:0000160 *goblet cell*
- **Best term in CL v2026-11-13:** CL:0019031 *intestine goblet cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

**Note:** the curated markers and rationale on CAP are identical to those for Mature Goblet Cells. That label is covered in its own report.

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | MUC2, TFF3, SPINK4 |
| marker genes | CLCA1, TFF3, MUC2, SPINK4, REG4, ITLN1, FXYD3 |
| negative markers | none |
| synonyms | chalice cell |
| rationale | "Intestinal goblet cells which produce mucus. These are easily found in scRNA data with MUC2, TFF3, and REG4" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Goblet Cells |
| `hgca_celltype_v0` | Secretory Goblet Cells |
| Markers | CLCA1, TFF3, MUC2, SPINK4, REG4, ITLN1, FXYD3 |
| Negative markers | none given |
| CL term | CL:0019031 intestine goblet cell |
| approvals | three 👍 |
| comment | none |

The authors' table maps this label to CL:0019031 *intestine goblet cell*. CAP uses the broader CL:0000160 *goblet cell*. This report does not re-check the mapping.

The parent "Secretory Epithelial" row (CL:1100001 *secretory epithelial cell*) gives no markers. On the "Epithelial" row, JRT notes that "the vast majority of markers here refer to the colon" and that epithelial cells differ "across the cephalo-caudal axis".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text names no goblet cell markers. It mentions the label once:

> "Consensus review resolved several nomenclature inconsistencies, including the most-upvoted piece of feedback, that "Secretory Goblet Cells" should be renamed "Goblet Cells"."

It does not say how Goblet Cells differ from Mature Goblet Cells.

## Literature (ASTA)

The question for this label is not only "is this a goblet cell marker?" but also "does any marker separate Goblet Cells from Mature Goblet Cells?". The CAP markers are the same for both labels, so the curated list cannot do this on its own.

### MUC2: direct support (goblet cell); higher in mature goblet cells

1. **Dalerba et al. 2011**, "Single-cell dissection of transcriptional heterogeneity in human colon tumors", *Nature Biotechnology*. DOI 10.1038/nbt.2038, PMC3237928, PMID 22081019. Section "SINCE-PCR analysis of normal human colon epithelium: discovery of novel markers and novel cell populations" (human):
   > "Many of these cell subsets can be identified by immunohistochemistry against well characterized markers, such as MUC2, which encodes for a mucin glycoprotein expressed by goblet cells"
2. **Pandey & Zafar 2022**, "Inference of cell state transitions and cell fate plasticity from single-cell with MARGARET", *Nucleic Acids Research* (bioRxiv 2021). DOI 10.1093/nar/gkac412, PMC9410915, PMID 35639499. Section "MARGARET elucidates colon differentiation" (human colon scRNA-seq, healthy and ulcerative colitis):
   > "We observed relatively higher expression levels of WFDC2 in immature goblet cells than in mature goblet cells under both healthy and inflamed conditions. In contrast, MUC2 was more expressed in mature goblet cells (Supplementary Fig. 26i). Moreover, mature goblet cells had higher CA scores than immature goblet cells, suggesting that these cells reside towards crypt top"

   This matches this dataset: MUC2 is detected in 81% of Mature Goblet Cells and 76% of Goblet Cells. The evidence is in a supplementary figure, which ASTA does not index.
3. **Kanke et al. 2022**, "Single-Cell Analysis Reveals Unexpected Cellular Changes and Transposon Expression Signatures in the Colonic Epithelium of Treatment-Naïve Adult Crohn's Disease Patients", *CMGH*. DOI 10.1016/j.jcmgh.2022.02.005, PMC9046244, PMID 35158099. Results (human ascending colon) name "MUC2þ immature and mature goblet cells". So MUC2 marks both states there.

A second line of evidence warns that MUC2 mRNA can be missed. **Cuttitta et al. 2025**, "A scalable long-term in vitro model of human colonic epithelium with continuous barrier function", *bioRxiv*. DOI 10.1101/2025.09.24.677447, PMC12485924, PMID 41040326. They call MUC2 "a robust marker of goblet cells" but found it "was not detected by snRNA-seq in LT epithelium goblet cell populations". This is a cultured, single-nucleus setting, not tissue.

### TFF3: direct support (goblet cell); reported in immature goblet cells, but not specific

1. **Kim & Ho 2010**, "Intestinal Goblet Cells and Mucins in Health and Disease: Recent Insights and Progress", *Current Gastroenterology Reports* (review). DOI 10.1007/s11894-010-0131-2, PMC2933006, PMID 20703838. Section "Intestinal Trefoil Factor":
   > "TFF3/intestinal trefoil factor (ITF) is expressed and secreted by goblet cells in the intestine, whereas TFF1 and TFF2 are expressed and secreted by gastric surface foveolar cells and mucous neck cells/pyloric glands, respectively. TFF3 is the second most abundant goblet cell product present in the theca of mature goblet cells"
2. **Kondo et al. 2018**, "Downregulation of trefoil factor-3 expression in the rectum is associated with the development of ulcerative colitis-associated cancer", *Oncology Letters*. DOI 10.3892/ol.2018.9120, PMC6096267, PMID 30127975. Introduction (human): "Trefoil factor 3 (TFF3, also known as intestinal trefoil factor) is predominantly expressed by goblet cells of the small intestine and colon".
3. On maturation, **Cuttitta et al. 2025** (above; human colon cells in long-term culture, snRNA-seq) write:
   > "A high percentage of immature goblet cells express TFF3, MUC5B and the crypt base marker IGFBP2 [45], while mature goblet cells express high MUC4, and low IGFBP2 and MUC5B."

   The snippet does not say TFF3 is lower in mature goblet cells. It ties IGFBP2 and MUC5B, not TFF3, to the immature state.
4. **Uhlitz et al. 2020**, "Single cell analysis of colorectal cancer identifies mitogen-activated protein kinase as a key driver of tumor cell plasticity", *bioRxiv*. DOI 10.1101/2020.01.10.901579 (no PMID in ASTA). Section "Identification of tumor cells by somatic copy number aberrations" (human, staining):
   > "The goblet cell and enterocyte differentiation markers TFF3 and FABP1 stained preferentially cells in the lower and upper crypt of the normal colon, respectively."

In this dataset TFF3 is detected in ≥50% of cells in 25 of 27 labels, and in 99.9% of Mature Goblet Cells. It is a sound goblet marker in the literature but does not separate the two goblet labels here.

### SPINK4: direct support, as a marker of immature (early) goblet cells

1. **Owen et al. 2018**, "Single cell RNA-seq reveals profound transcriptional similarity between Barrett's oesophagus and oesophageal submucosal glands", *Nature Communications*. DOI 10.1038/s41467-018-06796-9, PMC6189174, PMID 30323168. Results (human colon, immunofluorescence, about 500 crypts in each of five samples):
   > "ITLN1 and SPINK4 co-staining was consistently present near the crypt base, where undifferentiated cells occur, whereas MUC2 staining was in cells toward the centre and top of the crypts, where terminally differentiated cells are found (Fig. 4c). This suggests that ITLN1 and SPINK4 might mark an earlier stage of goblet cell differentiation than MUC2 in the intestine."
2. **Pandey & Zafar 2022** (above). Section "MARGARET elucidates colon differentiation" (human colon scRNA-seq):
   > "The mature goblets in inflamed UC showed elevated expressions of SPINK1 and SPINK4 (Supplementary Fig. 27a), genes that are normally expressed by immature goblets in healthy colon."

Both papers place SPINK4 in less mature goblet cells. In this dataset, though, SPINK4 is detected slightly more often in Mature Goblet Cells (96%) than in Goblet Cells (91%). Detection rate is a blunt measure; mean level was not compared.

### CLCA1: direct support (goblet cell, mouse); points to upper-crypt, more mature goblet cells

1. **Erickson et al. 2015**, "The Goblet Cell Protein Clca1 (Alias mClca3 or Gob-5) Is Not Required for Intestinal Mucus Synthesis, Structure and Barrier Function in Naive or DSS-Challenged Mice", *PLoS ONE*. DOI 10.1371/journal.pone.0131991, PMC4498832, PMID 26162072. Results (mouse):
   > "Previous studies have identified the highest levels of murine Clca1 expression as being located in the intestinal tract where it is restricted to mucin producing goblet cells in the upper half of the colonic crypts and to villus goblet cells of the small intestine [10,13]."
2. **Vornewald et al. 2023**, "Mmp17-deficient mice exhibit heightened goblet cell effector expression in the colon and increased resistance to chronic Trichuris muris infection", *Frontiers in Immunology*. DOI 10.3389/fimmu.2023.1243528, PMC10587605, PMID 37869014. Discussion (mouse):
   > "CLCA1 is a marker for upper crypt goblet cells that are among the main mucus producers in the colon. The presence of CLCA1 towards the bottom of the crypt may indicate a more mature goblet cell state."
3. **Hensel et al. 2024**, "SLE serum induces altered goblet cell differentiation and leakiness in human intestinal organoids", *EMBO Molecular Medicine*. DOI 10.1038/s44321-024-00023-3, PMC10940301, PMID 38316934. Section "Secretory lineage differentiation is affected 24 h after stimulation" (human colon organoids): one of two "differentiated goblet cell populations" (GC1) "had increased expression of AGR2, FCGBP, CLCA1, ERN2, and SPDEF".

Both mouse papers and the human organoid paper tie CLCA1 to the more mature, upper-crypt goblet cell. That fits this dataset, where CLCA1 is detected more often in Mature Goblet Cells (97%) than in Goblet Cells (93%). It is a goblet marker, but on this evidence it leans toward the mature label, not this one.

### REG4: indirect support only; marks a deep-crypt goblet subset (mouse) and enteroendocrine cells (human)

1. **Abo et al. 2023**, "Dual function of angiogenin-4 inducing intestinal stem cells and apoptosis", *Frontiers in Cell and Developmental Biology*. DOI 10.3389/fcell.2023.1181145, PMC10651741, PMID 38020881. Section "Analysis of Ang4 expression within IEC subtypes" (mouse):
   > "Furthermore, Reg4-expressing DCS cells, which is a subpopulations of goblet cells, function as a crypt niche for the maintenance of Lgr5 + ISCs and the colon equivalent of Paneth cells (Sasaki et al., 2016)."

   The primary source is **Sasaki et al. 2016**, "Reg4+ deep crypt secretory cells function as epithelial niche for Lgr5+ stem cells in colon", *PNAS*. DOI 10.1073/pnas.1607327113, PMID 27573849. ASTA holds no text for it, so the claim is not checked at its source.
2. **Granlund et al. 2013**, "REG gene expression in inflamed and healthy colon mucosa explored by in situ hybridisation", *Cell and Tissue Research*. DOI 10.1007/s00441-013-1592-z, PMC3663985, PMID 23519454. Discussion (human, in situ hybridisation):
   > "REG4 mRNA shows a localisation that is completely different from that of the other REGs, with expression only in scattered cells in normal mucosa, expanding to colonocytes of the upper colonic crypts during inflammation and in some un-inflamed IBD samples. … The scattered cells have been identified as enteroendocrine serotoninproducing cells."

   The same paper notes REG4 staining "of the mucus excreted from goblet cells during inflammation".

So in healthy human colon, the in situ data place REG4 mRNA in enteroendocrine cells, not goblet cells. This dataset agrees that REG4 is not goblet-specific: it is detected in 87% of EEC Enterochromaffin (EC) cells and 92% of Foveolar Cells, and more often in Mature Goblet Cells (96%) than in Goblet Cells (75%). If the mouse deep crypt secretory cell link held in human, REG4 would point to a crypt-base goblet subset; this dataset does not show that pattern for this label.

### ITLN1: direct support (human goblet cell); one paper places it in early goblet cells

1. **Wang et al. 2019**, "Single-cell transcriptome analysis reveals differential nutrient absorption functions in human intestine", *Journal of Experimental Medicine*. DOI 10.1084/jem.20191130, PMC7041720, PMID 31753849. Section "Characterization of PLCs in the human large intestine" (human scRNA-seq and immunofluorescence):
   > "ITLN1 (interectin-1/omentin-1), which binds to microbial glycans and is involved in innate immunity (Wesener et al., 2017), was specifically expressed in all goblet cells of the ileum, colon, and rectum (Fig. 5, E and F; and Fig. S5 F). Immunofluorescence analysis revealed that ITLN1 + cells were costained with MUC2 and distributed along the villus in the ileum and crypts in the colon and rectum (Fig. 5 F), suggesting that ITLN1 is a potential new marker of human goblet cells. However, unexpectedly, Itln1 was only found in mouse PCs"

   ("PCs" here means Paneth cells.)
2. **Nonnecke et al. 2021**, "Human intelectin-1 (ITLN1) genetic variation and intestinal expression", *Scientific Reports*. DOI 10.1038/s41598-021-92198-9, PMC8213764, PMID 34145348. Same section heading as its Results on intestinal expression (human colon and ileum, immunostaining):
   > "Together, our results demonstrate that human ITLN1 is expressed in goblet cells, both in the ileum and colon."
3. On maturation, **Owen et al. 2018** (see SPINK4) found ITLN1 with SPINK4 "near the crypt base" in human colon and suggested that "ITLN1 and SPINK4 might mark an earlier stage of goblet cell differentiation than MUC2".

ITLN1 is a human-specific goblet marker; in mouse it is a Paneth cell gene, so mouse papers do not support it. It is the only CAP marker detected most often in this label (89%) rather than in Mature Goblet Cells. It is also high in Secretory Progenitors (79%). With Owen et al., this makes ITLN1 the best candidate here for a "less mature goblet cell" marker. The Wang et al. claim that it is in "all goblet cells" cuts the other way, so this is weak.

The same Wang et al. paper names a marker for the mature end:
   > "TFF1 protein was found only in the villus of the ileum and in the top zone of crypts of the colon and rectum (Fig. 5 H), suggesting that these cells may represent mature goblet cells."

TFF1 is not a CAP marker for either goblet label. Its detection in this dataset was not checked.

### FXYD3: indirect support only (mouse; title and abstract only)

1. **Yang et al. 2025**, "Goblet cell-expressed microprotein FXYD3 determines gut homeostasis by maintaining mucus barrier integrity.", *Cell Reports*. DOI 10.1016/j.celrep.2025.116502, PMID 41187059 (no PMCID in ASTA). Abstract (mouse, with a note on human ulcerative colitis):
   > "This study identifies a function for the microprotein FXYD domain-containing transport regulator 3 (FXYD3) in goblet cells in regulating mucus layer formation to maintain intestinal homeostasis. Deficiency of FXYD3 in mouse intestinal epithelial cells results in a damaged mucus barrier"

   ASTA holds only the title and abstract. The abstract shows a role in goblet cells. It does not show that FXYD3 is specific to them; the knockout was in all intestinal epithelial cells.
2. No paper in the ASTA index was found naming FXYD3 as a marker that separates goblet cells from other gut epithelial cells, in human or mouse. One search was run.

This dataset shows FXYD3 is not a goblet marker here: it is detected in ≥50% of cells in 26 of 27 labels, Goblet Cells rank 14th, and it is not in the top 200 DE genes.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| MUC2 | 11 | 30 | 75.5 | 3/27 | Foveolar Cells 97%; Mature Goblet Cells 81% |
| TFF3 | 4 | 2 | 97.9 | 4/27 | Mature Goblet Cells 100%; Secretory Progenitors 99%; Paneth Cells 99%; ≥50% in 25 of 27 labels |
| SPINK4 | 10 | 7 | 90.6 | 3/27 | Mature Goblet Cells 96%; Secretory Progenitors 93% |
| CLCA1 | 3 | 5 | 93.2 | 2/27 | Mature Goblet Cells 97% |
| REG4 | 38 | 37 | 75.4 | 6/27 | Mature Goblet Cells 96%; Foveolar Cells 92%; EEC Enterochromaffin (EC) 87% (+2 more) |
| ITLN1 | 2 | 1 | 89.2 | 1/27 | Secretory Progenitors 79% |
| FXYD3 | not in top 200 | not in top 200 | 86.5 | 14/27 | Foveolar Cells 98%; Brunners Gland Cells 98%; EEC N 97% (+10 more); ≥50% in 26 of 27 labels |

In this dataset, Mature Goblet Cells detect MUC2, TFF3, SPINK4, CLCA1 and REG4 more often than Goblet Cells do. Only ITLN1 is detected most often in Goblet Cells.

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| MUC2 | listed | direct, human (Dalerba 2011); higher in mature goblet cells (Pandey & Zafar 2022) | rank 11 (logFC) | 76%, 3rd; Mature Goblet 81%, Foveolar 97% | sound goblet marker; leans mature, not this label |
| TFF3 | listed | direct (Kim & Ho 2010 review; Kondo 2018, human); in immature goblet cells in culture (Cuttitta 2025) | rank 4 (logFC) | 98%, 4th; ≥50% in 25 of 27 labels | sound goblet marker; too broad here to separate anything |
| SPINK4 | listed | direct, human: early goblet stage near crypt base (Owen 2018); "immature goblets" (Pandey & Zafar 2022) | rank 10 (logFC) | 91%, 3rd; Mature Goblet 96% | literature fits a less mature goblet label; this dataset does not show it by detection |
| CLCA1 | listed | direct, mouse: upper-crypt, more mature goblet cells (Erickson 2015; Vornewald 2023); differentiated cluster in human organoids (Hensel 2024) | rank 3 (logFC) | 93%, 2nd; Mature Goblet 97% | goblet marker; leans mature, not this label |
| REG4 | listed | indirect: deep crypt secretory goblet subset in mouse (Abo 2023 citing Sasaki 2016); enteroendocrine cells in healthy human colon (Granlund 2013) | rank 38 (logFC) | 75%, 6th; Mature Goblet 96%, EEC EC 87% | weak; not goblet-specific in human |
| ITLN1 | listed | direct, human goblet cells (Wang 2019; Nonnecke 2021); early goblet stage (Owen 2018); Paneth cells in mouse | rank 2 (logFC), rank 1 (score) | 89%, 1st; Secretory Progenitors 79% | best marker for this label; only one more frequent here than in Mature Goblet Cells |
| FXYD3 | listed | indirect, mouse: goblet cell function (Yang 2025, abstract only) | not in top 200 | 87%, 14th; ≥50% in 26 of 27 labels | not a useful marker here; consider dropping |

- The curated markers, rationale and authors' markers are identical for Goblet Cells and Mature Goblet Cells. CAP cannot tell the two labels apart from what is written.
- The literature does describe an immature-to-mature goblet axis in human colon. SPINK4 and ITLN1 sit at the immature, crypt-base end (Owen 2018). MUC2 and CLCA1 sit at the mature, upper-crypt end (Pandey & Zafar 2022; Erickson 2015; Vornewald 2023). WFDC2 (Pandey & Zafar 2022) and TFF1 (Wang 2019) are named in the literature as immature and mature markers, but neither is a CAP marker.
- In this dataset, Mature Goblet Cells detect MUC2, SPINK4, CLCA1 and REG4 more often than Goblet Cells do. Only ITLN1 is more frequent in Goblet Cells. So this label looks like the less mature goblet state, but that is inferred from detection rates, not stated by the authors.
- The rationale names MUC2, TFF3 and REG4. REG4 is the weakest of these: in healthy human colon it is reported in enteroendocrine cells, and in this dataset it is detected in more EEC EC cells than Goblet Cells.
- Mapping (not re-checked here): CAP uses CL:0000160 *goblet cell*; the authors' table gives CL:0019031 *intestine goblet cell*. A step 2 mapping check should look at this.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019031 *intestine goblet cell*
- **Parents:** CL:0000160 *goblet cell*; CL:0002563 *intestinal epithelial cell*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:0000160 *goblet cell* is not gut-specific. CL:0019031 is not new; the release adds no immature or mature goblet terms, so this label and Mature Goblet Cells map to the same term.
- **Definition:** "Goblet cells reside throughout the length of the small and large intestine and are responsible for the production and maintenance of the protective mucus blanket by synthesizing and secreting high-molecular-weight glycoproteins known as mucins. Human intestinal goblet cells secrete the MUC2 mucin, as well as a number of typical mucus components: CLCA1, FCGBP, AGR2, ZG16, and TFF3."
- **Genes named in the definition:** MUC2, CLCA1, FCGBP, AGR2, ZG16 and TFF3. This report found direct support for MUC2, TFF3 and CLCA1 as goblet markers. TFF3 is detected in at least half the cells of 25 of 27 labels. FCGBP, AGR2 and ZG16 were not checked.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** MUC2, TFF3, SPINK4, CLCA1, ITLN1
- **indirect:** REG4, FXYD3

## Gaps

- No paper was found that uses "Goblet Cells" and "Mature Goblet Cells" as two HGCA-style labels. How the authors split them is not stated in the preprint text.
- Mean expression (not just detection) of SPINK4, ITLN1 and MUC2 in Goblet Cells vs Mature Goblet Cells has not been compared.
- WFDC2 and TFF1 detection in the two goblet labels has not been checked. They could serve as distinguishing markers.
- Sasaki et al. 2016 (REG4 deep crypt secretory cells) has no text in ASTA and has not been read.
- Pandey & Zafar 2022 and Owen et al. 2018 put key evidence in figures and supplementary figures, which ASTA does not index.
- Yang et al. 2025 (FXYD3) was seen only as title and abstract.
- CL mapping checked in OLS4 (2026-11-17): CL:0019031 *intestine goblet cell* is a subclass of CL:0000160 *goblet cell*, so the authors' term is the more specific correct one. See `cl_term_check.md`.
