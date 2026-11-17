# Microfold Cells (M Cells): marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Microfold Cells (M Cells)", CAP label 951571, 230 cells
- **CAP term:** CL:0000682 *M cell of gut*
- **Best term in CL v2026-11-13:** CL:0000682 *M cell of gut*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | SPIB, GP2, TGM2 |
| marker genes | TGM2, NOS2, CCL20, REG3G, RANK, GP2, SPIB, SOX8, CLU, TNFAIP2, CCL23, MIA |
| negative markers | none |
| rationale | "Antigen sampling cells that transport lumen antigens to the immune compartment below them. These can be difficult to identify because canonical markers like SPIB are found in enterocytes as well. Some subclusters were high in NOS2 and TGM2 so we gave this label" |
| rationale DOIs | none |

RANK is an HGNC alias. The current symbol is TNFRSF11A.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Follicle associated enterocyte (FAE) › Microfold Cells (M Cells) |
| `hgca_celltype_v0` | Microfold Cells (M Cells) |
| Markers | TGM2, NOS2, CCL20, REG3G, RANK, GP2, SPIB, SOX8, CLU, TNFAIP2, CCL23, MIA, ICAM2, GP2 |
| Negative markers | none given |
| CL term | CL:0000682 M cell of gut; tissue UBERON:8700001 follicle associated epithelium |
| approvals | one 👍 |
| comments | "VG: at least in the colon, only SOX8 is specific. SPIB is also shared by BEST4 enterocytes, and TGM2, NOS2, CCL20, REG3G, RANK, GP2 and CLU are not specific (colon)." / "RZ: GP2 is a mandatory marker, not sure if microfold exist in healthy colon,can be confused with FAE. AA - GP2 seems a bit hit and miss as a marker in human RNA data" |

On the parent "Follicle associated enterocyte (FAE)" row (CL:4052011 *follicle associated enterocyte*, linked to cell-ontology issue #2587), the markers are CCL20, IL15, CCL25 and ANPEP. RZ comments: "share some markers with microfold and enterocytes".

The CAP marker list matches the table, except that the table also lists ICAM2 (and GP2 twice). ICAM2 is not on CAP. The table cites no papers for these markers.

## HGCA preprint text

No sentence in the preprint's main text mentions M cells, microfold cells or any of these markers (from the context file's search of the preprint text).

## Literature (ASTA)

One paper carries most of the human evidence. **Wang et al. 2025**, "Human gut M cells resemble dendritic cells and present gluten antigen", *Nature*. DOI 10.1038/s41586-025-09829-8, PMC12872457, PMID 41372409. It uses human M cell organoids and re-analyses primary human M cells from **Elmentaite et al. 2021**, "Cells of the human intestinal tract mapped across space and time", *Nature*, DOI 10.1038/s41586-021-03852-1, PMC8426186, PMID 34497389. Many of its marker claims point to Extended Data figures, which ASTA does not index.

### SPIB: direct support (mouse and human)

1. **Kanaya et al. 2012**, "The Ets Transcription Factor Spi-B Is Essential for the Differentiation of Intestinal Microfold (M) Cells", *Nature Immunology*. DOI 10.1038/ni.2352, PMC3704196, PMID 22706340. Section "Preferential expression of Spi-B by intestinal M cells" (mouse, with a human check):
   > "To assess the possibility that human M cells also express Spi-B, we examined the expression of Spi-B in human PPs by ISH, and found that the human M cells in PPs also preferentially expressed Spi-B mRNA (Supplementary Fig. 4)."

   Discussion: "Spi-B was highly expressed in both RANKL-induced and PP FAE M cells".
2. **Wang et al. 2025** (above). Section "Human M cell organoids" (human, primary scRNA-seq re-analysis):
   > "Exclusion of these cells defined a core set of primary human M cell markers, including GP2, SPIB, SOX8, SLC2A6, PTAFR and GABRP (Extended Data Fig. 1m)"

   Section "Human M cell development requires RUNX2": "SPIB-knockout organoids revealed the same essential role of SPIB in human M cell development".
