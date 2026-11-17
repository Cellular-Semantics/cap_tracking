# EEC L: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC L", CAP label 951567, 473 cells
- **CAP term:** CL:0002279 *type L enteroendocrine cell*
- **Best term in CL v2026-11-13:** CL:0002279 *type L enteroendocrine cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | PYY, GCG, INSL5 |
| marker genes | PYY, INSL5, GCG, TNNC1 |
| negative markers | none |
| rationale | "PYY alone is enough to identify" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) › L Cells (PYY+) › EEC L |
| `hgca_celltype_v0` | EEC L Cells (PYY+) |
| Markers | PYY, INSL5, GCG, TNNC1 |
| Negative markers | none given |
| CL term | CL:0002279 type L enteroendocrine cell |
| approvals | two 👍 |
| comment | none |

The parent "Enteroendocrine Cells (EEC)" row lists CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2 and SLC4A4. On it, JC writes that the table is "Missing Ghrelin/Motilin+ subset which makes up a significant number of proximal EECs". That comment does not bear on L cells.

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text names "EEC L" only once. It says enteroendocrine cells "were subdivided into five peptide-defined populations (EEC L, EEC N, Enterochromaffin, EEC S, and EEC progenitors)". It does not mention PYY, GCG, INSL5 or TNNC1.

## Literature (ASTA)

### PYY: direct support (mouse and human)

1. **Billing et al. 2019**, "Single cell transcriptomic profiling of large intestinal enteroendocrine cells in mice – Identification of selective stimuli for insulin-like peptide-5 and glucagon-like peptide-1 co-expressing cells", *Molecular Metabolism* 29:158-169. DOI 10.1016/j.molmet.2019.09.001, PMC6812004, PMID 31668387. Mouse colon and rectum, scRNA-seq. Discussion:
   > "Consistent with previous literature [11] colonic EECs fall into three major groups based on their expression of Gcg and Pyy (L-cells), Tph1 (EC-cells) or Sst (D-cells)."
2. **Mazzawi et al. 2022**, "Changes in colonic enteroendocrine cells of patients with irritable bowel syndrome following fecal microbiota transplantation", *Scand J Gastroenterol* 57:792-796. DOI 10.1080/00365521.2022.2036809, PMID 35156893. Human colon, immunohistochemistry. Introduction:
   > "PYY and enteroglucagon (oxyntomodulin) are expressed by the same enteroendocrine cells (L-cells) [8,9]."
3. **Grunddal et al. 2021**, "Selective release of gastrointestinal hormones induced by an orally active GPR39 agonist", *Molecular Metabolism* 49. DOI 10.1016/j.molmet.2021.101207, PMC8042403, PMID 33711555. Section "Ex vivo characterization of GLP-1 and PYY secretion following GPR39 agonism" (colonic organoids):
   > "In the vehicle-treated colonic organoids, co-expression of GLP-1 and PYY in the same enteroendocrine cells was observed in 96% of the 52 identified cells, with only 4% of the cells staining for PYY only"

   PYY is not unique to L cells. In mouse, some enterochromaffin cells make it too. **Hayashi et al. 2023**, "Enteroendocrine cell lineages that differentially control feeding and gut motility", *eLife* 12. DOI 10.7554/eLife.78512, PMC10032656, PMID 36810133. Section "Charting enteroendocrine cell diversity and gene expression":
   > "We observed three classes of enterochromaffin cells that similarly express serotonin biosynthesis enzymes (Tph1) and associated transcription factors (Lmx1a), but differentially produce Tac1, Cartpt, Pyy, Ucn3, and Gad2"

### GCG: direct support (mouse and human)

1. **Billing et al. 2019** (above). Abstract, mouse:
   > "2 enriched for Gcg (encoding glucagon-like peptide-1, GLP-1, L-cells)"
2. **Goldspink et al. 2020**, "Labeling and Characterization of Human GLP-1-Secreting L-cells in Primary Ileal Organoid Culture", *Cell Reports* 31. DOI 10.1016/j.celrep.2020.107833, PMC7342002, PMID 32610134. Human ileal organoids. Abstract:
   > "Human ileal organoids, engineered by CRISPR-Cas9, express the fluorescent protein Venus in the proglucagon locus, enabling maintenance of live, identifiable human L-cells in culture."
3. **Smith et al. 2024**, "Single‐cell transcriptomics of human organoid‐derived enteroendocrine cell populations from the small intestine", *J Physiol* 603:7751-7763. DOI 10.1113/JP287463, PMC7617304, PMID 39639676. Human duodenal and ileal organoids, scRNA-seq. Abstract:
   > "Bile acid receptor GPBAR1 was most highly expressed in L‐cells (producing glucagon‐like peptide 1 and peptide YY)"

   In their reply to referees, the same authors add: "many cells express more than one hormone and overlaps of different combinations are apparent in each cluster."

Hormone overlap matters for this label. In mouse small intestine, L cells also carry other hormone transcripts. **Habib et al. 2012**, "Overlap of Endocrine Hormone Expression in the Mouse Intestine Revealed by Transcriptional Profiling and Flow Cytometry", *Endocrinology* 153:3054-3065. DOI 10.1210/en.2011-2170, PMC3440453, PMID 22685263. Abstract:
> "Upper SI L-cell populations expressed message for hormones classically localized to different enteroendocrine cell types, including GIP, CCK, secretin, and neurotensin. By immunostaining and fluorescence-activated cell sorting analysis, most colonic L-cells contained GLP-1 and PeptideYY"

Hayashi et al. 2023 (above) also note "L, I, and N cells thought to be derived from a common cell lineage". This fits PYY and GCG being detected more often in EEC N than in EEC L in this dataset.

