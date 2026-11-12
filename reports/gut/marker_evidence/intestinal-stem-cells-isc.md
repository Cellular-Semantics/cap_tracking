# Intestinal Stem Cells (ISC): marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Intestinal Stem Cells (ISC)", CAP label 951566, 9,717 cells
- **CAP term:** CL:0002250 *intestinal crypt stem cell*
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
| CL term | CL:0002250 intestinal crypt stem cell; anatomy UBERON:0011184 epithelium of crypt of Lieberkuhn |
| comments | "VG: CLDN3, TSPAN8 and LGALS4, no stem cell markers. OLFM4: although enriched, no stem cell exclusive." / "RZ: LGR5 may be lowly and sparsely expressed in ileum stem cells." / "JC: Should we incorporate the progenitor populations into their own progenitor category?" |

On the parent "Proliferative Epithelial" row, the only comment is "Undifferentiated??". On the top "Epithelial" row, JRT notes that "the vast majority of markers here refer to the colon" and that the small intestine data is "largely ... derived from the ileum".

The CAP markers match this table exactly. The table cites no papers for them. A reviewer (VG) says that CLDN3 and TSPAN8 are not stem cell markers, and that OLFM4 is not exclusive to stem cells.

## HGCA preprint text

No sentences in the preprint's main text were found that mention "intestinal stem cells" by this label name or any of its seven markers.

## Literature (ASTA)

### LGR5: direct support (mouse, lineage tracing)

1. **Barker et al. 2007**, "Identification of stem cells in small intestine and colon by marker gene Lgr5", *Nature*. DOI 10.1038/nature06196, PMID 17934449. This is the primary source. ASTA holds only an abstract-style text of it, inside the ISCO 2008 congress abstract book (Clevers abstract):
   > "Two knock-in alleles revealed exclusive expression of Lgr5 in cycling, columnar cells at the crypt base. … The Lgr5+ve crypt base columnar cell (CBC) generated all epithelial lineages over a 60-day period, implying that it represents the stem cell of the small intestine and colon."
2. **Hatano et al. 2017**, "Multifaceted Interpretation of Colon Cancer Stem Cells", *Int J Mol Sci* (review). DOI 10.3390/ijms18071446, PMC5535937, PMID 28678194. Section "An Active Intestinal Stem Cell Marker, Leucine-Rich Repeat-Containing G-Protein-Coupled Receptor 5 (Lgr5)":
   > "Lgr5 is the most established marker of active intestinal stem cells. … a transgenic mouse study demonstrated that expression of Lgr5 was confined to CBCs, which have abilities of self-renewal and multipotency to differentiate."

   This review cites Barker 2007 for the claim.
3. **Baker et al. 2015**, "Characterization of LGR5 stem cells in colorectal adenomas and carcinomas", *Sci Rep*. DOI 10.1038/srep08654, PMC4345329, PMID 25728748. Human, in situ hybridization. Abstract:
   > "We found that a small number of cells express LGR5 at the base of normal colonic crypts."
4. **Olsen Hult et al. 2011**, "EP Receptor Expression in Human Intestinal Epithelium and Localization Relative to the Stem Cell Zone of the Crypts", *PLoS ONE*. DOI 10.1371/journal.pone.0026816, PMC3201980, PMID 22046368. Human. Section "Identification of putative stem cells in the crypts of human small and large intestine":
   > "In human normal colon crypts we detected Lgr5 positive cells at the crypt base, varying from 3-6 positive cells per crypt (Fig. 1c)."

   In human small intestine the same paper found Lgr5 protein at about position +4, and no Lgr5 mRNA by PCR in the fraction holding crypt base columnar and Paneth cells. That fits the HGCA reviewer RZ's note that LGR5 "may be lowly and sparsely expressed in ileum stem cells".

The stem cell claim is shown by lineage tracing in mouse. In human, LGR5 is shown at the colon crypt base by in situ hybridization and antibody staining; small intestine data is less clear.

### ASCL2: direct support (mouse)

