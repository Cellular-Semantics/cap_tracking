# Intestinal Stem Cells (ISC): marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Intestinal Stem Cells (ISC)", CAP label 951566, 9,717 cells
- **CAP term:** CL:0002250 *intestinal crypt stem cell*
- **Best term in CL v2026-11-13:** CL:0002250 *intestinal crypt stem cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | LGR5, ASCL2, SMOC2 |
| marker genes | LGR5, ASCL2, SMOC2, RGMB, CLDN3, TSPAN8, OLFM4 |
| negative markers | none |
| synonyms | ISC, crypt base columnar cell |
| rationale | "Crypt base stem cells of small and large intestines both display LGR5 and general stemness genes like OLFM4. These are defined in GCA in the area where early epithelial cells of the small and large intestines begin to overlap." |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Proliferative Epithelial › Intestinal Stem Cells (ISC) |
| `hgca_celltype_v0` | Epithelial Stem Cells (LGR5+) |
| Markers | LGR5, ASCL2, SMOC2, RGMB, CLDN3, TSPAN8, OLFM4 |
| Negative markers | none given |
| CL term | CL:0002250 intestinal crypt stem cell |
| anatomy | UBERON:0011184 epithelium of crypt of Lieberkuhn |

The row carries three reviewer comments:

- "VG: CLDN3, TSPAN8 and LGALS4, no stem cell markers. OLFM4: although enriched, no stem cell exclusive."
- "RZ: LGR5 may be lowly and sparsely expressed in ileum stem cells."
- "JC: Should we incorporate the progenitor populations into their own progenitor category?"

On the parent "Proliferative Epithelial" row, the only comment is "Undifferentiated??".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

No sentence in the extracted preprint text mentions "intestinal stem cells" or any of the seven markers.

## Literature (ASTA)

### LGR5: direct support (mouse lineage tracing; human staining, with one dissent)

1. **Barker et al. 2007**, "Identification of stem cells in small intestine and colon by marker gene Lgr5", *Nature* 449:1003-1007. DOI 10.1038/nature06196, PMID 17934449. ASTA holds no body text for it. Its findings are summarised in a 2008 congress abstract by Hans Clevers (ISCO abstracts, *Analytical Cellular Pathology*), section "Hans Clevers Hubrecht Institute, Utrecht, The Netherlands":
   > "Two knock-in alleles revealed exclusive expression of Lgr5 in cycling, columnar cells at the crypt base. … The Lgr5+ve crypt base columnar cell (CBC) generated all epithelial lineages over a 60-day period, implying that it represents the stem cell of the small intestine and colon."

   This is mouse.
2. **Becker et al. 2008**, "Immunostaining of Lgr5, an Intestinal Stem Cell Marker, in Normal and Premalignant Human Gastrointestinal Tissue", *The Scientific World Journal* 8:1168-1176. DOI 10.1100/tsw.2008.148, PMC5848685, PMID 19030762. Conclusion:
   > "We have identified a subpopulation of Lgr5 + cells at the base of crypts in normal human colonic and small intestinal mucosa in a similar location to that seen in the mouse, which presumably represents intestinal stem cells."
3. **Olsen Hult et al. 2011**, "EP Receptor Expression in Human Intestinal Epithelium and Localization Relative to the Stem Cell Zone of the Crypts", *PLoS ONE* 6. DOI 10.1371/journal.pone.0026816, PMC3201980, PMID 22046368. Discussion. This partly contradicts the human small-intestine picture:
   > "We were not able to detect Lgr5 protein expression among the slender cells intercalating between the Paneth cells, also known as the crypt base columnar (CBC) cells, reported by others [29,39]. … These two different approaches both suggest that Lgr5 positive cells are only found at position +4 in normal human small intestine. … In human colon up to six Lgr5-positive cells were identified at the crypt base."

   This fits reviewer RZ's comment that LGR5 may be low and sparse in ileum stem cells.

### ASCL2: direct support (mouse)

