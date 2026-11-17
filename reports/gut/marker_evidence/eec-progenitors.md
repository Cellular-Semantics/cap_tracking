# EEC Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC Progenitors", CAP label 951568, 546 cells
- **CAP term:** CL:4052006 *intestinal enteroendocrine progenitor*
- **Best term in CL v2026-11-13:** CL:4052006 *intestinal enteroendocrine progenitor*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | NEUROG3, DLL1 |
| marker genes | NEUROG3 |
| negative markers | none |
| rationale | "NEUROG3 expression identifies EEC subclusters that are just starting their differentiation away from secretory progenitor / epithstem identity towards EEC subtypes" |
| rationale DOIs | 10.1038/s41467-021-27901-5 |

DLL1 is a canonical marker on CAP but is not in the marker gene list.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) › EEC Progenitor › EEC Progenitors |
| `hgca_celltype_v0` | EEC Progenitor |
| Markers | NEUROG3 |
| Negative markers | none given |
| CL term | CL:4052006 intestinal enteroendocrine progenitor |
| approvals | two 👍 |
| comment | "AA -added" |
| CL note | "Add new term: ECC progenitor https://github.com/obophenotype/cell-ontology/issues/2586" |

The parent "Enteroendocrine Cells (EEC)" row (CL:0000164 enteroendocrine cell) lists CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2 and SLC4A4. On that row JC writes: "Missing Ghrelin/Motilin+ subset which makes up a significant number of proximal EECs".

The table lists NEUROG3 only. DLL1 is not in the table; it was added on CAP. The table cites no papers for either marker.

## HGCA preprint text

The preprint's main text never mentions "EEC progenitors", NEUROG3 or DLL1.

## Literature (ASTA)

### NEUROG3: direct support (mouse, and human organoids)

1. **Li et al. 2011**, "Basic helix loop helix transcription factors and enteroendocrine cell differentiation", *Diabetes, Obesity and Metabolism*. DOI 10.1111/j.1463-1326.2011.01438.x, PMC3467197, PMID 21824251. Abstract (a review, mostly of mouse work):
   > "Neurog3 expression represents the earliest stage of enteroendocrine differentiation and in its absence enteroendocrine cells fail to develop. Subsequent expression of NeuroD appears to represent a later stage of differentiation for maturing enteroendocrine cells."
2. **Li et al. 2020**, "Reduced Neurog3 Gene Dosage Shifts Enteroendocrine Progenitor Towards Goblet Cell Lineage in the Mouse Intestine", *Cellular and Molecular Gastroenterology and Hepatology*. DOI 10.1016/j.jcmgh.2020.08.006, PMC7788244, PMID 32822913. Abstract (mouse):
   > "Transient expression of Neurog3 commits intestinal secretory progenitors to become enteroendocrine-biased progenitors and hence drive enteroendocrine differentiation. Loss of Neurog3 in mouse resulted in the depletion of intestinal enteroendocrine cells (EECs) and an increase in goblet cells."

   The same paper notes, in the Discussion, that "Neurog3cre:ROSA EGFP progenitor cells give rise not only to endocrine cells, but also ectopically to goblet and Paneth cells". So NEUROG3+ cells are not all committed to EEC fate.
3. **Spence et al. 2010**, "Directed differentiation of human pluripotent stem cells into intestinal tissue in vitro", *Nature*. DOI 10.1038/nature09691, PMC3033971, PMID 21151107. Body text (human stem-cell-derived organoids):
   > "NEUROG3 mRNA levels were knocked down by 63% and this resulted in a 90% reduction in the number of enteroendocrine cells … demonstrating that intestinal enteroendocrine cell development is highly dependent on NEUROG3 expression."
4. The CAP rationale cites **Zeve et al. 2022**, "Robust differentiation of human enteroendocrine cells from intestinal stem cells", *Nat Commun*. DOI 10.1038/s41467-021-27901-5, PMC8752608, PMID 35017529. ASTA confirmed the paper; no snippet from it came up in two NEUROG3 searches, so its exact wording was not checked here.

No paper found in the ASTA index names a NEUROG3+ EEC progenitor cluster in adult human gut tissue single-cell data. Such clusters may be shown in figures, which ASTA does not index. Two searches were run.

### DLL1: indirect support only (mouse)

