# EEC Enterochromaffin (EC): marker evidence

**Status:** in progress

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC Enterochromaffin (EC)", CAP label 951573, 956 cells
- **CAP term:** CL:0000577 *type EC enteroendocrine cell*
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

1. **Alcaino et al.**, "Mechanisms of Activation and Serotonin Release From Human Enterochromaffin Cells" (ASTA CorpusId 277150354; open access copy PMC12547937 per ASTA). Section "Development and Characterization of TPH1-Venus+ EC Cells From Human Duodenal Organoids":
   > "To selectively label 5-HT-releasing human EC cells, we generated duodenal organoids from patient-derived biopsies and used CRISPR-Cas9-mediated HDR to express the yellow fluorescent protein Venus under the control of the TPH1 promoter ... immunostained using antibodies against green fluorescent protein/Venus, 5-HT, and chromogranin A (Figure 1C), which confirmed specific expression of Venus in cells staining positive for 5-HT and chromogranin A."

   Human, organoid.
2. **Kidd et al.**, "IL1 β- and LPS-induced serotonin secretion is increased in EC cells derived from Crohn's disease" (ASTA CorpusId 22042695; PMC4040949 per ASTA). Section "Isolation of a pure preparation of Crohn's EC cells":
   > "99.6 ± 1.7% cells were Chromogranin A-positive and 98 ± 1.4% Tph-1 positive, indicating that the methodology produced cells of neuroendocrine origin (CgA positive) and an EC cell phenotype (Tph-1 positive)."

   Human colon, sorted cells.
3. **Kilik et al.**, "Maturation of human intestinal epithelium from pluripotency in vitro" (ASTA CorpusId 237945843; bioRxiv preprint DOI 10.1101/2021.09.24.460132 per ASTA):
   > "we observed substantial diversity in the enteroendocrine lineage, capturing precursors (c6; NEUROG3+), enterochromaffin (c7; EC; TPH1+), delta cells (c8; SST+), X cells (c9; GHRL+)"

   Human, PSC-derived organoids, single-cell RNA-seq.
4. Mouse: Tsakmaki et al. (ASTA CorpusId 204163504, bioRxiv DOI 10.1101/787788) state "TPH1 is the rate limiting enzyme for peripheral serotonin (5-HT) production" and list Tac1, Tph1 and ChgA as enterochromaffin markers (Results).

5. **Hickey et al.**, "Organization of the human intestine at single-cell resolution" (ASTA CorpusId 259977359; PMC10356619 per ASTA). Article text:
   > "We identified many known subtypes of enteroendocrine cells, including D cells (SST high ), I cells (CCK high ), K cells (GIP high ), Mo cells (MLN high ), S cells (SCT high ), L cells (GCG high and PYY high ) and enterochromaffin cells (TPH1 high )."

   Human, primary tissue across eight intestinal regions, single-cell RNA-seq. The marker genes behind this are shown in Extended Data Fig. 6g,h, which ASTA does not index.

### CHGA: direct support, but not specific to EC cells (human)

1. **Alcaino et al.** (above): TPH1-Venus+ human EC cells "staining positive for 5-HT and chromogranin A".
2. **Kidd et al.** (above): sorted human colonic EC cells were "99.6 ± 1.7% ... Chromogranin A-positive".
3. CHGA is a pan-enteroendocrine marker, not an EC-only one. Kidd et al. use it as the marker of "neuroendocrine origin (CgA positive)" and Tph-1 as the marker of "an EC cell phenotype". Smith et al. (ASTA CorpusId 274527258, "Single‐cell transcriptomics of human organoid‐derived enteroendocrine cell populations from the small intestine", PMC7617304 per ASTA) purified all human EEC types using the CHGA promoter (abstract):
   > "Organoids derived from human duodenum and ileum were genetically modified using CRISPR‐Cas9 to express the fluorescent protein Venus driven by the chromogranin‐A promoter. Fluorescent cells from CHGA‐Venus organoids were purified by flow cytometry and analysed by 10X single‐cell RNA sequencing. Cluster analysis separated EEC populations"

   This agrees with the reviewer comment in the authors' table ("CHGA, shared by L cells too") and with our expression data. No separate CHGA search was run; the TPH1 searches already returned this evidence.

### TAC1: direct support (human and mouse)

1. **Alcaino et al.** (above), same section:
   > "In addition to TPH1, the fluorescently labeled cells were enriched for the expression of other gut hormones, such as the expected TAC1, a known EC cell peptide precursor, and also for peptide YY (PYY), SST, and cholecystokinin (CCK) (Figure 1H)."

   Human duodenal organoid EC cells, bulk RNA-seq of sorted cells.
2. **Kidd et al.** (above): human colonic EC cell preparations were "positive for the 5HT transporter SERT, substance P, guanylin and neurotensin". Substance P is a TAC1 product; the paper names the peptide, not the gene.
3. Mouse: Tsakmaki et al. (above) list "enterochromaffin cells (Tachykinin Precursor 1 (Tac1), tryptophan hydroxylase 1 (Tph1) and chromogranin A, (ChgA))".

TAC1 marks a subset of EC cells, so low detection in this label (19%) is not surprising. No paper found here explains why it is higher in EEC N.

### GULP1: none found

Two searches ("GULP1 enterochromaffin cells"; "GULP1 enteroendocrine cell marker single-cell intestine") found no text linking GULP1 to EC cells or to any enteroendocrine cell. If it was picked up in a single-cell paper, it may be in a supplementary table or figure, which ASTA does not index.

_Venue, year and PMID for these papers still to be confirmed with get_paper_batch; the first ASTA lookup timed out._

_Searching remaining markers..._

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

_To be written after the literature search._

## Gaps

_To be written._
