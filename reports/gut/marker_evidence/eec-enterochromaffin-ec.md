# EEC Enterochromaffin (EC): marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC Enterochromaffin (EC)", CAP label 951573, 956 cells
- **CAP term:** CL:0000577 *type EC enteroendocrine cell*
- **Best term in CL v2026-11-13:** CL:0000577 *type EC enteroendocrine cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | TPH1, CHGA, TAC1 |
| marker genes | CHGA, TPH1, GULP1, IGFBP3 |
| negative markers | none |
| rationale | "EEC which produce primarily TPH1 and CHGA. TPH1 differentiates from broader EEC label" |
| rationale DOIs | none |

TAC1 is a canonical marker but is not in the marker gene list. GULP1 and IGFBP3 are in the marker gene list but are not canonical.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) › Enterochromaffin Cells › EEC Enterochromaffin (EC) |
| `hgca_celltype_v0` | EEC Enterochromaffin Cells |
| Markers | CHGA, TPH1, GULP1, IGFBP3 |
| Negative markers | none given |
| CL term | CL:0000577 type EC enteroendocrine cell |
| approvals | two 👍 |
| comment | "VG: CHGA, shared by L cells too" |

On the parent "Enteroendocrine Cells (EEC)" row (CL:0000164 enteroendocrine cell), the markers are CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2, SLC4A4. JC comments that a ghrelin/motilin+ subset (X and M cells) is missing.

The CAP marker genes match this table exactly. CAP adds TAC1 as a canonical marker; the table does not list it. The table cites no papers for these markers.

## HGCA preprint text

The preprint's main text never mentions "enterochromaffin" or any of TPH1, CHGA, TAC1, GULP1 or IGFBP3 (no matching sentences were found).

## Literature (ASTA)

### TPH1: direct support (human and mouse)

1. **Alcaino et al. 2025**, "Mechanisms of Activation and Serotonin Release From Human Enterochromaffin Cells", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2025.101610, PMC12547937, PMID 40812684. Section "Development and Characterization of TPH1-Venus+ EC Cells From Human Duodenal Organoids":
   > "To selectively label 5-HT-releasing human EC cells, we generated duodenal organoids from patient-derived biopsies and used CRISPR-Cas9-mediated HDR to express the yellow fluorescent protein Venus under the control of the TPH1 promoter ... immunostained using antibodies against green fluorescent protein/Venus, 5-HT, and chromogranin A (Figure 1C), which confirmed specific expression of Venus in cells staining positive for 5-HT and chromogranin A."

   Human, organoid.
2. **Kidd et al. 2008**, "IL1 β- and LPS-induced serotonin secretion is increased in EC cells derived from Crohn's disease", *Neurogastroenterol Motil*. DOI 10.1111/j.1365-2982.2008.01210.x, PMC4040949, PMID 19019013. Section "Isolation of a pure preparation of Crohn's EC cells":
   > "99.6 ± 1.7% cells were Chromogranin A-positive and 98 ± 1.4% Tph-1 positive, indicating that the methodology produced cells of neuroendocrine origin (CgA positive) and an EC cell phenotype (Tph-1 positive)."

   Human colon, sorted cells.
3. **Kilik et al. 2021**, "Maturation of human intestinal epithelium from pluripotency in vitro", *bioRxiv* preprint. DOI 10.1101/2021.09.24.460132. Article text:
   > "we observed substantial diversity in the enteroendocrine lineage, capturing precursors (c6; NEUROG3+), enterochromaffin (c7; EC; TPH1+), delta cells (c8; SST+), X cells (c9; GHRL+)"

   Human, PSC-derived organoids, single-cell RNA-seq.
4. **Hickey et al. 2023**, "Organization of the human intestine at single-cell resolution", *Nature*. DOI 10.1038/s41586-023-05915-x, PMC10356619, PMID 37468586. Article text:
   > "We identified many known subtypes of enteroendocrine cells, including D cells (SST high ), I cells (CCK high ), K cells (GIP high ), Mo cells (MLN high ), S cells (SCT high ), L cells (GCG high and PYY high ) and enterochromaffin cells (TPH1 high )."

   Human, primary tissue across eight intestinal regions, single-cell RNA-seq. The marker genes behind this are shown in Extended Data Fig. 6g,h, which ASTA does not index.
5. Mouse: **Tsakmaki et al. 2019**, "ISX-9 manipulates endocrine progenitor fate revealing conserved intestinal lineages in mouse and human", *bioRxiv* preprint, DOI 10.1101/787788. Results: "TPH1 is the rate limiting enzyme for peripheral serotonin (5-HT) production"; they list Tac1, Tph1 and ChgA as enterochromaffin markers (see TAC1 below).

### CHGA: direct support, but not specific to EC cells (human)

1. **Alcaino et al. 2025** (above): TPH1-Venus+ human EC cells were found "staining positive for 5-HT and chromogranin A".
2. **Kidd et al. 2008** (above): sorted human colonic EC cells were "99.6 ± 1.7% ... Chromogranin A-positive".
3. CHGA is a pan-enteroendocrine marker, not an EC-only one. Kidd et al. use it as the marker of "neuroendocrine origin (CgA positive)" and Tph-1 as the marker of "an EC cell phenotype". **Smith et al. 2024**, "Single‐cell transcriptomics of human organoid‐derived enteroendocrine cell populations from the small intestine", *J Physiol*, DOI 10.1113/JP287463, PMC7617304, PMID 39639676, purified all human EEC types using the CHGA promoter. Abstract:
   > "Organoids derived from human duodenum and ileum were genetically modified using CRISPR‐Cas9 to express the fluorescent protein Venus driven by the chromogranin‐A promoter. Fluorescent cells from CHGA‐Venus organoids were purified by flow cytometry and analysed by 10X single‐cell RNA sequencing. Cluster analysis separated EEC populations"

   This agrees with the reviewer comment in the authors' table ("CHGA, shared by L cells too") and with our expression data. No separate CHGA search was run; the TPH1 searches already returned this evidence.