3. Not specific. **Álvarez-Arguedas et al. 2025**, "Single cell transcriptional analysis of human adenoids identifies molecular features of airway microfold cells", *Mucosal Immunology*, DOI 10.1016/j.mucimm.2025.07.006, PMC12556950, PMID 40721095 (human adenoid, not gut), section "Characterization of human adenoid M cells":
   > "As expected, all B cell populations, gamma delta T cells, monocytes/DCs, follicular DCs, [104][105] immature M cells, and tuft cells 27 also expressed SPIB, albeit with fewer cells and reduced expression."

   This fits the CAP rationale and this dataset, where SPIB is also high in BEST4 cells and tuft cells.

### GP2: direct support (mouse and human), but sparse in human RNA

1. **Hase et al. 2009**, "Uptake through glycoprotein 2 of FimH+ bacteria by M cells initiates mucosal immune response", *Nature*. DOI 10.1038/nature08529, PMID 19907495. ASTA holds no text for it. Its finding is restated by the same group in **Ohno & Hase 2010**, "Glycoprotein 2 (GP2)", *Gut Microbes*, DOI 10.4161/gmic.1.6.14078, PMID 21468225, section "Membranous (M) cells are specialized…":
   > "We have recently found that glycoprotein 2 (GP2) is exclusively expressed on M cells among intestinal epithelial cells and serves as an uptake receptor for a subset of commensal and pathogenic bacteria."
2. **Wang et al. 2025**, section "ICAM2 marks M-lineage cells" (human):
   > "GP2 is the only known surface marker for rare, fully mature M cells"

   and section "Article": "Although GP2 uniquely marks mature M cells (Fig. 2g and Extended Data Fig. 3c,d)…". Only about 3% of SPIB+ organoid cells co-expressed GP2 (section "Human M cell organoids").
3. Caveat on specificity, **Wang et al. 2025**, section "Human M cell organoids":
   > "We noted that more than half of the previously annotated M cells expressed GP2 but no other M cell markers (Extended Data Fig. 1l,m). These cells were marked by TFF2 and (IHC) staining for TFF2 on human duodenum sections stained Brunner's gland (Extended Data Fig. 1o)."

   So GP2 alone can pick up Brunner's gland cells in human scRNA-seq. GP2 marks only the mature end of the M lineage. Both points match the authors' comment that GP2 is "hit and miss" in human RNA data, and this dataset's 44% detection.

### TGM2: direct support from one human organoid study; weak as a primary-tissue marker

1. **Wang et al. 2025**, section "Human M cells deamidate gliadin peptides" (human organoids):
   > "The responsible enzyme, TGM2, has been reported to be predominantly expressed by intestinal stromal cells residing on the basolateral side of gut epithelium 44 , and its expression can be upregulated by RANKL 45 . Of note, M cells highly expressed TGM2 to levels more than 18-fold higher than in enterocytes (Fig. 5d)."

   Their ref 44 is "Expression of transglutaminase 2 in human gut epithelial cells: Implications for coeliac disease", *PLoS ONE* 2023, DOI 10.1371/journal.pone.0287662, PMC10298751, PMID 37368893. Their ref 45 is "Transglutaminase 2 up-regulation is associated with RANKL/OPG pathway in cultured HPDL cells and THP-1-differentiated macrophages", *Amino Acids* 2015, DOI 10.1007/s00726-015-2039-5, PMID 26133738. That is not gut tissue.
2. No paper found naming TGM2 as an M cell marker in primary human or mouse gut tissue. Two searches were run. The organoid comparison is M cells against enterocytes only, not against foveolar or villus cells, which carry more TGM2 in this dataset.

### NOS2: none found

One search ("NOS2 iNOS expression M cells follicle-associated epithelium Peyer's patch") found nothing linking NOS2 to M cells. Hits were about Salmonella invasion and rat FAE ultrastructure. The CAP rationale says some subclusters were high in NOS2, but this label detects it in only 2.2% of cells.

### CCL20: indirect support (mouse); marks the whole FAE, not only M cells

1. **Alfituri et al. 2024**, "Differential role of M cells in enteroid infection by Mycobacterium avium subsp. paratuberculosis and Salmonella enterica serovar Typhimurium", *Frontiers in Cellular and Infection Microbiology*. DOI 10.3389/fcimb.2024.1416537, PMC11260670, PMID 39040600. Section "RANKL-stimulation induces expression of M cell-related genes in murine enteroids" (mouse):
   > "The chemokine CCL20 is expressed by M cells and throughout the follicle-associated epithelium (FAE) covering the gutassociated lymphoid tissues, stimulating the recruitment of CCR6expressing leukocytes towards the FAE (Ebisawa et al., 2011)."

   Their source is **Ebisawa et al. 2011**, "CCR6hiCD11c(int) B cells promote M-cell differentiation in Peyer's patch", *International Immunology*, DOI 10.1093/intimm/dxq478, PMID 21422150. ASTA returned no text for it.