1. **van der Flier et al. 2009**, "Transcription factor achaete scute-like 2 controls intestinal stem cell fate.", *Cell* 136(5):903-912. DOI 10.1016/j.cell.2009.01.031, PMID 19269367. ASTA holds no body text for it. It is summarised by **Clevers 2009**, "Searching for adult stem cells in the intestine", *EMBO Molecular Medicine* 1:255-259, DOI 10.1002/emmm.200900034, PMC3378138, PMID 20049728. Section "Genetic wiring of intestinal Lgr5 stem cells":
   > "One of the genes within this stem cell signature encodes the Achaete scute-like 2 (Ascl2) transcription factor. … In the reverse experiment, induced deletion of the Ascl2 gene in adult small intestine led to disappearance of the Lgr5 stem cells within days."
2. **Murata et al. 2020**, "Ascl2-dependent cell dedifferentiation drives regeneration of ablated intestinal stem cells", *Cell Stem Cell* 26:377-390. DOI 10.1016/j.stem.2019.12.011, PMC7147146, PMID 32084390. Abstract:
   > "The ISC-restricted transcription factor ASCL2 confers measurable competitive advantage to resting ISCs and is essential to restore the ISC compartment."

   Both papers are mouse. No human gut paper stating ASCL2 marks crypt base stem cells came up in this search.

### SMOC2: direct support (human and mouse)

1. **Jang et al. 2020**, "SMOC2, an intestinal stem cell marker, is an independent prognostic marker associated with better survival in colorectal cancers", *Scientific Reports* 10. DOI 10.1038/s41598-020-71643-1, PMC7471277, PMID 32884102. Section "SMOC2 expression in normal mucosa and precancerous lesions.":
   > "Immunohistochemical analysis on normal small (Fig. 2a) and large intestines (Fig. 2b) clearly showed a specific marking of SMOC2-positive cells at the crypt bases."

   Discussion:
   > "In the mouse small intestine, SMOC2 was proven to be specifically expressed in the stem cells of the crypt. Here, in the human small and large intestines we observed the same localization of SMOC2-positive cells, confined to the crypt bases, suggesting that SMOC2 is likely to be an ISC marker of human intestines."
2. **Haase et al. 2016**, "The Wnt Target Gene L1 in Colon Cancer Invasion and Metastasis", *Cancers* (review). DOI 10.3390/cancers8050048, PMC4880865, PMID 27187476. Section "L1-Mediated Gene Expression and Intestinal Stem Cell Signature Genes". It reports SMOC2 "exclusively at the bottom of colonic crypts of normal colonic epithelium, most probably in the stem cell compartment". It cites its own primary paper, "Induction of the intestinal stem cell signature gene SMOC-2 is required for L1-mediated colon cancer progression", *Oncogene* 2016, 35:549-557, DOI 10.1038/onc.2015.127, PMID 25915847. The staining is in a figure, which ASTA does not index.
3. The mouse source that first put SMOC2 in the Lgr5 stem cell signature was not found with an identifier in this session.

### RGMB: none found

Two searches found no paper naming RGMB as a marker of, or expressed in, intestinal stem cells. The hits were about RGMB in colitis, colorectal cancer and lung cancer. It may come from a single-cell DE list or a figure, which ASTA does not index.

### CLDN3: none found for stem cells; one paper points the other way

1. No paper found names CLDN3 as a stem cell marker. The claudin that came up for crypt stem cells was CLDN7, not CLDN3.
2. **Raya-Sandino et al. 2023**, "Claudin-23 reshapes epithelial tight junction architecture to regulate barrier function", *Nature Communications*. DOI 10.1038/s41467-023-41999-9, PMC10556055, PMID 37798277. Introduction:
   > "IECs in the crypt base have increased expression of channel-forming CLDN2 and CLDN15, whereas surface epithelial cell populations are enriched for the prototypic barrier-forming CLDN3, as well as CLDN4 and CLDN7"

   This places CLDN3 at the surface, not the crypt base. It is a review-style statement in an introduction, with no species given in the quote. It agrees with reviewer VG: "CLDN3, TSPAN8 and LGALS4, no stem cell markers".

