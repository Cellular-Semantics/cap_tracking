# BEST4 Colonocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "BEST4 Colonocytes", CAP label 951561, 6,154 cells
- **CAP term:** CL:4047052 *BEST4+ colonocyte*
- **Best term in CL v2026-11-13:** CL:4047052 *BEST4+ colonocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | BEST4, OTOP2, SPIB |
| marker genes | BEST4, SPIB, OTOP2, CA7 |
| negative markers | none |
| rationale | "BEST4 is found to differentiate a subcluster of colonocytes across multiple gut epithelial datasets, and is often the only marker needed to identify this subset" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Colonocytes › BEST4 Colonocytes |
| `hgca_celltype_v0` | Colonocytes BEST4 |
| Markers | BEST4, SPIB, OTOP2, CA7 |
| Negative markers | none given |
| CL term | CL:4047052 BEST4+ colonocyte; tissue UBERON:0000397 colonic epithelium |
| approvals | one 👍 |
| comment | "Require published lterure on this cell. Ticket iceboxed until then. https://github.com/obophenotype/cell-ontology/pull/2609" |

The parent "Colonocytes" row lists ADH1C, CD24, CA1, CA2, PLA2G2A and PLAC8. None of these are BEST4-specific.

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint does not cite a source for the four markers. It does say:

- BEST4 enterocytes and BEST4 colonocytes are "zonation-resolved entities" and "differentiated absorptive states".
- "CFTR marked proximal BEST4 enterocytes and declined toward the distal gut, whereas colonic BEST4 were marked by VSIG2, C10orf99 (GPR15L), CA2, and HMGCS2 ( Fig. 3d )."
- In organoids grown with EREG, "151 of 152 EREG-associated BEST4 cells mapped to BEST4+ colonocytes rather than BEST4+ enterocytes. These cells lacked expression of CFTR but were enriched for VSIG2, CA2, and HMGCS2".
- A reference title in the preprint: "Interferon-responsive intestinal BEST4/CA7+ cells are targets of bacterial diarrheal toxins."

So the preprint's own colon-versus-small-intestine markers for BEST4 cells are VSIG2, C10orf99, CA2 and HMGCS2 (positive) and CFTR (negative). None of these is on CAP.

## Literature (ASTA)

### BEST4: direct support (human)