### INSL5: direct support (mouse and human), colon-restricted

1. **Billing et al. 2018**, "Co-storage and release of insulin-like peptide-5, glucagon-like peptide-1 and peptideYY from murine and human colonic enteroendocrine cells", *Molecular Metabolism* 16:65-75. DOI 10.1016/j.molmet.2018.07.011, PMC6158034, PMID 30104166. Mouse and human colon. Abstract:
   > "Insulin-like peptide-5 (INSL5) is an orexigenic gut hormone found in a subset of colonic and rectal enteroendocrine L-cells together with the anorexigenic hormones glucagon-like peptide-1 (GLP-1) and peptideYY (PYY)."
2. **Fernando et al. 2023**, "Evidence that RXFP4 is located in enterochromaffin cells and can regulate production and release of serotonin", *Bioscience Reports* 43. DOI 10.1042/BSR20221956, PMC10086114, PMID 36947541. Re-analysis of three human scRNA-seq datasets. Section "RXFP4 is expressed in 5-HT positive enterochromaffin cells":
   > "Analysis of these datasets shown in Figure 1A-C reveal INSL5 to be expressed in a subset of L-cells for which glucagon (GCG) and PYY are markers."
3. **Hickey et al. 2023**, "Organization of the human intestine at single-cell resolution", *Nature* 619:572-584. DOI 10.1038/s41586-023-05915-x, PMC10356619, PMID 37468586. Human intestine, single-cell. Section "Article":
   > "To determine which gut cell types the INSL5 + L cells may be signalling, we examined the expression of RXFP4-the cognate receptor for INSL5"

   This names an INSL5+ L-cell population in human tissue but does not show the data. The defining data are likely in a figure, which ASTA does not index.
4. **Billing et al. 2019** (above). Section "EEC variability along the proximo-distal axis", mouse:
   > "Insl5 gene expression was very low and the peptide undetectable in proximal regions whereas expression and INSL5 peptide levels were significantly increased in the distal gut"

   So INSL5 marks only the distal (colon and rectum) part of L cells. That fits its low detection here (14%).

### TNNC1: none found

Two searches ("TNNC1 enteroendocrine L cells"; "troponin C1 TNNC1 expression intestinal epithelium enteroendocrine single-cell marker") found no paper linking TNNC1 to L cells or to any gut enteroendocrine cell, in human or mouse. It may appear in a single-cell atlas marker table or figure, which ASTA does not index.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| PYY | 43 | 40 | 70.4 | 2/27 | EEC N 87% |
| GCG | 39 | 32 | 71.9 | 2/27 | EEC N 79% |
| INSL5 | 49 | not in top 200 | 13.9 | 1/27 | EEC Progenitors 7% |
| TNNC1 | 112 | not in top 200 | 15.0 | 2/27 | Brunners Gland Cells 21% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| PYY | listed | direct: Billing 2019 (mouse); Mazzawi 2022, Grunddal 2021 (human) | rank 43 (logFC) | 70%, 2nd; EEC N higher (87%) | classic L-cell marker, but not specific vs EEC N here |
| GCG | listed | direct: Billing 2019 (mouse); Goldspink 2020, Smith 2024 (human) | rank 39 (logFC) | 72%, 2nd; EEC N higher (79%) | classic L-cell marker, but not specific vs EEC N here |
| INSL5 | listed | direct: Billing 2018 (mouse, human); Fernando 2023 (human scRNA-seq) | rank 49 (logFC) | 14%, 1st | specific, but marks only distal (colonic) L cells |
| TNNC1 | listed | none found | rank 112 (logFC) | 15%, 2nd; Brunners Gland Cells higher (21%) | unsupported; weak and not specific |

- The CL term CL:0002279 *type L enteroendocrine cell* fits the literature for PYY, GCG and INSL5. The mapping looks right, taking the annotation at face value.
- The CAP rationale says "PYY alone is enough to identify". This dataset does not bear that out. PYY and GCG are both detected more often in EEC N than in EEC L. The literature explains why: L, I and N cells share a lineage, and L cells in the small intestine carry NTS and other hormone transcripts (Habib 2012, mouse). The rationale could be reworded to say PYY and GCG together, with INSL5 for colonic L cells.
- INSL5 is the only marker most detected in this label. It is a distal marker, so it will miss ileal L cells.
- TNNC1 has no literature support and is weak here. It could be dropped from the CAP marker list, or kept with a note that it is from the authors' table only.
- NTS could be added as a negative marker to separate EEC L from EEC N. Its detection in this label has not been checked.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0002279 *type L enteroendocrine cell*
- **Parents:** CL:0000167 *peptide hormone secreting cell*; CL:1001516 *intestinal enteroendocrine cell*
- **Against CAP:** No change. The CAP term is still the best match. The definition gained "This is a transcriptomically distinct type" in this release.
- **Definition:** "A enteroendocrine cell type that is numerous in ileum, present in jejunum and large intestine, few in duodenum. This cell type produces glucagon-like immunoreactants (glicentin, glucagon-37, glucagon-29, GLP-1 and -2) and PYY.This is a transcriptomically distinct type."
- **Genes named in the definition:** None by symbol; it names GLP-1, GLP-2 and PYY as products, matching the CAP markers GCG and PYY.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** PYY, GCG, INSL5
- **none found:** TNNC1

## Gaps

- No paper was found for TNNC1 in enteroendocrine cells. Human single-cell atlas figures and supplementary tables were not checked.
- Hickey et al. 2023 figures (INSL5+ L cells) have not been checked, as ASTA does not index them.
- NTS detection in EEC L and EEC N has not been measured.
- The split of EEC L cells by gut region (ileum vs colon) in this dataset has not been checked.