2. **Álvarez-Arguedas et al. 2025** (above; human adenoid), section "Characterization of human adenoid M cells":
   > "The chemokine CCL20 was previously described as specific for M cells in Peyer's patches, 100 but also expressed by goblet cells at mucosal surfaces."

   Their ref 100 is "Comprehensive Gene Expression Profiling of Peyer's Patch M Cells, Villous M-Like Cells, and Intestinal Epithelial Cells", *Journal of Immunology* 2008, DOI 10.4049/jimmunol.180.12.7840, PMID 18523247.

CCL20 is also the authors' marker for the parent FAE label. It cannot separate M cells from FAE enterocytes.

### REG3G: none found

One search ("REG3G expression M cells follicle-associated epithelium") found nothing. Hits placed Reg3g in mouse Paneth cells and enterocytes. This fits this dataset, where REG3G is higher in Enterocyte Progenitors and TA cells.

### RANK (TNFRSF11A): indirect support (mouse); needed for M cells, but expressed widely

Searched as "TNFRSF11A RANK".

1. **Knoop et al. 2009**, "RANKL is necessary and sufficient to initiate development of antigen-sampling M cells in the intestinal epithelium", *Journal of Immunology*. DOI 10.4049/jimmunol.0901563, PMC2922944, PMID 19828638. Abstract (mouse):
   > "The RANK receptor for RANKL is expressed by epithelial cells throughout the small intestine. We conclude that availability of RANKL is the critical factor controlling the differentiation of M cells from RANK-expressing intestinal epithelial precursor cells."
2. **Rios et al. 2016**, "Antigen sampling by intestinal M cells is the principal pathway initiating mucosal IgA production to commensal enteric bacteria", *Mucosal Immunology*. DOI 10.1038/mi.2015.121, PMC4917673, PMID 26601902. Section "Conditional deletion of RANK in the intestinal epithelium results in the absence of PP M cells" (mouse):
   > "The PP domes of RANK F/F mice typically contained 150-200 GP2-expressing M cells. In contrast, no GP2 þ cells were detected in RANK DIEC mice."

So RANK is required for M cells, but the literature found does not call it an M cell marker. In this dataset it is detected in 54% of Enterocyte Progenitors too.

### SOX8: direct support (mouse and human)

1. **Kimura et al. 2019**, "Sox8 is essential for M cell maturation to accelerate IgA response at the early stage after weaning in mice", *Journal of Experimental Medicine*. DOI 10.1084/jem.20181604, PMC6446867, PMID 30877171. Discussion:
   > "We defined the specific expression of Sox8 by M cells in human and mouse PPs."

   Abstract: "Sox8 … is specifically expressed by M cells in the intestinal epithelium."
2. **Wang et al. 2025** lists SOX8 in its "core set of primary human M cell markers" (quoted under SPIB) and as an immature M cell marker (quoted under TNFAIP2).

This agrees with the authors' comment that in colon "only SOX8 is specific", and with this dataset (75% here, 8% at most elsewhere).

### CLU: indirect support (second-hand, human)

1. **Wang et al. 2025**, section "Article":
   > "Only nine genes were upregulated more than twofold in GP2 + cells (Extended Data Fig. 3c,d). Indeed, CLU is known to mark GP2 + M cells 10 ."

   Their ref 10 is Hase et al. 2009 (above), which ASTA holds no text for. The claim is not checked at its source. The gene list is in an Extended Data figure, which ASTA does not index.
2. One search ("clusterin CLU marker of GP2+ M cells") found no other gut M cell source. CLU is widely expressed. In this dataset EEC N cells detect it more (67% vs 50%).

### TNFAIP2: direct support (mouse and human)

1. **Wang et al. 2025**, section "Article" (human organoids and primary scRNA-seq):
   > "Immature M cell markers (TNFAIP2 (ref. 19), SOX8 and CCL23) were enriched in ICAM2 + cells (Fig. 2g)."

   and: "GP2 − and GP2 + ICAM2-enriched subpopulations equally expressed immature M cell markers, such as TNFAIP2 and CCL23 (Extended Data Fig. 3b)."
