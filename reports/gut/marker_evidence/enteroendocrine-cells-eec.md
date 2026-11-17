# Enteroendocrine Cells (EEC): marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Enteroendocrine Cells (EEC)", CAP label 951570, 195 cells
- **CAP term:** CL:0000164 *enteroendocrine cell*
- **Best term in CL v2026-11-13:** CL:0000164 *enteroendocrine cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | CHGA, CHGB, NEUROD1 |
| marker genes | CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2, SLC4A4 |
| negative markers | none |
| rationale | "Broad enteroendocrine cell type. CHGA, CHGB, NEUROD1, PCSK1N, SCG5 and CPE. We use it for the hormone producing epithelial cells that didn't resolve into one of the specific EEC subtypes." |
| rationale DOIs | none |

The rationale names six of the ten markers. It does not mention FXYD3, CA2, SLC26A2 or SLC4A4.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) |
| `hgca_celltype_v0` | Enteroendocrine Cells (EEC) |
| Markers | CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2, SLC4A4 |
| Negative markers | none given |
| CL term | CL:0000164 enteroendocrine cell (tissue UBERON:0006799 glandular epithelium) |
| approvals | two 👍 |
| comment | "JC - Missing Ghrelin/Motilin+ subset which makes up a significant number of proximal EECs (X and M cells respectively but in my experience these are always coexpressed in the same cluster)" |

On the parent "Epithelial" row (markers KRT19, KRT20, EPCAM, ELF3), JRT notes that "the vast majority of markers here refer to the colon" and that SI epithelial subtypes differ along the gut.

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "enteroendocrine cells (EEC)" as a broad label, or CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, SLC26A2 or SLC4A4. It mentions CA2 only as a marker of colonic BEST4 cells:

> "colonic BEST4 were marked by VSIG2, C10orf99 (GPR15L), CA2, and HMGCS2 ( Fig. 3d )."

## Literature (ASTA)

### CHGA: direct support (human and mouse)

1. **Lyu et al. 2022**, "Digital Spatial Profiling Reveals Functional Shift of Enterochromaffin Cell in Patients With Ulcerative Colitis", *Front Cell Dev Biol*. DOI 10.3389/fcell.2022.841090, PMC9023741, PMID 35465329. Section "Data Validation Through Single-Cell RNA Sequencing and Immunofluorescence Staining" (human colon, re-analysis of Smillie et al. 2019, *Cell*, DOI 10.1016/j.cell.2019.06.029):
   > "Cluster 22 was identified as consisting of enteroendocrine cells based on their expression of TPH1, CHGA, and PCSK1N"
2. **Gonzalez et al. 2013**, "Cell Lineage Identification and Stem Cell Culture in a Porcine Model for the Study of Intestinal Epithelial Regeneration", *PLoS ONE*. DOI 10.1371/journal.pone.0066465, PMC3696067, PMID 23840480. Section "Identification of secretory cell lineage" (review statement; the new data are in pig):
   > "Chromogranin A (CgA) is an acidic glycoprotein that localizes within secretory granules of nearly all enteroendocrine cells and is considered a general marker for all enteroendocrine cell subtypes"
3. **Li et al. 2019**, "Intestinal Neurod1 expression impairs paneth cell differentiation and promotes enteroendocrine lineage specification", *Sci Rep*. DOI 10.1038/s41598-019-55292-7, PMC6925293, PMID 31862906 (mouse). Section "Neurod1 expression in Villin+ cells profoundly increases EE cell numbers": "we stained intestinal sections with a pan-endocrine marker Chromogranin A (ChgA)".

CHGA is a textbook pan-EEC marker. Note that it marks all EECs, so it does not separate this broad label from the EEC subtypes.

### CHGB: direct support (human and mouse)

1. **Lyu et al. 2022** (above). Same section, human colon EC cells:
   > "Nine genes specifically enriched in EC cells (RGS2, PCSK1N, CHGB, CHGA, TPH1, CRYBA2, SCG5, IGFBP3, and DDC) were found in at least four subsets above. RGS2, PCSK1N, CHGB, CHGA, and TPH1 were found in every subset."