### TSPAN8: none found for stem cells; general epithelial marker

1. No paper found names TSPAN8 as an intestinal stem cell marker. Two searches were run.
2. **Min et al. 2023**, "Tetraspanin Tspan8 restrains interferon signaling to stabilize intestinal epithelium by directing endocytosis of interferon receptor", *Cellular and Molecular Life Sciences*. DOI 10.1007/s00018-023-04803-x, PMC10484302, PMID 37204469. Section "Loss of Tspan8 gives rise to elevated intestine epithelial permeability":
   > "Tspan8 is specifically expressed in polarized epithelial cells, especially high in simple column epithelial cells of gastrointestinal tract (Table S3)."

   This is human (from the Protein Atlas). It supports TSPAN8 as a gut epithelial gene, not a stem cell gene.
3. One paper links TSPAN8 to "stemness" in colorectal cancer cell lines (Zhan et al., "A Positive Tetraspanin 8 (TSPAN8)/β-Catenin Regulatory Loop Enhances the Stemness of Colorectal Cancer Cells", PMC6929559). That is cancer, not normal stem cells. I did not look up its DOI.

### OLFM4: direct support (human and mouse), but not exclusive

1. **van der Flier et al. 2009**, "OLFM4 is a robust marker for stem cells in human intestine and marks a subset of colorectal cancer cells.", *Gastroenterology* 137(1):15-17. DOI 10.1053/j.gastro.2009.05.035, PMID 19450592. ASTA holds no body text for it. Clevers 2009 (above) summarises it:
   > "One of these, the OlfM4 gene, has already proven to be a highly robust marker for intestinal stem cells in mouse and man (van der Flier et al, 2009b)."
2. **Schuijers et al. 2014**, "Robust Cre-Mediated Recombination in Small Intestinal Stem Cells Utilizing the Olfm4 Locus", *Stem Cell Reports*. DOI 10.1016/j.stemcr.2014.05.018, PMC4175542, PMID 25254337. Section "Stem Cell Reports" (body):
   > "In individual crypts, Olfm4-IRES-eGFPCreERT2 is expressed in all of the stem cells that are also marked by Lgr5"

   This is mouse small intestine.
3. **Lim et al. 2020**, "Comparison of human and mouse fetal intestinal tissues reveals differential maturation timelines", *bioRxiv* preprint. DOI 10.1101/2020.06.18.157818. Section "The intestinal stem cell marker OLFM4 is expressed in human crypt base columnar cells before birth":
   > "Human OLFM4 expression was detected in the crypts by week 24 of gestation, and was clearly localized to crypt base columnar cells at week 32 and in the adult (Figure 3A)."
4. A review (Pirvulet, "Gastrointestinal stem cell up-to-date", PMC4392086) notes a species and region caveat:
   > "Gene signature evaluation of Lgr5 + stem cells has led to the identification of Olfactomedin-4 (Olfm4) … expressed in murine small intestine but not in murine colon."

   So in mouse, OLFM4 does not mark colon stem cells. I did not look up this review's DOI.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| LGR5 | 5 | 10 | 66.4 | 1/27 | Brunners Gland Cells 41% |