2. **Kobayashi et al. 2019**, "The Roles of Peyer's Patches and Microfold Cells in the Gut Immune System: Relevance to Autoimmune Diseases", *Frontiers in Immunology*. DOI 10.3389/fimmu.2019.02345, PMC6794464, PMID 31649668. Section "Molecular mechanism of M-cell differentiation" (mouse, review):
   > "Spi-B deficiency causes a marked loss of expression of Ccl9, Tnfaip2, and Gp2, whereas early markers, such as Marksl1 and Anxa5, are still expressed (31,32)."

   Their ref 31 is Kanaya et al. 2012 (above).

TNFAIP2 is also expressed in immune, endothelial and cancer cells outside the gut (one hit on tunnelling nanotubes), so it is specific only within the epithelium.

### CCL23: direct support (human only)

1. **Wang et al. 2025**, section "Human M cell organoids":
   > "These SPIB + GP2 + cells expressed other M cell markers such as SOX8 and CCL23 (ref. 16), as demonstrated by quantitative PCR (qPCR) analysis following fluorescence-activated cell sorting (FACS) (Extended Data Fig. 1i)."

   Their ref 16 is **Ding et al. 2020**, "Retinoic Acid and Lymphotoxin Signaling Promote Differentiation of Human Intestinal M Cells", *Gastroenterology*, DOI 10.1053/j.gastro.2020.03.053, PMC7569531, PMID 32247021. Its indexed text did not mention CCL23 in this search; the gene list is likely in a figure, which ASTA does not index.
2. Wang et al. 2025 also calls CCL23 an immature M cell marker, expressed in both GP2− and GP2+ cells (quoted under TNFAIP2). No mouse evidence was found, so the support is human only.

### MIA: none found