2. **Tingler et al. 2026**, "Children with Autism Spectrum Disorder and Chronic Gastrointestinal Symptoms Have Alterations in Intestinal Neurotransmitter Pathways", *Dig Dis Sci*. DOI 10.1007/s10620-026-09667-2, PMC13357376, PMID 41504861 (human ileum and colon, bulk). Section "Minimal Differences in the Expression of Enteroendocrine Cell Markers …":
   > "Of the enteroendocrine markers, CHGA (Chromogranin A) and CHGB (Chromogranin B) were the genes expressed at the highest levels in the ileum and colon of all subjects"

### NEUROD1: direct support (mouse)

1. **Hayashi et al. 2022** (ASTA gives 2022; journal record is eLife vol 12), "Enteroendocrine cell lineages that differentially control feeding and gut motility", *eLife*. DOI 10.7554/eLife.78512, PMC10032656, PMID 36810133 (mouse). Section "Selective access to enteroendocrine cells in vivo through intersectional genetics":
   > "Neurod1-Cre mice provide broad, indelible, and selective marking of enteroendocrine cells within the intestine, but NeuroD1 is also expressed in a variety of other tissues"

   Section "Charting enteroendocrine cell diversity and gene expression": "NeuroD1 is expressed early in the enteroendocrine cell lineage".
2. **Li et al. 2019** (above), abstract: "Transcription factor Neurod1 is required for enteroendocrine progenitor differentiation and maturation."

No human single-cell paper naming NEUROD1 as an EEC marker came up in two searches. Human support is likely in figures, which ASTA does not index.

### PCSK1N: direct support (human)

1. **Lyu et al. 2022** (above). Human colon EECs were identified by "TPH1, CHGA, and PCSK1N", and PCSK1N was enriched in EC cells in every subset checked (quotes above).

### FXYD3: none found

Two searches ("FXYD3 expression enteroendocrine cells intestine"; "FXYD3 colon epithelial cells single-cell marker") found no paper tying FXYD3 to EECs. The only intestinal hit is a cell-line study of absorptive differentiation:

1. **Bibert et al.**, "Structural and Functional Properties of Two Human FXYD3 (Mat-8) Isoforms", *J Biol Chem* (DOI not retrieved). Section "RESULTS", in Caco-2 cells, which "exhibit a typical enterocytic differentiation". This is an enterocyte-like line, not EECs.

In this dataset FXYD3 is detected in ≥50% of cells in 26 of 27 labels, so it is a pan-epithelial gene here.

### CPE: direct support (mouse only)

1. **Hasnah et al. 2025**, "A sensory map of the gastrointestinal tract", *bioRxiv* preprint. DOI 10.1101/2025.03.07.641228 (mouse). Section "Profile of spatial transcriptomics of the small intestine.":
   > "Differential gene expression analysis of the combined Neurod1-labeled versus negative cell populations across the small intestine and colon identified three main functional groups among the top 20 differentially expressed genes: 1) transcription factors for sensory cell development (Dner, Isl1, Neurod1); 2) genes related to neuropeptide storage and secretion (Scgn, Pcsk1, Cpe, Chga, Chgb)"

No human paper naming CPE as an EEC marker was found. This is a preprint.

### SCG5: direct support (human)

1. **Lyu et al. 2022** (above). SCG5 is among the "Nine genes specifically enriched in EC cells" in human colon. This is evidence for EC cells, a subtype, and the paper found it in at least four of the analysis subsets, not all of them.

### CA2: none found for EECs; literature places it in colonocytes

1. A search for "carbonic anhydrase 2 CA2 enteroendocrine cells" found no paper linking CA2 to EECs. Hits were about CA2 in jejunal fluid transport, kidney and pancreatic beta cells (where one paper reports CA-II immunostaining "was negative in beta cells").
2. **Mitrofanova et al. 2023**, "Bioengineered human colon organoids with in vivo-like complexity and function", *bioRxiv* preprint, DOI 10.1101/2023.10.05.560991. Section "Diversity of enteroendocrine cells and mature colonocytes in human mini-colons":
   > "we also distinguished a subpopulation of crypt-top colonocytes, marked by the expression of markers AQP8, MS4A12, SLC26A2, SLC26A3, CA1, and CA2"

   They cite Nyström et al. 2021, "An intercrypt subpopulation of goblet cells is essential for colonic mucus barrier function", *Science*, DOI 10.1126/science.abb1590, PMC8542866, PMID 33859001; and "Macrophages Maintain Epithelium Integrity by Limiting Fungal Product Absorption", *Cell* 2020, DOI 10.1016/j.cell.2020.08.048, PMC7646275, PMID 32970988. Neither was read.