### TAC1: direct support (human and mouse)

1. **Alcaino et al. 2025** (above), same section:
   > "In addition to TPH1, the fluorescently labeled cells were enriched for the expression of other gut hormones, such as the expected TAC1, a known EC cell peptide precursor, and also for peptide YY (PYY), SST, and cholecystokinin (CCK) (Figure 1H)."

   Human duodenal organoid EC cells, bulk RNA-seq of sorted cells.
2. **Kidd et al. 2008** (above): human colonic EC cell preparations were "positive for the 5HT transporter SERT, substance P, guanylin and neurotensin". Substance P is a TAC1 product; the paper names the peptide, not the gene.
3. Mouse: **Tsakmaki et al. 2019** (above) list "enterochromaffin cells (Tachykinin Precursor 1 (Tac1), tryptophan hydroxylase 1 (Tph1) and chromogranin A, (ChgA))".

TAC1 marks a subset of EC cells, so low detection in this label (19%) is not surprising. No paper found here explains why it is higher in EEC N.

### GULP1: none found

Two searches ("GULP1 enterochromaffin cells"; "GULP1 enteroendocrine cell marker single-cell intestine") found no text linking GULP1 to EC cells or to any enteroendocrine cell. If it was picked up in a single-cell paper, it may be in a supplementary table or figure, which ASTA does not index.

### IGFBP3: none found

Two searches ("IGFBP3 enterochromaffin cells"; "IGFBP3 expressed in enteroendocrine cells single-cell intestine") found no text linking IGFBP3 to EC cells or to any enteroendocrine cell. The hits were general reviews and atlases of enteroendocrine cells that did not name IGFBP3 in the indexed text. It may sit in a supplementary table or figure, which ASTA does not index.

## This dataset: DE and expression

- DE is vs-rest, computed on demand on CAP for this label (ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| TPH1 | 33 | 2 | 98.0 | 1/27 | EEC S 41% |
| CHGA | 32 | 1 | 99.8 | 1/27 | EEC L 87%; EEC N 83%; EEC S 82% |
| TAC1 | 94 | not ranked | 19.4 | 2/27 | EEC N 44% |
| GULP1 | not ranked | not ranked | 55.2 | 1/27 | Villus Tip Enterocytes 41% |
| IGFBP3 | 35 | 24 | 77.3 | 1/27 | EEC S 36% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| TPH1 | listed | direct, human and mouse: Alcaino 2025; Kidd 2008; Kilik 2021; Hickey 2023 | rank 2 (score) | 98%, 1st; next EEC S 41% | supported; the defining EC marker |
| CHGA | listed; reviewer: "shared by L cells too" | direct, human, but pan-EEC: Alcaino 2025; Kidd 2008; Smith 2024 | rank 1 (score) | 100%, 1st; EEC L 87%, EEC N 83%, EEC S 82% | supported for EEC identity; not specific to EC |
| TAC1 | not listed | direct, human and mouse: Alcaino 2025; Tsakmaki 2019 (mouse); Kidd 2008 (substance P) | rank 94 (logFC) | 19%, 2nd; EEC N 44% | known EC gene but weak here; higher in EEC N |
| GULP1 | listed | none found | not ranked | 55%, 1st; next Villus Tip Enterocytes 41% | data-driven only; no literature support |
| IGFBP3 | listed | none found | rank 24 (score) | 77%, 1st; next EEC S 36% | data-driven only; no literature support |

- TPH1 is the marker that separates this label from other EECs. Both the literature and our data back it. This fits the CAP rationale.
- CHGA is right for an EEC, but it does not pick out EC cells. The authors' reviewer says the same.
- TAC1 is a known EC gene, but it is detected in only 19% of this label and more in EEC N. It is a weak marker for this label in this dataset. It is canonical on CAP but not in the authors' table.
- GULP1 and IGFBP3 come from the data. Both are most detected in this label. No paper found names either one for EC cells.
- The CL term (CL:0000577 type EC enteroendocrine cell) fits the TPH1 evidence. The mapping was not checked further here.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0000577 *type EC enteroendocrine cell*
- **Parents:** CL:0000164 *enteroendocrine cell*; CL:0000166 *chromaffin cell*; CL:0000458 *serotonin secreting cell*; CL:0000506 *enkephalin secreting cell*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "A subtype of enteroendocrine cells found in the gastrointestinal mucosa, particularly in the glands of pyloric antrum; duodenum; and ileum. These cell type secretes serotonin and some neurotransmitters including enkephalins and substance P. Their secretory granules stain readily with silver (argentaffin stain)."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** TPH1, CHGA, TAC1
- **none found:** GULP1, IGFBP3

## Gaps

- GULP1 and IGFBP3 have no literature support in the ASTA index. Supplementary tables and figures of single-cell EEC atlases (e.g. Hickey 2023 Extended Data Fig. 6) have not been checked.
- Tsakmaki 2019 and Kilik 2021 are preprints; their published versions were not looked up.
- No source was found for why TAC1 is detected more in EEC N than in this label.
