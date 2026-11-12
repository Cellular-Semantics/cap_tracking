# Tuft Progenitors: marker evidence

**Status:** in progress

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Tuft Progenitors", CAP label 951569, 686 cells
- **CAP term:** CL:0002204 *tuft cell*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | POU2F3, STMN1 |
| marker genes | POU2F3, STMN1 |
| negative markers | none |
| synonyms | tuft progenitor cells, tuft cell progenitors |
| rationale | "Tuft cells that have lineage defining markers separating them from early secretory lineage progenitors but show clear expression of Tuft markers POU2F3" |
| rationale DOIs | none |
| ontology assessment | "HGCA supports additional intermediate cell states between secretory progenitors and mature tuft cells" |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Tuft Cells › Tuft Progenitors |
| `hgca_celltype_v0` | Secretory Tuft Cells |
| Markers | POU2F3, TRPM5, STMN, MKI67 |
| Negative markers | none given |
| CL term | none given on this row |
| approvals | none recorded |
| comment | none |

The parent "Tuft Cells" row lists POU2F3, SH2D6, LRMP (IRAG2), TRPM5, SOX4, CD24 and SPIB. It has three 👍 and maps to CL:0019032 *intestinal tuft cell*. In v0, both Tuft Progenitors and Tuft Cells were one label, "Secretory Tuft Cells".

The CAP markers are a subset of this table. "STMN" in the table is read as STMN1. CAP drops TRPM5 and MKI67. The table cites no papers for these markers.

Note: CAP maps this label to CL:0002204 *tuft cell*, while the authors map the parent Tuft Cells row to the more specific CL:0019032 *intestinal tuft cell*.

## HGCA preprint text

The preprint's main text has no sentence that mentions "tuft progenitors", POU2F3 or STMN1 (none were found in the extracted sentences).

## Literature (ASTA)

### POU2F3: direct support for tuft cells; not specific to a progenitor state

1. **Gerbe et al. 2016**, "Intestinal epithelial tuft cells regulate type 2 mucosal responses required for expulsion of helminth parasites", *Nature*. DOI 10.1038/nature16527, PMC7614903, PMID 26762460. Mouse. Main text:
   > "Pou2f3 represents the first identified transcription factor that is specifically required to specify the tuft cell lineage in the intestinal epithelium, analogously to Sox9 for Paneth 20,21 and Ngn3 for enteroendocrine 22 cell lineages."

   The same section says: "Pou2f3 −/− mice completely lacked tuft cells".
2. **Huang et al. 2024**, "Tuft cells act as regenerative stem cells in the human intestine", *Nature*. DOI 10.1038/s41586-024-07952-6, PMC11499303, PMID 39358509. Human. Abstract:
   > "we identify four distinct human tuft cell states, two of which overlap with their murine counterparts. … tuft cell numbers rapidly increase on interleukin-4 (IL-4) and IL-13 exposure … This occurs through proliferation of pre-existing tuft cells, rather than through increased de novo generation from stem cells. Indeed, proliferative tuft cells occur in vivo both in fetal and in adult human intestine."

   This is the closest human evidence for a dividing tuft population like this label. The abstract does not name the markers of each state; they are likely in the figures, which ASTA does not index.
3. **Bomidi et al. 2026**, "Inducible POU Class 2 Homeobox 3 Expression in Human Intestinal Organoids as a Model of Human Tuft Cells", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2026.101784, PMC13196542, PMID 41956399. Human organoids. Main text:
   > "They express genes canonically associated with taste signaling such as CHAT, TRPM5, and POU Class 2 Homeobox 3 (POU2F3). 1 OU2F3 plays a role in cell fate specification of tuft cells and is essential for tuft cell differentiation."

   Forcing POU2F3 on in organoids gave cells with "classic tuft morphology and ultrastructure".
4. Related tissue, for context only: **Shah et al. 2025**, "Single cell profiling of human airway identifies tuft-ionocyte progenitor cells displaying cytokine-dependent differentiation bias in vitro", *Nat Commun*. DOI 10.1038/s41467-025-60441-w, PMC12137820, PMID 40467553. Human airway, not gut. Section "The type 2 cytokines IL-13 and IL-4 induce mature tuft cell differentiation":
   > "These included cycling POU2F3 + progenitor cells enriched for markers of active proliferation (Fig. 4E-L) and non-cycling POU2F3 + progenitor cells that express ASCL2, POU2F3, and FOXI1"

   This shows a cycling POU2F3+ progenitor exists in another human epithelium.

POU2F3 marks the whole tuft lineage. It does not, on its own, separate progenitors from mature tuft cells. In this dataset it is detected in more Tuft Cells (88%) than Tuft Progenitors (59%).

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| POU2F3 | 27 | 18 | 59.0 | 2/27 | Tuft Cells 88% |
| STMN1 | 148 | 67 | 54.5 | 8/27 | Transiently Amplifying Cells (TA) 90%; EEC Progenitors 89%; Secretory Progenitors 85% (+4 more) |

## Summary

_To be written after the literature search._

## Gaps

_To be written._