3. **Dalerba et al. 2011**, "Single-cell dissection of transcriptional heterogeneity in human colon tumors", *Nat Biotechnol*. DOI 10.1038/nbt.2038, PMC3237928, PMID 22081019. Section "SINCE-PCR analysis of normal human colon epithelium":
   > "almost exclusively composed of cells expressing high-levels of genes characteristic of mature enterocytes (e.g. CA1 + , CA2 + , KRT20 + , SLC26A3 + , AQP8 + , MS4A12 + )"

   The same paper also reports an "OLFM4 + /CA2 high" immature progenitor compartment. Neither is an EEC.

The HGCA preprint itself uses CA2 as a colonic BEST4 marker (see above).

### SLC26A2: none found for EECs; literature places it in colonocytes

1. A search for "SLC26A2 enteroendocrine" returned only EEC review titles and SLC26A2 papers on colitis and cartilage. No snippet linked the two.
2. **Mitrofanova et al. 2023** (above) lists SLC26A2 as a crypt-top colonocyte marker and adds: "Various ion transporters also exhibit distinct regional differences in vivo, with a particular abundance of SLC26A2 in colonocytes".

### SLC4A4: none found for EECs; literature places it in absorptive epithelium

1. A search for "SLC4A4 NBCe1 enteroendocrine cells" returned only EEC review titles. No snippet linked the two.
2. A second search ("SLC4A4 colonocytes single-cell human colon absorptive") found **Rui et al. 2023**, "Prognostic value of SLC4A4 and its correlation with the microsatellite instability in colorectal cancer" (DOI not retrieved). Section "Discussion":
   > "Single-cell sequencing revealed that SLC4A4 was specifically and highly expressed in epithelial cells."

   This is a cancer study and does not resolve epithelial subtypes. A mouse knockout paper (Gawenis et al., "Colonic Anion Secretory Defects and Metabolic Acidosis in Mice Lacking the NBC1 Na+/HCO3- Cotransporter", *J Biol Chem*) ties NBC1 (SLC4A4) to colonic anion secretion; it does not mention EECs.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| CHGA | 171 | not in top 200 | 45.1 | 6/27 | EEC Enterochromaffin (EC) 100%; EEC L 87%; EEC N 83% |
| CHGB | 108 | 110 | 55.9 | 5/27 | EEC Enterochromaffin (EC) 96%; EEC N 92%; EEC L 75% |
| NEUROD1 | 95 | 140 | 52.8 | 6/27 | EEC N 83%; EEC Enterochromaffin (EC) 83%; EEC L 74% |
| PCSK1N | 130 | 170 | 51.3 | 6/27 | EEC N 100%; EEC L 99%; EEC Enterochromaffin (EC) 94% |
| FXYD3 | not in top 200 | not in top 200 | 50.3 | 26/27 | Foveolar Cells 98%; Brunners Gland Cells 98%; EEC N 97%; ≥50% in 26 of 27 labels |
| CPE | 172 | 27 | 74.9 | 5/27 | EEC L 98%; EEC N 96%; EEC Progenitors 84% |
| SCG5 | 64 | 107 | 55.9 | 6/27 | EEC L 94%; EEC N 94%; EEC Enterochromaffin (EC) 77% |
| CA2 | not in top 200 | not in top 200 | 3.1 | 25/27 | Mid Crypt Colonocytes 98% |
| SLC26A2 | not in top 200 | not in top 200 | 11.8 | 24/27 | Mid Crypt Colonocytes 95%; Crypt Top Colonocytes 90%; Lower Crypt Colonocytes 85% |
| SLC4A4 | not in top 200 | not in top 200 | 5.6 | 27/27 | Mid Crypt Colonocytes 83%; Crypt Top Colonocytes 82%; Lower Crypt Colonocytes 77% |