1. **van Es et al. 2012**, "Dll1 marks early secretory progenitors in gut crypts that can revert to stem cells upon tissue damage", *Nature Cell Biology*. DOI 10.1038/ncb2581, PMC3789123, PMID 23000963. Abstract (mouse):
   > "The Notch ligand Dll1 is expressed by a subset of immediate stem cell daughters. Lineage tracing in Dll1GFP–ires–CreERT2 knock-in mice reveals that single Dll1high cells generate small, short-lived clones containing all four secretory cell types."

   This places DLL1 in the shared secretory progenitor, upstream of the EEC branch. It is not specific to EEC progenitors.
2. **Shimizu et al. 2014**, "Distinct expression patterns of Notch ligands, Dll1 and Dll4, in normal and inflamed mice intestine", *PeerJ*. DOI 10.7717/peerj.370, PMC4017886, PMID 24860699. Results, section "Dll1+ve and Dll4+ve IECs represent distinct populations of secretory lineage cells in the small intestine and in the colon" (mouse):
   > "In the small intestine, both Dll1+ve and Dll4+ve goblet cells were clearly present (Fig. 4A). Also, a few number of Dll4+ve enteroendocrine cells were found (Table S1). However, enteroendocrine cells that are positive for Dll1, or tuft cells that are positive for either Dll1 or Dll4, were never observed."

   This is protein staining of mature cells, so it does not rule out DLL1 in EEC progenitors. It does show DLL1 sits with goblet cells as much as with the EEC line.
3. No paper in the ASTA index was found naming DLL1 as a marker of NEUROG3+ EEC progenitors in human gut. Two searches were run.


## This dataset: DE and expression

- DE is vs-rest, computed on demand on CAP for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| NEUROG3 | 1 | 141 | 42.9 | 1/27 | EEC L 6% |
| DLL1 | not in top 200 | not in top 200 | 26.0 | 5/27 | Goblet Cells 44%; Paneth Cells 37%; Mature Goblet Cells 36% (+1 more) |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| NEUROG3 | listed | direct: Li 2011 review, Li 2020 (mouse); Spence 2010 (human organoids) | rank 1 (logFC) | 43%, 1st; next EEC L 6% | well supported and specific in this dataset |
| DLL1 | not listed | indirect: early secretory progenitor in mouse (van Es 2012); not seen in mature EECs (Shimizu 2014) | not in top 200 | 26%, 5th; Goblet Cells 44% | weak; marks secretory progenitors in general, not EEC progenitors |

- NEUROG3 is the textbook marker of EEC progenitors. It is the top logFC gene for this label and is rarely detected elsewhere. It is a good anchor for CL:4052006.
- DLL1 is not in the authors' table and not in the CAP marker gene list, yet it is a canonical marker on CAP. In this dataset it is higher in Goblet Cells, Paneth Cells and Mature Goblet Cells. Consider dropping it from the canonical markers, or keeping it only with a note that it marks the wider secretory progenitor pool.
- Mouse lineage tracing shows some NEUROG3+ cells become goblet or Paneth cells (Li 2020). So a NEUROG3+ cluster may hold some cells that are not yet committed to EEC fate.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:4052006 *intestinal enteroendocrine progenitor*
- **Parents:** CL:0002563 *intestinal epithelial cell*; CL:0019043 *gut epithelial progenitor cell*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "An epithelial cell that is part of the crypt of Lieberkuhn, originating from intestinal stem cells and giving rise to enteroendocrine cells (EECs). In mouse and human, this cell can be characterized by the expression of Neurog3, and has the ability to proliferate and differentiate into multiple EEC subtypes. Its proliferative potential contributes to crypt growth, distinguishing it from fully differentiated EECs."
- **Genes named in the definition:** NEUROG3. Direct support (mouse, human organoids); 43% detected here against 6% in the next label.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** NEUROG3
- **indirect:** DLL1

## Gaps

- The CAP rationale paper, Zeve et al. 2022, was confirmed in ASTA but no quote from it was found. Its wording on NEUROG3 has not been checked.
- No human primary-tissue single-cell paper naming a NEUROG3+ EEC progenitor cluster was found in ASTA text. Such clusters are often shown only in figures, which ASTA does not index.
- The authors' CL note links cell-ontology issue #2586 ("Add new term: ECC progenitor"). Its status has not been checked here.