1. **van der Flier et al. 2009**, "Transcription factor achaete scute-like 2 controls intestinal stem cell fate", *Cell*. DOI 10.1016/j.cell.2009.01.031, PMID 19269367. This is the primary source. ASTA holds no text for it; the claims below are second-hand.
2. **Clevers 2009**, "Searching for adult stem cells in the intestine", *EMBO Mol Med*. DOI 10.1002/emmm.200900034, PMC3378138, PMID 20049728. Section "Genetic wiring of intestinal Lgr5 stem cells":
   > "One of the genes within this stem cell signature encodes the Achaete scute-like 2 (Ascl2) transcription factor. … induced deletion of the Ascl2 gene in adult small intestine led to disappearance of the Lgr5 stem cells within days. … The combined results from these gain-and loss-of-function experiments imply that Ascl2 controls the fate of intestinal stem cell."
3. **Spit et al. 2018**, "Tales from the crypt: intestinal niche signals in tissue renewal, plasticity and cancer", *Open Biol* (review). DOI 10.1098/rsob.180120, PMC6170508, PMID 30209039. Section "Stem cell-specific Wnt target genes":
   > "The Wnt target gene Ascl2 is expressed in a Wnt-dependent and highly restricted fashion in ISCs"

Mouse only. The mouse study by Murata et al. (in the same search) notes that Ascl2 RNA in resting stem cells is lower in small intestine than in colon. No human source was found in the same search.

### SMOC2: direct support (human, protein)

1. **Jang et al. 2020**, "SMOC2, an intestinal stem cell marker, is an independent prognostic marker associated with better survival in colorectal cancers", *Sci Rep*. DOI 10.1038/s41598-020-71643-1, PMC7471277, PMID 32884102. Human, immunohistochemistry. Section "SMOC2 expression in normal mucosa and precancerous lesions":
   > "Immunohistochemical analysis on normal small (Fig. 2a) and large intestines (Fig. 2b) clearly showed a specific marking of SMOC2-positive cells at the crypt bases."

   Discussion:
   > "In the mouse small intestine, SMOC2 was proven to be specifically expressed in the stem cells of the crypt. Here, in the human small and large intestines we observed the same localization of SMOC2-positive cells, confined to the crypt bases, suggesting that SMOC2 is likely to be an ISC marker of human intestines."

   The mouse source for this is their ref 16. ASTA linked that reference to an unrelated paper, so I could not identify it. Crypt-base staining does not by itself separate stem cells from Paneth cells in the small intestine.

2. **Giroux et al. 2018**, "Mouse Intestinal Krt15+ Crypt Cells Are Radio-Resistant and Tumor Initiating", *Stem Cell Reports*. DOI 10.1016/j.stemcr.2018.04.022, PMC5993649, PMID 29805107. Mouse. Introduction (found in the TSPAN8 search):
   > "CBCs are also characterized by the expression of Ascl2, Olfm4 (van der Flier et al., 2009), and Smoc2 (Munoz et al., 2012)."

   ASTA links "Munoz et al., 2012" to an unrelated paper, so I have no checked identifier for it.

A first, broader search ("SMOC2 intestinal stem cell marker Lgr5 signature") found nothing on SMOC2.

### RGMB: indirect support only (human, progenitors)

1. **Wang et al. 2019**, "Single-cell transcriptome analysis reveals differential nutrient absorption functions in human intestine", *J Exp Med*. DOI 10.1084/jem.20191130, PMC7041720, PMID 31753849. Human ileum, colon and rectum, scRNA-seq. Section "Single-cell characterization of human intestinal epithelium":
   > "Progenitor cells expressed both stem-and proliferationrelated genes (e.g., SOX4, SOX9, CDK6, SOCS2, and RGMB) as well as differentiation-related factors"

   This calls RGMB a stem- and proliferation-related gene, but reports it in progenitor cells, not in the stem cell cluster. The full gene lists are in their Fig. S3 and Table S4, which ASTA does not index.
2. No paper in the ASTA index was found naming RGMB as an intestinal stem cell marker. Two searches were run; the first timed out with no result.

### OLFM4: direct support (human), but not specific