- The seven EEC genes are each detected in about half of this label's cells, and in more of the cells of every specific EEC subtype.
- CA2, SLC26A2 and SLC4A4 are barely detected here and peak in colonocytes.

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| CHGA | listed (canonical) | direct: pan-EEC marker, human (Lyu 2022) and mouse | rank 171 (logFC) | 45%, 6th; EC 100% | correct pan-EEC marker; higher in every EEC subtype |
| CHGB | listed (canonical) | direct: human (Lyu 2022; Tingler 2026) | rank 108 / 110 | 56%, 5th; EC 96% | correct pan-EEC marker; higher in subtypes |
| NEUROD1 | listed (canonical) | direct: mouse (Hayashi 2022; Li 2019) | rank 95 / 140 | 53%, 6th; EEC N 83% | correct EEC lineage marker; human support not found in text |
| PCSK1N | listed | direct: human (Lyu 2022) | rank 130 / 170 | 51%, 6th; EEC N 100% | supported |
| FXYD3 | listed | none found | not in top 200 | 50%, 26th; ≥50% in 26 of 27 labels | not an EEC marker here; drop |
| CPE | listed | direct: mouse only, preprint (Hasnah 2025) | rank 172 / 27 | 75%, 5th; EEC L 98% | supported, weakly cited |
| SCG5 | listed | direct: human EC cells (Lyu 2022) | rank 64 / 107 | 56%, 6th; EEC L 94% | supported |
| CA2 | listed | none for EEC; colonocyte marker (Mitrofanova 2023; Dalerba 2011) | not in top 200 | 3%, 25th; Mid Crypt Colonocytes 98% | wrong label; colonocyte gene; drop |
| SLC26A2 | listed | none for EEC; colonocyte marker (Mitrofanova 2023) | not in top 200 | 12%, 24th; Mid Crypt Colonocytes 95% | wrong label; colonocyte gene; drop |
| SLC4A4 | listed | none for EEC; epithelial transporter (Rui 2023) | not in top 200 | 6%, 27th (lowest); Mid Crypt Colonocytes 83% | wrong label; colonocyte gene; drop |

- The seven EEC genes (CHGA, CHGB, NEUROD1, PCSK1N, CPE, SCG5 and, by name only, FXYD3) are mostly sound pan-EEC markers. But each is detected in only about half of this label's cells, and in more cells of every specific EEC subtype. This fits the CAP rationale: a leftover group of EECs that did not resolve into a subtype.
- CA2, SLC26A2 and SLC4A4 look like a copy error from a colonocyte row. No literature ties them to EECs. In this dataset they are barely detected in this label and peak in colonocytes. They should be removed from the CAP marker list.
- FXYD3 is detected almost everywhere in the epithelium. It does not mark EECs.
- The CL mapping (CL:0000164 enteroendocrine cell) fits a broad, unresolved EEC group. Taking the annotation at face value, no change is suggested.
- JC's comment on the authors' table notes that ghrelin/motilin (X/M) cells are missing as a subtype. Some of this label's cells may be those cells. That was not checked here.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0000164 *enteroendocrine cell*
- **Parents:** CL:0000163 *endocrine cell*; CL:1100001 *secretory epithelial cell*
- **Against CAP:** No change. The CAP term is still the best match.
- **Definition:** "An endocrine cell that is located in the epithelium of the gastrointestinal tract or in the pancreas."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** CHGA, CHGB, NEUROD1, PCSK1N, CPE, SCG5
- **none found:** FXYD3, CA2, SLC26A2, SLC4A4

## Gaps

- GHRL and MLN expression in this label has not been checked. It would test JC's point that X/M cells sit in this group.
- Human single-cell evidence for NEUROD1 and CPE as EEC markers is likely in figures, which ASTA does not index.
- Bibert et al. (FXYD3), Rui et al. 2023 and Gawenis et al. (SLC4A4) were cited without DOIs; they were not looked up.
- The papers Mitrofanova et al. 2023 cite for colonocyte markers were not read.
- Whether this label's cells are mainly small intestine or colon was not checked.