Two searches (one combined with CCL23, one for MIA alone) found no paper linking MIA to M cells or gut epithelium. Hits were about melanoma and chondrocytes. One abstract (Perez et al., *Human Pathology*, title "Expression of melanoma inhibitory activity in melanoma and nonmelanoma tissue specimens.", DOI 10.1016/S0046-8177(00)80008-8 as given in the ASTA snippet's source link) reports MIA mRNA in colon carcinoma, which is not relevant to M cells. MIA may be in a figure-only gene list in Wang 2025 or Ding 2020.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.
- RANK is not in the dataset under that name; TNFRSF11A was used.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| SPIB | 31 | 1 | 98.7 | 1/27 | BEST4 Enterocytes 98%; BEST4 Colonocytes 95%; Tuft Cells 87% |
| GP2 | 51 | not in top 200 | 44.4 | 1/27 | Enterocyte Progenitors 27% |
| TGM2 | not in top 200 | not in top 200 | 14.8 | 5/27 | Foveolar Cells 31%; Mid Villus Enterocytes 27%; Villus Tip Enterocytes 27% |
| NOS2 | not in top 200 | not in top 200 | 2.2 | 17/27 | Foveolar Cells 33% |
| CCL20 | 58 | 5 | 87.4 | 1/27 | Foveolar Cells 40% |
| REG3G | not in top 200 | not in top 200 | 6.5 | 8/27 | Enterocyte Progenitors 17%; TA cells 16%; Lower Villus Enterocytes 12% |
| RANK (TNFRSF11A) | not in top 200 | not in top 200 | 88.7 | 1/27 | Enterocyte Progenitors 54% |
| SOX8 | 9 | 16 | 74.8 | 1/27 | Brunners Gland Cells 8% |
| CLU | 161 | not in top 200 | 50.0 | 2/27 | EEC N 67% |
| TNFAIP2 | 13 | 6 | 82.6 | 1/27 | BEST4 Enterocytes 28% |
| CCL23 | 7 | 20 | 72.2 | 1/27 | BEST4 Enterocytes 14% |
| MIA | 10 | 31 | 69.1 | 1/27 | Brunners Gland Cells 7% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| SPIB (canonical) | listed; VG: shared with BEST4 enterocytes | direct: Kanaya 2012 (mouse, human ISH); Wang 2025 (human) | rank 31 (logFC), 1 (score) | 99%, 1st; BEST4 Enterocytes 98%, BEST4 Colonocytes 95%, Tuft 87% | true M cell regulator, but not specific in this dataset |
| GP2 (canonical) | listed twice; RZ: "mandatory"; AA: "hit and miss" | direct: Hase 2009 via Ohno & Hase 2010 (mouse); Wang 2025 (human, mature M cells only) | rank 51 (logFC) | 44%, 1st; next 27% | best mature-M marker; sparse in RNA; also in Brunner's gland cells per Wang 2025 |
| TGM2 (canonical) | listed; VG: not specific | direct but thin: Wang 2025 (human organoids vs enterocytes only) | not in top 200 | 15%, 5th; Foveolar 31% | weak; should not be canonical |
| NOS2 | listed; VG: not specific | none found | not in top 200 | 2%, 17th | not supported here; drop |
| CCL20 | listed; also on parent FAE row | indirect: Alfituri 2024 citing Ebisawa 2011 (mouse); FAE-wide | rank 58 (logFC), 5 (score) | 87%, 1st; next 40% | good FAE marker; does not separate M cells from FAE |
| REG3G | listed; VG: not specific | none found | not in top 200 | 7%, 8th | not supported; drop |
| RANK (TNFRSF11A) | listed as RANK; VG: not specific | indirect: Knoop 2009, Rios 2016 (mouse; required, but on all epithelium) | not in top 200 | 89%, 1st; next 54% | upstream receptor, not a marker; use symbol TNFRSF11A |
| SOX8 | listed; VG: "only SOX8 is specific" | direct: Kimura 2019 (mouse, human PP); Wang 2025 (human) | rank 9 (logFC), 16 (score) | 75%, 1st; next 8% | strongest marker here; good canonical candidate |
| CLU | listed; VG: not specific | indirect: Wang 2025 citing Hase 2009 | rank 161 (logFC) | 50%, 2nd; EEC N 67% | weak; not specific |
| TNFAIP2 | listed | direct: Wang 2025 (human); Kobayashi 2019 review (mouse) | rank 13 (logFC), 6 (score) | 83%, 1st; next 28% | supported; good marker |
| CCL23 | listed | direct: Wang 2025 (human) | rank 7 (logFC), 20 (score) | 72%, 1st; next 14% | supported in human; good marker |
| MIA | listed | none found | rank 10 (logFC), 31 (score) | 69%, 1st; next 7% | strong in this dataset, but no literature found |

- The dataset backs the label. SOX8, CCL23, TNFAIP2, MIA, GP2, SPIB and CCL20 are all most detected in this label.
- Two of the three canonical markers are weak choices. SPIB is shared with BEST4 and tuft cells, as the CAP rationale itself says. TGM2 is higher in four other labels and has only one organoid source.
- SOX8 is the best-supported specific marker in both the literature and this dataset. It, TNFAIP2 and CCL23 could replace TGM2 as canonical. GP2 marks only mature M cells and is detected in under half the cells.
- NOS2 and REG3G have no literature support and are barely detected here. The rationale's "high in NOS2 and TGM2" is not borne out at the label level (2% and 15%).
- RANK should be written as TNFRSF11A on CAP. It is the RANKL receptor that M cells need, not an M cell marker.
- ICAM2 is in the authors' table but not on CAP. Wang 2025 proposes it as a broader M-lineage marker. Its detection in this label has not been checked.
- The CL term CL:0000682 *M cell of gut* fits the literature for these markers. This assumes the label is what it says it is.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0000682 *M cell of gut*
- **Parents:** CL:0002563 *intestinal epithelial cell*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "An absorptive cell of the gut epithelium that endocytoses microorganisms and intact macromolecules from the gut lumen and transports them to the subepithelial space where they are presented to antigen-presenting cells and lymphocytes."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** SPIB, GP2, TGM2, SOX8, TNFAIP2, CCL23
- **indirect:** CCL20, RANK, CLU
- **none found:** NOS2, REG3G, MIA

## Gaps

- Hase et al. 2009 has no text in ASTA, so the GP2 and CLU claims that cite it are not checked at the source.
- Wang 2025 and Ding 2020 put their marker lists in figures and Extended Data, which ASTA does not index. MIA, CLU and TGM2 may be shown there.
- Ebisawa et al. 2011 has no text in ASTA.
- ICAM2 detection in this label has not been measured.
- The number of cells in this label that co-express SOX8 and GP2 (mature M cells) has not been measured.