1. **van der Flier et al. 2009**, "OLFM4 is a robust marker for stem cells in human intestine and marks a subset of colorectal cancer cells", *Gastroenterology*. DOI 10.1053/j.gastro.2009.05.035, PMID 19450592. This is the primary source. ASTA holds no text for it; it is cited by every paper below.
2. **Olsen Hult et al. 2011** (*PLoS ONE*, DOI 10.1371/journal.pone.0026816, see LGR5). Human, in situ hybridization:
   > "Olfm4 is expressed in the +4 position in normal human small intestine and at the crypt base of normal colon tissue. This is the same expression pattern found for Lgr5 using immunohistochemistry."
3. **Lim et al. 2020**, "Comparison of human and mouse fetal intestinal tissues reveals differential maturation timelines", *bioRxiv* preprint. DOI 10.1101/2020.06.18.157818. Section "The intestinal stem cell marker OLFM4 is expressed in human crypt base columnar cells before birth":
   > "Human OLFM4 expression was detected in the crypts by week 24 of gestation, and was clearly localized to crypt base columnar cells at week 32 and in the adult (Figure 3A)."
4. **Wang et al. 2018**, "Olfactomedin-4 in digestive diseases: A mini-review", *World J Gastroenterol*. DOI 10.3748/wjg.v24.i17.1881, PMC5937205, PMID 29740203. Section "Colorectal cancer":
   > "OLFM4 is enriched in human colon crypts, although it is not expressed in the murine colon … It has been universally accepted that OLFM4 is a useful marker of intestinal stem cells (ISCs) in humans, similar to LGR5"

So OLFM4 marks the crypt base in human small intestine and colon. Mouse evidence does not carry over to colon. The HGCA reviewer VG notes it is "although enriched, no stem cell exclusive", and in this dataset Enterocyte Progenitors and TA cells detect it more often.

### CLDN3: none found; one review points the other way

1. No paper in the ASTA index was found saying CLDN3 marks intestinal stem cells. The closest hit is about a different claudin: claudin-7 (CLDN7) is needed for stem cell function in mouse (Xing et al., "Tight Junction Protein Claudin-7 Is Essential for Intestinal Epithelial Stem Cell Self-Renewal and Differentiation", PMC7160575; not looked up further).
2. **Li 2021**, "Context-Dependent Roles of Claudins in Tumorigenesis", *Front Oncol* (review). DOI 10.3389/fonc.2021.676781, PMC8329526, PMID 34354941. Section "Expansion of Cancer Stem Cells":
   > "In contrast, some claudins negatively regulate CSC programs with tissue specificity. Claudin-3 expression was positively associated with colonocyte differentiation."

   This links CLDN3 to differentiation, not stemness. It is a review in a cancer context; the primary source was not checked. I count it as weakly contradicting.

One search was run. In this dataset CLDN3 is detected in at least half the cells of 26 of 27 labels. The HGCA reviewer VG says it is not a stem cell marker.

### TSPAN8: none found

1. Two searches ("TSPAN8 intestinal stem cells crypt expression"; "tetraspanin 8 expression human colon epithelium single cell") found no paper linking TSPAN8 to intestinal stem cells. Results were about colon cancer or general stem cell markers.

In this dataset TSPAN8 is detected in at least half the cells of 23 of 27 labels. The HGCA reviewer VG says it is not a stem cell marker.

### Context: human stem cells and mouse markers

**Burclaff et al. 2022**, "A Proximal-to-Distal Survey of Healthy Adult Human Small Intestine and Colon Epithelium by Single-Cell Transcriptomics", *Cell Mol Gastroenterol Hepatol* (ASTA lists the bioRxiv venue, 2021). DOI 10.1016/j.jcmgh.2022.02.007, PMC9043569, PMID 35176508. Abstract:
> "Human intestinal stem cells (ISCs) are not specifically marked by many murine ISC markers."

