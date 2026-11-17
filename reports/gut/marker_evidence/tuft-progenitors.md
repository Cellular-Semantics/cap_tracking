# Tuft Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Tuft Progenitors", CAP label 951569, 686 cells
- **CAP term:** CL:0002204 *tuft cell*
- **Best term in CL v2026-11-13:** CL:0019047 *immature intestinal tuft cell*. See [below](#best-term-in-cl-v2026-11-13).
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
| approvals | none on this row |
| comment | none |

The parent "Tuft Cells" row lists POU2F3, SH2D6, LRMP (IRAG2), TRPM5, SOX4, CD24 and SPIB, with three 👍. It maps to CL:0019032 *intestinal tuft cell*. CAP maps this label to the broader CL:0002204 *tuft cell* instead.

The CAP markers are a subset of this table. "STMN" in the table is read as STMN1. TRPM5 and MKI67 are in the table but not on CAP. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "tuft progenitors", POU2F3 or STMN1.

## Literature (ASTA)

### POU2F3: direct support for tuft cells; not specific to progenitors

1. **Gerbe et al. 2016**, "Intestinal epithelial tuft cells regulate type 2 mucosal responses required for expulsion of helminth parasites", *Nature*. DOI 10.1038/nature16527, PMC7614903, PMID 26762460. Mouse. Section "Letter reSeArCH" (main text):
   > "Pou2f3 represents the first identified transcription factor that is specifically required to specify the tuft cell lineage in the intestinal epithelium, analogously to Sox9 for Paneth 20,21 and Ngn3 for enteroendocrine 22 cell lineages."

   And: "Expectedly, Pou2f3 −/− mice completely lacked tuft cells".
2. **Huang et al. 2024**, "Tuft cells act as regenerative stem cells in the human intestine", *Nature*. DOI 10.1038/s41586-024-07952-6, PMC11499303, PMID 39358509. Human organoids and primary tissue. Section "IL-4 shifts tuft cell substate balance":
   > "we observed that POU2F3 and the Wnt-signal transducer TCF7 are essential for tuft cell development (Fig. 2f and Extended Data Fig. 5e). Accordingly, POU2F3 colocalized with AVIL in sections of organoids generated from small and large intestines, as well as at the transcript and protein levels in primary intestinal tissue"

   The bioRxiv version of the same paper (section "IL-4 signaling shifts the balance in tuft cell subtypes/states") lists POU2F3 in the "tuft cell core gene expression program" shared by all four human tuft clusters. The abstract also says "proliferative tuft cells occur in vivo both in fetal and in adult human intestine".
3. **Bomidi et al. 2026**, "Inducible POU Class 2 Homeobox 3 Expression in Human Intestinal Organoids as a Model of Human Tuft Cells", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2026.101784, PMC13196542, PMID 41956399. Human organoids. Main text (no section name in ASTA):
   > "OU2F3 plays a role in cell fate specification of tuft cells and is essential for tuft cell differentiation."

   (The quote is verbatim from ASTA, including the dropped "P".)

None of these papers names POU2F3 as a marker of tuft progenitors as opposed to mature tuft cells. It marks the whole lineage. Two searches were run.

**Added 2026-11-17.** A search restricted to Gerbe et al. 2016 (PMID 26762460) found a passage on early tuft cells in the crypt (mouse). ASTA's snippet starts mid-sentence, so the subject of the first clause is cut off:
> "were found at the base of crypts, probably representing early differentiating tuft cells since villus Pou2f3 + cells always co-express Gfi1b and Dclk1. Following infection, the percentage of proliferating tuft cells in crypts increased from 13 ± 5.6% to 24 ± 14.9% (P = 0.035)"

This is the closest primary support found for this label, in mouse:
- POU2F3+ tuft cells exist at the crypt base and are described as early differentiating.
- About 13% of crypt tuft cells are proliferating at steady state.
- Villus POU2F3+ cells "always co-express Gfi1b and Dclk1", which implies the crypt-base cells may not.

The paper does not mention TRPM5 or LRMP in this context, and it does not mention STMN1.

### STMN1: none found for tuft cells

1. No paper in the ASTA index was found naming STMN1 as a marker of tuft cells or tuft progenitors, in human or mouse. Three searches were run, one restricted to the three main tuft-cell single-cell papers (Haber et al. 2017, *Nature*, DOI 10.1038/nature24489, PMC6022292, PMID 29144463; Buissant des Amorie et al. 2025; Huang et al. 2024).
2. Related support for a proliferating tuft precursor, without STMN1: **Buissant des Amorie et al. 2025**, "Intestinal tuft cell subtypes represent successive stages of maturation driven by crypt-villus signaling gradients", *Nat Commun*. DOI 10.1038/s41467-025-61878-9, PMC12284190, PMID 40695798. Mouse small intestine. Section "Gradual Chat expression marks a continuum of zonated tuft cell states on the crypt-villus axis":
   > "The third and smallest cluster robustly expressed general tuft cell markers such as Dclk1, Trpm5 and Avil, but did not show strong expression of genes related to tuft cell chemosensory or immunological function such as Sucnr1, Chat, and Il25 (Fig. 1c). … we observed high expression of proliferation markers Mcm2, Mki67, Top2a and Pcna (Fig. 1c) … Collectively, these data suggest that the third cluster represents immature earlystate tuft precursors (tuft-p)."

   Their Discussion adds: "single marker genes specific to the tuft-p cells were not identified."
3. Second-hand: **Li et al. 2022**, "The critical roles and therapeutic implications of tuft cells in cancer", *Front Pharmacol*. DOI 10.3389/fphar.2022.1047188, PMC9780677, PMID 36569325. Review. Section "Heterogeneity of tuft cells":
   > "tuft cells were clustered into four subsets including two representing progenitors (early and late) and two representing mature cells (tuft-1 and tuft-2) (Haber et al., 2017)."

   The genes behind Haber's early and late tuft progenitor clusters are likely in a figure, which ASTA does not index.
4. Outside the intestine: **Huebner et al. 2023**, "Dissection of gastric homeostasis in vivo facilitates permanent capture of isthmus stem cells in vitro", *Nat Cell Biol*. DOI 10.1038/s41556-022-01079-4, PMC13528691, PMID 36717627. Mouse stomach. Section "Co-existence of two distinct stem cell populations":
   > "Stmn1 expression largely overlapped with Mki67 expression in the corpus"

   This fits STMN1 being a general proliferation gene, not a tuft gene.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| POU2F3 | 27 | 18 | 59.0 | 2/27 | Tuft Cells 88% |
| STMN1 | 148 | 67 | 54.5 | 8/27 | Transiently Amplifying Cells (TA) 90%; EEC Progenitors 89%; Secretory Progenitors 85% (+4 more) |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| POU2F3 | listed (and on parent Tuft Cells row) | direct: tuft lineage, mouse (Gerbe 2016) and human (Huang 2024; Bomidi 2026) | rank 27 (logFC) | 59%, 2nd; Tuft Cells higher (88%) | good lineage marker; does not separate progenitors from mature tuft cells |
| STMN1 | listed as "STMN" | none found for tuft cells; proliferating tuft precursors exist (Buissant des Amorie 2025, mouse; Huang 2024, human) but STMN1 is not named | rank 148 (logFC) | 55%, 8th; TA 90%, EEC Progenitors 89%, Secretory Progenitors 85% | proliferation marker only; not tuft-specific |

- The label is best read as POU2F3+ cells that are also cycling. Neither marker alone defines it.
- POU2F3 marks the whole tuft lineage. It is lower here than in Tuft Cells, as expected for an earlier state.
- STMN1 is higher in seven other progenitor labels. It only helps in combination with POU2F3.
- The authors' table also lists TRPM5 and MKI67. Adding them to CAP would make the "tuft + cycling" logic explicit. Their DE and detection in this dataset have not been checked.
- The literature supports a proliferating tuft state in both mouse and human. Buissant des Amorie 2025 found no single gene specific to it.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019047 *immature intestinal tuft cell*
- **Parents:** CL:0019046 *intestinal tuft cell*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:0002204 *tuft cell* is not gut-specific and says nothing about maturity. CL:0019047 is new in this release.
- **Definition:** "An intestinal tuft cell that has acquired tuft lineage identity but has not yet developed a mature chemosensory apparatus, and retains proliferative capacity. In human, this cell expresses the tuft lineage transcription factor POU2F3 together with the proliferation-associated marker STMN1, while lacking the mature tuft markers TRPM5 and LRMP."
- **Genes named in the definition:** POU2F3 and STMN1, with TRPM5 and LRMP absent. These match the CAP markers. This report found direct support for POU2F3, but it is higher in Tuft Cells (88%) than here (59%). STMN1 had no tuft-specific literature; it is a general proliferation gene, higher in TA, EEC and secretory progenitors than here. TRPM5 (70.4%) and IRAG2 (LRMP, 89.5%) are detected in this label, so "lacking" is stronger than this dataset supports. Gerbe et al. 2016 (PMID 26762460, mouse) separates early from mature tuft cells by Gfi1b and Dclk1, which were not checked.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** POU2F3
- **none found:** STMN1

## Gaps

- Haber et al. 2017 tuft progenitor marker genes have not been checked; they are likely in a figure, which ASTA does not index.
- TRPM5 and MKI67 (from the authors' table) have not been checked in this dataset.
- Huang et al. 2024 human tuft states (tuft-1 to tuft-4) have not been compared to this label.