| ASCL2 | 9 | 4 | 75.7 | 1/27 | EEC Progenitors 59% |
| SMOC2 | 4 | 34 | 51.9 | 2/27 | Paneth Cells 67% |
| RGMB | 16 | 2 | 83.5 | 1/27 | Paneth Cells 72% |
| CLDN3 | not in top 200 | not in top 200 | 93.6 | 12/27 | Colonocyte Progenitors 99%, Microfold Cells (M Cells) 99%, Lower Crypt Colonocytes 98% (+8 more); ≥50% in 26 of 27 labels |
| TSPAN8 | not in top 200 | 29 | 98.9 | 5/27 | Colonocyte Progenitors 100%, Enterocyte Progenitors 100%, Foveolar Cells 99% (+1 more); ≥50% in 23 of 27 labels |
| OLFM4 | 10 | 3 | 90.0 | 3/27 | Enterocyte Progenitors 99%, Transiently Amplifying Cells (TA) 94%; ≥50% in 11 of 27 labels |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| LGR5 | listed; RZ: may be low and sparse in ileum | direct: Barker 2007 (mouse); Becker 2008 (human); Olsen Hult 2011 finds no LGR5 in human small-intestine CBCs | rank 5 (logFC), 10 (score) | 66%, 1st; next Brunners Gland Cells 41% | supported; best marker here |
| ASCL2 | listed | direct, mouse: van der Flier 2009; Murata 2020 | rank 9 (logFC), 4 (score) | 76%, 1st; next EEC Progenitors 59% | supported |
| SMOC2 | listed | direct: Jang 2020 (human small and large intestine IHC); Haase 2016 review | rank 4 (logFC), 34 (score) | 52%, 2nd; Paneth Cells higher 67% | supported, but not specific vs Paneth Cells |
| RGMB | listed | none found | rank 16 (logFC), 2 (score) | 84%, 1st; Paneth Cells 72% | data-driven only; uncited |
| CLDN3 | listed; VG: "no stem cell markers" | none found for stem cells; Raya-Sandino 2023 puts CLDN3 at the surface | not in top 200 | 94%, 12th; ≥50% in 26 of 27 labels | not a stem cell marker; suggest dropping |
| TSPAN8 | listed; VG: "no stem cell markers" | none found for stem cells; Min 2023: general GI epithelial gene | not in top 200 (logFC), 29 (score) | 99%, 5th; ≥50% in 23 of 27 labels | not a stem cell marker; suggest dropping |
| OLFM4 | listed; VG: "enriched, no stem cell exclusive" | direct: van der Flier 2009 (human); Schuijers 2014 (mouse); Lim 2020 (human, preprint) | rank 10 (logFC), 3 (score) | 90%, 3rd; Enterocyte Progenitors 99%, TA 94% | supported as enriched, not exclusive |

- The three canonical markers, LGR5, ASCL2 and SMOC2, are well supported in the literature and in this dataset. LGR5 and ASCL2 are each most detected in this label.
- OLFM4 is a well-cited stem cell marker, but here it is higher in Enterocyte Progenitors and TA cells. That matches reviewer VG. In mouse it is reported not to mark colon stem cells.
- CLDN3 and TSPAN8 are broad epithelial genes. They are near-universal across the 27 labels, and no paper ties them to stem cells. Reviewer VG flagged both. They could be removed from the CAP marker list.
- RGMB has strong DE here but no literature found. It should be kept only as a data-derived marker, and labelled as such.
- The CAP term CL:0002250 *intestinal crypt stem cell*, with the synonym "crypt base columnar cell", fits the canonical markers. The mapping was not re-checked with OLS4 in this step.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0002250 *intestinal crypt stem cell*
- **Parents:** CL:0000048 *multi fate stem cell*; CL:0002563 *intestinal epithelial cell*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "A stem cell located in epithelium the based of the crypt of Lieberkuhn. Division of these cells serve both to maintain the stem cell population and produce the transit amplifying cells that are all precursors of all cell types that populate the intestinal epithelium."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** LGR5, ASCL2, SMOC2, OLFM4
- **none found:** RGMB, TSPAN8
- **contradicts:** CLDN3

## Gaps

- Barker et al. 2007, van der Flier et al. 2009 (Cell) and van der Flier et al. 2009 (Gastroenterology) have no body text in ASTA. Their claims are cited through summaries by Clevers.
- The original mouse paper placing SMOC2 in the Lgr5 stem cell signature was not identified.
- No source found for RGMB as a stem cell marker. A search of human gut single-cell papers' supplementary DE tables might find one.
- No human-specific source found for ASCL2 in normal crypt base cells.
- The Le Naour et al. reference on TSPAN8 in normal colon (cited by Berger et al. 2017) was not looked up.
- Figures were not checked; ASTA does not index figure legends.