This is a general caution: most marker evidence above comes from mouse. Which mouse markers fail in human is likely in their figures, which ASTA does not index.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label on CAP (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| LGR5 | 5 | 10 | 66.4 | 1/27 | Brunners Gland Cells 41% |
| ASCL2 | 9 | 4 | 75.7 | 1/27 | EEC Progenitors 59% |
| SMOC2 | 4 | 34 | 51.9 | 2/27 | Paneth Cells 67% |
| RGMB | 16 | 2 | 83.5 | 1/27 | Paneth Cells 72% |
| CLDN3 | not in top 200 | not in top 200 | 93.6 | 12/27 | Colonocyte Progenitors 99%; Microfold Cells 99%; Lower Crypt Colonocytes 98% (+8 more); >=50% in 26 of 27 labels |
| TSPAN8 | not in top 200 | 29 | 98.9 | 5/27 | Colonocyte Progenitors 100%; Enterocyte Progenitors 100%; Foveolar Cells 99% (+1 more); >=50% in 23 of 27 labels |
| OLFM4 | 10 | 3 | 90.0 | 3/27 | Enterocyte Progenitors 99%; Transiently Amplifying Cells 94%; >=50% in 11 of 27 labels |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| LGR5 | listed; RZ: may be low and sparse in ileum | direct: Barker 2007 (mouse lineage tracing); Baker 2015, Olsen Hult 2011 (human colon crypt base) | rank 5 (logFC), 10 (score) | 66%, 1st; next Brunners Gland Cells 41% | supported; the best marker here |
| ASCL2 | listed | direct, mouse: van der Flier 2009 (via Clevers 2009, Spit 2018); no human source found | rank 9, 4 | 76%, 1st; next EEC Progenitors 59% | supported (mouse); good in this dataset |
| SMOC2 | listed | direct: Jang 2020 (human crypt-base IHC); Giroux 2018 citing Munoz 2012 (mouse) | rank 4, 34 | 52%, 2nd; Paneth Cells 67% | supported; not specific vs Paneth Cells |
| RGMB | listed | indirect: Wang 2019 lists it as a stem/proliferation gene in human progenitors | rank 16, 2 | 84%, 1st; Paneth Cells 72% | weakly cited; useful in DE |
| CLDN3 | listed; VG: not a stem cell marker | none found; Li 2021 links it to colonocyte differentiation | not in top 200 | 94%, 12th; broad | not a stem cell marker; consider removing |
| TSPAN8 | listed; VG: not a stem cell marker | none found | not in top 200 (logFC), 29 (score) | 99%, 5th; broad | not a stem cell marker; consider removing |
| OLFM4 | listed; VG: enriched but not exclusive | direct, human: van der Flier 2009 (via others); Olsen Hult 2011; Lim 2020 | rank 10, 3 | 90%, 3rd; Enterocyte Progenitors 99%, TA 94% | supported in human; not specific vs progenitors |

- The three canonical markers (LGR5, ASCL2, SMOC2) all have direct support. LGR5 and ASCL2 are also the most specific in this dataset.
- OLFM4 is a well-cited human stem cell marker, but here it is higher in Enterocyte Progenitors and TA cells.
- CLDN3 and TSPAN8 have no literature support and are broad in this dataset. The authors' own reviewer (VG) says they are not stem cell markers. They could be dropped from the CAP marker list.
- SMOC2 and RGMB are shared with Paneth Cells in this dataset.
- The CAP term CL:0002250 *intestinal crypt stem cell* fits the markers. This was not re-checked against the ontology here.

## Gaps

- van der Flier 2009 (ASCL2, *Cell*) and van der Flier 2009 (OLFM4, *Gastroenterology*) have no text in ASTA; their claims are taken from papers citing them.
- Barker 2007 is read only through an abstract in a congress book.
- Munoz et al. 2012 (SMOC2, mouse) could not be identified; ASTA links it to the wrong paper.
- No human source was found for ASCL2.
- Burclaff 2022 says human stem cells are not marked by many mouse markers; which ones is likely in its figures, not checked.
- RGMB: Wang 2019's Fig. S3 and Table S4 were not checked.
- Three ASTA searches timed out (one each for LGR5, RGMB and OLFM4); each was replaced with a different query.
