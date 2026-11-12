# EEC N: marker evidence

**Status:** in progress

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC N", CAP label 951575, 593 cells
- **CAP term:** CL:0002280 *type N enteroendocrine cell*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | NTS, CHGA, PCSK1 |
| marker genes | NTS |
| negative markers | none |
| rationale | "NTS alone is enough to identify" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) › N Cells (NTS+) › EEC N |
| `hgca_celltype_v0` | EEC N Cells |
| Markers | NTS |
| Negative markers | none given |
| CL term | CL:0002280 type N enteroendocrine cell |
| approvals | two 👍 |
| comment | "AA - added" |

The parent "Enteroendocrine Cells (EEC)" row lists CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2 and SLC4A4. JC comments there that a ghrelin/motilin+ subset is missing. CHGA is therefore an authors' marker for all EECs, not for N cells. PCSK1 is not in the authors' table at all (the parent row has PCSK1N, a different gene).

The CAP marker gene list (NTS) matches this table. CHGA and PCSK1 were added as canonical markers on CAP. The table cites no papers for any of them.

## HGCA preprint text

The preprint's main text names "EEC N" once, in a list. Enteroendocrine cells "were subdivided into five peptide-defined populations (EEC L, EEC N, Enterochromaffin, EEC S, and EEC progenitors)". It does not mention NTS, CHGA or PCSK1.

## Literature (ASTA)

_Searching..._

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label by CAP (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| NTS | 51 | 6 | 94.1 | 1/27 | Enteroendocrine Cells (EEC) 56% |
| CHGA | 86 | 16 | 83.3 | 3/27 | EEC Enterochromaffin (EC) 100%; EEC L 87% |
| PCSK1 | 66 | 26 | 76.9 | 2/27 | EEC Enterochromaffin (EC) 88% |

## Summary

_To follow._