1. **Mitrofanova et al.**, "Bioengineered human colon organoids with in vivo-like complexity and function" (preprint DOI 10.1101/2023.10.05.560991, from ASTA's open-access notice). Section "Diversity of enteroendocrine cells and mature colonocytes in human mini-colons":
   > "Recently identified BEST4 + absorptive colonocytes 29 were also present in human mini-colons and showed expression of colon-specific OTOP2 and CA7 markers (Figure S1J)."
2. **Corridoni et al. 2020**, "Inflammatory Bowel Disease Through the Lens of Single-cell RNA-seq Technologies", *Inflammatory Bowel Diseases* (review). DOI 10.1093/ibd/izaa089, PMC10686606, PMID 32386055. Section "Remodeling of epithelial and mesenchymal cells in intestinal inflammation":
   > "A novel population of absorptive colonocytes were characterized by the expression of the calciumsensitive chloride channel BEST4, 55 cathepsin E, and OTOP2 markers, 56 designated for this reason as BEST4/OTOP2 cells."

   This is second-hand. Both reviews below cite the same primary study.
3. **Parikh et al. 2019**, "Colonic epithelial cell diversity in health and inflammatory bowel disease", *Nature*. DOI 10.1038/s41586-019-0992-y, PMID 30814735. This is the primary source for the human colon "BEST4/OTOP2 cells". None found after 2 searches: a snippet search restricted to this paper (DOI) returned nothing, and a Nature-restricted search for its content returned only citing papers. ASTA seems not to index its full text, so I have no verbatim quote from it. ASTA does link the citing papers' references to this paper (CorpusId 71146473, confirmed by lookup). The claim reaches us through these citing papers:
   - Prasad et al. 2022, "Receptor Guanylyl Cyclase C and Cyclic GMP in Health and Disease: Perspectives and Therapeutic Opportunities", *Frontiers in Endocrinology* (review). DOI 10.3389/fendo.2022.911459, PMC9276936, PMID 35846281. Section "Single-cell dissection of GC-C/cGMP axis in the intestine":
     > "A study employing human colonic cell singlecell RNA sequencing to uncover epithelial cell diversity in health and IBD discovered a novel pH-sensing absorptive colonocyte named BEST4/OTOP2 cells, which have distinct expression of the calcium-sensitive chloride channel BEST4 and the protonselective channel OTOP2 (56)."
   - Pandey and Zafar 2022, "Inference of cell state transitions and cell fate plasticity from single-cell with MARGARET", *Nucleic Acids Research* (reanalysis of Parikh's data). DOI 10.1093/nar/gkac412, PMC9410915, PMID 35639499. Section "MARGARET elucidates colon differentiation":
     > "In the absorptive cell lineage, BEST4/OTOP2 cells were detected as a terminal state that branched from the absorptive progenitors (APs) before they gave rise to colonocytes."
4. **Burclaff et al.**, "A Proximal-to-Distal Survey of Healthy Adult Human Small Intestine and Colon Epithelium by Single-Cell Transcriptomics", *CMGH* (ASTA lists the bioRxiv 2021 record). DOI 10.1016/j.jcmgh.2022.02.007, PMC9043569, PMID 35176508. Cited by Qu and Wang (below) for BEST4+ cells sitting in "apical crypt domains in the colon". Not searched directly.
5. **Malonga et al. 2024**, "BEST4+ cells in the intestinal epithelium", *Am J Physiol Cell Physiol* (review). DOI 10.1152/ajpcell.00042.2024, PMC11371329, PMID 38557358. Section "BEST4+ Cells across Species":
   > "Several scRNA-Seq studies showed that BEST4 þ cells are not present in the intestine of mice (21,(26)(27)(28). Indeed, BEST4 was identified as a pseudogene in the mouse genome"

   So all BEST4 evidence is from human (and pig, macaque, rabbit, zebrafish), not mouse.
6. **Qu and Wang 2026**, "BEST4⁺ cells: a potential hub of intestinal ion transport and diarrhea manipulation", *Advanced Biotechnology* (review). DOI 10.1007/s44307-026-00126-7, PMC13469264, PMID 42584809. Section "The lineage identity of BEST4⁺ cells":
   > "they reside exclusively in postmitotic compartments (villus tips in the small intestine and apical crypt domains in the colon)"

BEST4 marks BEST4+ cells in both small intestine and colon. It does not by itself say colon. That matches our data: BEST4 Enterocytes detect it more often (89%) than this label (80%).

### OTOP2: direct support (human colon)

The same sources as BEST4 apply. The Prasad et al. quote above names OTOP2 as the second defining gene of the colon "BEST4/OTOP2 cells" (from Parikh et al. 2019). Mitrofanova et al. call OTOP2 and CA7 "colon-specific" markers of BEST4+ colonocytes (quote above). Malonga et al. list OTOP2 among genes "specifically expressed by intestinal BEST4 þ cells" across species.

One further source places OTOP2 by region:

- **Sur et al. 2023**, "Single-cell analysis of shared signatures and transcriptional diversity during zebrafish development", *Developmental Cell*. DOI 10.1016/j.devcel.2023.11.001, PMC11181902, PMID 37995681 (ASTA also lists a bioRxiv version, DOI 10.1101/2023.03.20.533545; the quote was not re-checked against a specific version). Section "Focused analysis of endodermal development…":
  > "This mirrors recent human single-cell studies that describe otop2 expression within best4+ cells only within particular parts of the intestine, though that location is posterior in humans (the colon) and anterior in zebrafish"

Of the three canonical markers, OTOP2 is the one the literature ties most to the colon. In our data it is the only one where this label ranks first (69% vs 61% in BEST4 Enterocytes), so it is not fully colon-specific here.

A note on Mitrofanova's citation: ASTA links their ref 29 to CorpusId 221860611, which is "Macrophages Maintain Epithelium Integrity by Limiting Fungal Product Absorption" (*Cell* 2020). That looks like a wrong link in ASTA, not the source of the BEST4 claim.

### SPIB: direct support for BEST4+ cells; not colon-specific (human)

1. **Malonga et al. 2024** (details above). Section "BEST4+ Cells in the Intestinal Epithelium":
   > "human BEST4 þ cells express a unique set of genes including BEST4, Otopetrin 2 (OTOP2), Guanylate cyclase activator 2A (GUCA2A), Guanylate cyclase activator 2B (GUCA2B), Carbonic anhydrase 7 (CA7), and Spi-B transcription factor (SPIB)"

   The same paragraph warns:
   > "The expression of SPIB by BEST4 þ cells led some authors to consider them as microfold (M) cells (23) since the Spi-B transcription factor has mainly been described for its role in the maturation of M cells (4)."

   And in "Specification of BEST4+ Cells":
   > "The transcription factors HES4 and SPIB expressed by BEST4 þ cells could also play an important role in their differentiation"
2. **Qu and Wang 2026** (details above). Section "NOTCH-SPIB axis in BEST4⁺ differentiation":
   > "CRISPR-Cas9-mediated SPIB knockout in human small-intestinal organoids under conditions in which NOTCH signaling remained intact abolished BEST4⁺ cell generation, demonstrating an absolute requirement for SPIB in lineage commitment."

   This cites "Wang et al. 2025". The organoids were small-intestinal, not colonic. Section "Introduction" says Parikh et al. 2019 found "a highly specific gene co-expression signature comprising BEST4, CFTR, OTOP2, CA7, SPIB, GUCY2C … and GUCA2A and GUCA2B".
3. **Yu et al. 2025**, "Single‐cell multi‐omics characterize colorectal tumors, adjacent healthy tissue and matched (tumor) organoids identifying CRC‐unique features", *International Journal of Cancer*. DOI 10.1002/ijc.70103, PMC12541563, PMID 40847690. Human colon. Results:
   > "The SPIB gene is a known marker for BEST4 cells and is reported to play important roles in cell type development."

SPIB is a well-cited marker of BEST4+ cells in general. It is also the classic M-cell transcription factor. That fits our data: M cells (99%) and BEST4 Enterocytes (98%) both detect SPIB more often than this label (95%). SPIB cannot tell BEST4 colonocytes from BEST4 enterocytes or M cells.

### CA7: direct support for BEST4+ cells, including colon (human)

1. **Wang et al. 2025**, "Interferon-responsive intestinal BEST4/CA7+ cells are targets of bacterial diarrheal toxins." *Cell Stem Cell*. DOI 10.1016/j.stem.2025.02.003, PMID 40010349. This is the paper the HGCA preprint cites. Abstract:
   > "BEST4/CA7+ cells of the human intestine were recently identified by single-cell RNA sequencing. … Differentiation of BEST4/CA7+ cells requires activation of Notch signaling and the transcription factor SPIB."
2. **Spoelstra et al. 2025**, "BEST4/CA7+ and goblet cells are interdependent regulators of intestinal mucus homeostasis", *bioRxiv* preprint, DOI 10.1101/2025.09.29.679286 (no PMID; not peer reviewed). Human colon organoids. Abstract:
   > "We developed a method to follow BEST4/CA7+ and goblet cells in time from birth to death in human colon organoids."
3. **Mitrofanova et al.** (above) call CA7 a "colon-specific" marker of BEST4+ colonocytes, alongside OTOP2.
4. **Malonga et al. 2024** list CA7 in the BEST4+ signature (quote under SPIB). Section "Localization of BEST4+ Cells in the Crypt-Villus Axis" also says:
   > "The BEST4 þ cells marker CA7 was also distributed in villi of pigs and macaque ileum (21)."

   So CA7 is found in small-intestinal BEST4+ cells too, at least in pig and macaque.

CA7 marks BEST4+ cells in general. The "colon-specific" wording in Mitrofanova is not backed by the other sources, and our data disagree with it: BEST4 Enterocytes detect CA7 slightly more often (90%) than this label (87%).

## This dataset: DE and expression

- DE is vs-rest, computed on demand on CAP for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| BEST4 | 2 | 3 | 80.4 | 2/27 | BEST4 Enterocytes 89% |
| OTOP2 | 1 | 13 | 69.2 | 1/27 | BEST4 Enterocytes 61% |
| SPIB | 8 | 1 | 94.9 | 3/27 | Microfold Cells (M Cells) 99%; BEST4 Enterocytes 98% |
| CA7 | 3 | 2 | 87.4 | 2/27 | BEST4 Enterocytes 90% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| BEST4 | listed | direct, human: Parikh 2019 (via citing papers; no first-hand quote in ASTA); Malonga 2024; Mitrofanova | rank 2 (logFC), 3 (score) | 80%, 2nd; BEST4 Enterocytes 89% | strong marker of BEST4+ cells; does not separate colon from small intestine |
| OTOP2 | listed | direct, human colon: Parikh 2019 "BEST4/OTOP2 cells" (via citing papers); Sur notes colon-restricted in human | rank 1 (logFC), 13 (score) | 69%, 1st; BEST4 Enterocytes 61% | best of the four for colon; only partly specific here |
| SPIB | listed | direct for BEST4+ cells: Malonga 2024; Wang 2025 (needed for their differentiation); also the M-cell factor | rank 8 (logFC), 1 (score) | 95%, 3rd; M cells 99%, BEST4 Enterocytes 98% | supported for BEST4+ cells; not specific vs M cells or BEST4 Enterocytes |
| CA7 | listed | direct, human: Wang 2025 (Cell Stem Cell); Spoelstra 2025 preprint (colon organoids); Malonga 2024 | rank 3 (logFC), 2 (score) | 87%, 2nd; BEST4 Enterocytes 90% | supported for BEST4+ cells; not colon-specific |

- All four markers are well supported for BEST4+ cells as a whole. All are human-only evidence; BEST4 is a pseudogene in mouse.
- None of the four separates BEST4 Colonocytes from BEST4 Enterocytes. OTOP2 comes closest.
- The HGCA preprint itself names other genes that do separate them: VSIG2, C10orf99 (GPR15L), CA2 and HMGCS2 up in colonic BEST4 cells, and CFTR down. CAP could add one or two of these as markers, and CFTR as a negative marker. Their detection in this label has not been checked here.
- The authors' table notes the CL term needed "published literature on this cell". Parikh et al. 2019 is that literature for the colon; the CAP rationale cites no DOIs and could cite it.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:4047052 *BEST4+ colonocyte*
- **Parents:** CL:0019036 *colonocyte*; CL:4030026 *BEST4+ enterocyte*
- **Against CAP:** No change. The CAP term is still the best match. Its parent changed in this release to the new CL:0019036 *colonocyte*.
- **Definition:** "An enterocyte of the human colon expressing bestrophin-4 (BEST4) calcium-activated ion channels.  These cells have a distinct transcriptomic profile compared to other enterocytes and are scattered through the colon epithelium."
- **Genes named in the definition:** BEST4. Direct support in human, but it does not separate colon from small intestine; OTOP2 does better.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** BEST4, OTOP2, SPIB, CA7

## Gaps

- No verbatim quote from Parikh et al. 2019 itself: none found after 2 searches on re-run. ASTA does not seem to index its full text. The BEST4/OTOP2 claim rests on citing papers (Prasad et al. and Pandey and Zafar link to it in ASTA; Qu and Wang name it in text). Read the paper directly (e.g. with `paper-access`) if a first-hand quote is needed.
- Venue, year and identifiers for Wang et al. 2025, Spoelstra et al., Qu and Wang, Prasad et al., Corridoni et al., Pandey and Zafar, Sur et al. and Yu et al. are now confirmed by ASTA lookup. Spoelstra et al. is still a preprint with no PMID.
- Burclaff et al. 2022 was not searched directly for colon BEST4 markers. Marker panels are often in figures, which ASTA does not index.
- Detection of VSIG2, C10orf99, CA2, HMGCS2 and CFTR in this label and in BEST4 Enterocytes has not been measured.
