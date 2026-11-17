# Transiently Amplifying Cells (TA): marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Transiently Amplifying Cells (TA)", CAP label 951555, 18,299 cells
- **CAP term:** CL:0000510 *paneth cell* (wrong: copied from Paneth Cells, see below)
- **Best term in CL v2026-11-13:** CL:4047017 *transit amplifying cell of gut*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## The CAP annotation is a copy error

The CAP term, markers and rationale for this label were copied from the Paneth Cells label. The curated markers are Paneth cell markers, not TA markers. The rationale even says "Paneth cells are found mostly in small intestine". The authors' table maps this label to CL:4047017 *transit amplifying cell of gut* and lists cell-cycle markers instead.

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | DEFA5, LYZ, PLA2G2A |
| marker genes | DEFA5, DEFA6, LYZ, PRSS2, ITLN2, REG3A, PLA2G2A |
| negative markers | none |
| rationale | "Paneth cells are found mostly in small intestine and are identified here with defensins DEFA* alongside high PLA2G2A. These are even rarer than tuft cells" |
| rationale DOIs | none |

All of this belongs to Paneth Cells.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Proliferative Epithelial › Transiently Amplifying Cells (TA) |
| `hgca_celltype_v0` | Transiently Amplifying Cells (TA) |
| Markers | MCM5, TOP2A, CCNA2, PCLAF, HELLS, PCNA, MKI67 |
| Negative markers | none given |
| CL term | CL:4047017 transit amplifying cell of gut |
| CL comment | "Transit amplifying cell is very broad' CL should probably have one specific to the gut" (links cell-ontology issue #2563) |

Comments on the row:

- VG: "I'd suggest separating "cycling" (TOP2A, PCLAF, MKI67) and "TA" (OLFM4, LEFTY1, PARD6B)."
- RZ: "In some papers, TAs are further grouped to secretory TA (ATOH1, TFF3, CLCA1 + cycling markers), absorptive TA (NOTCH1 + cycling markers), cycling TA."
- AA: "I think TAs can be very hard to separate as there is a lot of overlap between cycling markers and most TAs captured tend to lean towards absorptive. … I think this needs a group discussion"

The parent "Proliferative Epithelial" row has only the comment "Undifferentiated??".

None of the CAP markers appear in this table. The table cites no papers for its markers.

## HGCA preprint text

No sentence in the preprint's main text was found that mentions this label or any of its CAP markers.

## Literature (ASTA)

### CAP markers (DEFA5, LYZ, PLA2G2A, DEFA6, PRSS2, ITLN2, REG3A): Paneth cell markers, not TA

One search ("DEFA5 lysozyme expression in transit-amplifying cells intestinal crypt") found no paper linking DEFA5 or LYZ to transit-amplifying cells. All hits placed them in Paneth cells. Examples:

1. **Coope et al.** "ER stress activation in the intestinal mucosa but not in mesenteric adipose tissue is associated with inflammation in Crohn's disease patients" (human; ASTA CorpusId 203569352, no DOI fetched). Section "Chaperones modulation in the intestinal mucosa and MAT of Crohn's disease patients":
   > "The α-defensins are specifically secreted by Paneth cells localized in the base of the intestinal crypts [23]."
2. **Xie et al.** "Ezetimibe blocks the internalization of NPC1L1 and cholesterol in mouse small intestine" (mouse; CorpusId 9114925, no DOI fetched). Section "Longitudinal expression of NPC1L1, ACAT1, and ACAT2 in mouse intestine":
   > "Ki67 and lysozyme were used as markers for proliferating cells (including stem cells and transit-amplifying cells) and Paneth cells, respectively."

   This uses lysozyme to tell Paneth cells *apart* from TA cells. It contradicts LYZ as a TA marker.

Two other results bear on the CAP list:

- **Wang et al. 2019** (full citation under MKI67 below) lists PLA2G2A among markers of "progenitor cells (SOX9, CDK6, MUC4, FABP5, PLA2G2A, and LCN2)", a group they keep separate from TA cells. This may explain why PLA2G2A is detected in 68% of TA cells here.
- **Zhao et al. 2025** (full citation under MKI67 below) uses DEFA5, ITLN2 and REG3A for Paneth cells: "Paneth cells (DEFA5, ITLN2, REG3A) and Microfold-like cells (CCL20) are observed in ileum, pre-pouch and pouch."

Verdict: the CAP markers are a copy error from Paneth Cells. No literature supports them for TA cells.

### MKI67: direct support (human)

1. **Wang et al. 2019**, "Single-cell transcriptome analysis reveals differential nutrient absorption functions in human intestine", *J Exp Med*. DOI 10.1084/jem.20191130, PMC7041720, PMID 31753849. Human ileum, colon and rectum. Section "Single-cell characterization of human intestinal epithelium":
   > "transientamplifying (TA) cells (KI67, PCNA, TOP2A, CCNA2, and MCM5)"
2. **Zhao et al. 2025**, "Multiomic analysis reveals cellular, transcriptomic and epigenetic changes in intestinal pouches of ulcerative colitis patients", *Nat Commun*. DOI 10.1038/s41467-025-56212-2, PMC11751449, PMID 39837850 (preprint: medRxiv, DOI 10.1101/2023.11.11.23298309). Human ileum and pouch. Section "Cell-type annotation based on scRNA-seq data":
   > "Transit-amplifying cells were classified based on the highest expression of MKI67, TOP2A, and TUBA1B."
3. **de Vries et al. 2025**, "Human colon stem cells are the predominant epithelial responders to bacterial antigens", *Front Immunol*. DOI 10.3389/fimmu.2025.1677943, PMC12568582, PMID 41169355. Human colon organoids. Section "Single cell RNA sequencing shows that intestinal stem cells give a higher inflammatory response compared to enterocytes":
   > "The stem cells and the transit amplifying cells are composed of two clusters each. The distinctive feature that determines this separation is the cycling activity of cells, which is marked by the expression of MKI67"

   This shows MKI67 also marks cycling stem cells. It is a proliferation marker, not a TA-specific one.
4. **Bao et al. 2024**, "Amino acid transporter SLC7A5 regulates cell proliferation and secretary cell differentiation and distribution in the mouse intestine", *Int J Biol Sci*. DOI 10.7150/ijbs.94297, PMC11008275, PMID 38617535. Mouse. Section "Slc7a5 ΔIEC mice have increased cell proliferation in the crypt …":
   > "Generally, the upper two thirds of the crypt is referred to as the transit amplifying cell zone, where the cells, called transit amplifying cells, proliferate rapidly and therefore can be visualized with Ki67 labeling (Fig. 2A)."

### TOP2A: direct support (human)

1. **Wang et al. 2019** (above) lists TOP2A for TA cells in human ileum, colon and rectum.
2. **Zhao et al. 2025** (above) uses TOP2A with MKI67 for TA cells.
3. **Qiu et al. 2026**, "Single-nucleus transcriptomics reveals multicellular remodeling beyond the aganglionic segment in Hirschsprung disease", *Sci Rep*. DOI 10.1038/s41598-026-69658-1 (no PMID in ASTA). Human colon, single-nucleus. Section "Epithelial cells in HSCR ganglionic segments …":
   > "TOP2A and MKI67 for cycling transit-amplifying cells"

   They mark a separate non-cycling "transit-amplifying" cluster with CLCA1. This matches the reviewers' wish to split cycling from TA.

### MCM5, PCNA, CCNA2: direct support (human), one source

1. **Wang et al. 2019** (above) is the only human source found. It names all three, with KI67 and TOP2A, as TA markers. These five genes match five of the seven markers in the authors' table, so this paper is a likely source for the table.
2. **Ghobashi et al. 2024**, "Single-Cell Profiling Reveals the Impact of Genetic Alterations on the Differentiation of Inflammation-Induced Murine Colon Tumors", *Cancers*. DOI 10.3390/cancers16112040, PMC11171101, PMID 38893159. Mouse colon *tumours*. Section "Single-Cell Survey of Colon Tumor Epithelial Cells":
   > "Transit-amplifying cells (TA; cluster 2) were enriched for proliferating markers; Ccna2, Pcna, Hmgn2, Mcm5, Top2a, Mki67"

   Tumour tissue, so this is indirect.
3. For PCNA in normal mouse crypts: **Zhang et al. 2022**, "CDC42 controlled apical-basal polarity regulates intestinal stem cell to transit amplifying cell fate transition via YAP-EGF-mTOR signaling", *Cell Rep*. DOI 10.1016/j.celrep.2021.110009, PMC8826493, PMID 35021092. Section "Loss of CDC42 in ISCs increases proliferation in TA cells at the expense of ISCs":
   > "Pcna + active-cycling TA cells (Figure 2C; Figure S2D) and Ki67 + cells (Figure 2D; Figure S2D)"

### PCLAF: indirect support (mouse)

1. **Kim et al. 2018**, "PAF-Myc-Controlled Cell Stemness Is Required for Intestinal Regeneration and Tumorigenesis", *Dev Cell*. DOI 10.1016/j.devcel.2018.02.010, PMC5854208, PMID 29533773. Mouse. Abstract (PAF is the protein made by PCLAF):
   > "We found that PAF is expressed in intestinal stem and progenitor cells (ISCs and IPCs) and markedly upregulated during intestinal regeneration and tumorigenesis."

   It says stem and progenitor cells, not TA cells by name.
2. No single-cell paper in the ASTA index was found naming PCLAF as a TA marker. Two searches were run. Single-cell papers often show such markers in dot-plot figures, which ASTA does not index.

### HELLS: none found

Two searches found nothing tying HELLS to normal TA or crypt cells. The only gut hit was a colorectal cancer cell-line study: **Liu et al. 2019**, "Downregulation of the Helicase Lymphoid-Specific (HELLS) Gene Impairs Cell Proliferation and Induces Cell Cycle Arrest in Colorectal Cancer Cells", *OncoTargets and Therapy*, DOI 10.2147/OTT.S223668, PMID 32063710. Only its title came back. It links HELLS to proliferation, not to a cell type.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.
- Only the CAP (Paneth) markers were measured here. The authors' TA markers were measured on 2026-11-17; see the update section below.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| DEFA5 | not given | not given | 33.5 | 5/27 | Paneth Cells 99%; Secretory Progenitors 42%; ISC 37% |
| LYZ | not given | not given | 21.2 | 10/27 | Paneth Cells 98%; M Cells 90%; Brunners Gland Cells 87% |
| PLA2G2A | not given | not given | 67.8 | 3/27 | Paneth Cells 98%; Colonocyte Progenitors 69% |
| DEFA6 | not given | not given | 19.3 | 5/27 | Paneth Cells 99%; Secretory Progenitors 29%; ISC 26% |
| PRSS2 | not given | not given | 2.0 | 6/27 | Paneth Cells 24% |
| ITLN2 | not given | not given | 2.1 | 6/27 | Paneth Cells 90% |
| REG3A | not given | not given | 25.9 | 3/27 | Paneth Cells 98%; Secretory Progenitors 30% |

Every CAP marker is far higher in Paneth Cells than in this label.

## Summary

CAP markers (copied from Paneth Cells):

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| DEFA5 | not listed | none for TA; Paneth marker | not given | 34%; Paneth 99% | copy error; remove |
| LYZ | not listed | contradicts: used to tell Paneth from TA cells (Xie, mouse) | not given | 21%; Paneth 98% | copy error; remove |
| PLA2G2A | not listed | indirect: a "progenitor" marker in Wang 2019, separate from TA | not given | 68%; Paneth 98% | copy error; remove |
| DEFA6 | not listed | none for TA | not given | 19%; Paneth 99% | copy error; remove |
| PRSS2 | not listed | none for TA | not given | 2% | copy error; remove |
| ITLN2 | not listed | none for TA; Paneth marker (Zhao 2025) | not given | 2%; Paneth 90% | copy error; remove |
| REG3A | not listed | none for TA; Paneth marker (Zhao 2025) | not given | 26%; Paneth 98% | copy error; remove |

Authors' TA markers (measured on 2026-11-17; see the update section below):

| marker | authors' table | literature | verdict |
|---|---|---|---|
| MKI67 | listed; VG calls it "cycling" | direct, human: Wang 2019, Zhao 2025, Qiu 2026; mouse: Bao 2024 | supported; also marks cycling stem cells |
| TOP2A | listed; VG calls it "cycling" | direct, human: Wang 2019, Zhao 2025, Qiu 2026 | supported; proliferation marker |
| MCM5 | listed | direct, human: Wang 2019; mouse tumour: Ghobashi 2024 | supported, one human source |
| PCNA | listed | direct, human: Wang 2019; mouse: Zhang 2022 | supported, one human source |
| CCNA2 | listed | direct, human: Wang 2019; mouse tumour: Ghobashi 2024 | supported, one human source |
| PCLAF | listed; VG calls it "cycling" | indirect, mouse: Kim 2018 (stem and progenitor cells) | plausible, weakly cited |
| HELLS | listed | none found | uncited |

- The CAP term, markers and rationale for this label are a copy of Paneth Cells. They should be replaced. The authors' table points to CL:4047017 *transit amplifying cell of gut*.
- Five of the authors' seven markers (MKI67, TOP2A, MCM5, PCNA, CCNA2) match the TA list in Wang et al. 2019, a human ileum, colon and rectum single-cell study.
- All seven are general cell-cycle genes. They mark any cycling cell, including cycling stem cells (de Vries 2025). They do not mark TA identity on their own. Reviewer VG suggests OLFM4, LEFTY1 and PARD6B as TA markers apart from the cycling genes; these were not searched here.

## Update 2026-11-17: what the markers and rationale should be

The obs columns `hgca_celltype_v1--rationale`, `--marker_gene_evidence`, `--canonical_marker_genes` and the CL columns hold the same copied Paneth values as CAP for all 18,299 cells. So the data itself has no correct TA annotation to recover. The proposal below is built from the authors' Supplemental Table 2 (markers and reviewer comments), this dataset's DE against the rest, and per-label detection measured on 2026-11-17 (`cap expression`, 18 genes, all 270k cells; raw output `reports/gut/raw/markers_3546/expression/ta_candidates.json`). It is a draft for the authors, not a correction.

### Detection of candidate markers

Percent of cells with any detection. Rank is TA's place among 27 labels (Neutrophils excluded).

| gene | TA | ISC | Enterocyte Prog. | Colonocyte Prog. | Secretory Prog. | rank | highest other label | DE rank (logFC / score) |
|---|---|---|---|---|---|---|---|---|
| MKI67 | 75.2 | 5.5 | 24.2 | 33.1 | 59.7 | 1 | Secretory Prog. 60 | 25 / 9 |
| TOP2A | 72.0 | 4.5 | 18.4 | 26.6 | 57.5 | 1 | Secretory Prog. 57 | 5 / 14 |
| UBE2C | 62.6 | 2.1 | 5.2 | 26.2 | 47.2 | 1 | Secretory Prog. 47 | 4 / 23 |
| CCNA2 | 54.1 | 1.8 | 3.9 | 18.8 | 38.9 | 1 | Secretory Prog. 39 | 13 / 74 |
| PCLAF | 73.2 | 7.9 | 34.6 | 35.8 | 51.7 | 1 | Secretory Prog. 52 | 69 / 17 |
| HELLS | 54.7 | 15.1 | 51.1 | 42.7 | 48.2 | 1 | M cells 53 | 186 / 171 |
| PCNA | 69.4 | 35.9 | 69.8 | 65.6 | 63.3 | 2 | Enterocyte Prog. 70 | – / 161 |
| MCM5 | 43.7 | 16.1 | 49.6 | 41.8 | 39.6 | 2 | Enterocyte Prog. 50 | – / – |
| OLFM4 | 93.8 | 90.0 | 99.1 | 77.2 | 67.4 | 2 | Enterocyte Prog. 99 | 81 / 11 |
| STMN1 | 89.9 | 53.4 | 68.2 | 62.0 | 85.0 | 1 | EEC Prog. 89 | 70 / 5 |
| HMGB2 | 94.1 | 49.7 | 66.4 | 75.3 | 83.3 | 1 | Secretory Prog. 83 | 66 / 1 |
| LGR5 | 19.1 | 66.4 | 24.2 | 18.0 | 12.6 | 6 | ISC 66 | – / – |
| SMOC2 | 5.2 | 51.9 | 4.8 | 16.8 | 5.9 | 9 | Paneth 67 | – / – |
| ASCL2 | 31.1 | 75.7 | 42.9 | 27.3 | 26.2 | 8 | ISC 76 | – / – |
| ATOH1 | 2.5 | 1.8 | 1.4 | 3.2 | 39.7 | 11 | Mature Goblet 58 | – / – |
| LEFTY1 | 10.9 | 32.7 | 7.8 | 84.1 | 8.5 | 10 | Colonocyte Prog. 84 | – / – |
| PARD6B | 25.3 | 23.7 | 25.2 | 30.4 | 25.7 | 14 | Brunners 39 | – / – |
| NOTCH1 | 35.6 | 39.0 | 32.3 | 47.9 | 31.6 | 3 | Colonocyte Prog. 48 | – / – |

UBE2C's DE rank by logFC is 4. STMN1 and HMGB2 lead the score ranking.

### What the data support

- **Mitotic genes separate TA best.** MKI67, TOP2A, UBE2C and CCNA2 are each detected most in TA, at 54-75%. ISC detects them in 2-6% of cells, and the progenitor labels in 4-35%. Secretory Progenitors come closest (39-60%).
- **Three of the authors' seven markers are weak.** PCNA and MCM5 are detected more in Enterocyte Progenitors, and are in about 40-50% of many labels. HELLS is detected in about half the cells of most crypt labels, ranks 186 by logFC, and has no TA literature (see above).
- **VG's "TA" genes do not mark this label.** OLFM4 is in 94% of TA cells, but also in 90-99% of ISC and Enterocyte Progenitors. LEFTY1 (11%) and PARD6B (25%) are low and not specific.
- **Negative markers separate TA from neighbours.** LGR5 (19% against 66% in ISC) and SMOC2 (5% against 52%) separate TA from ISC. ATOH1 (2.5% against 40% in Secretory Progenitors) separates it from the secretory branch.
- **Secretory Progenitors are clearly cycling** (MKI67 60%, TOP2A 57%). That fits the "remaining proliferative" clause in the new CL:0019044 definition, even though their CAP marker list has no cycling gene.

### Composition, from obs

- **Tissue:** 85% ileum (15,517 cells), 13% colorectum. Normal 61%, Crohn's disease 36%.
- **Earlier HGCA labels (`hgca_celltype_v0`):** TA 10,243; Cycling TA 3,269; Absorptive TA 2,338; Enterocytes Early 1,554; Colonocytes 715; Secretory TA 180.
- **Most cycling cells are not in this label.** Of 10,579 v0 "Cycling TA" cells, 6,840 went to Enterocyte Progenitors and 3,269 to TA.
- **Half the cells were stem cells in their source study.** 8,875 TA cells (48.5%) carry a stem-cell `author_cell_type`, mainly from Krzak 2023 (5,858) and Kong 2023 (2,824). Many of these may be cycling stem cells; this needs an annotation check (step 3) against ISC.

### Proposed annotation for the authors

**Sent 2026-11-17 (CAP feedback, by the curator):** the mapping to CL:4047017, and a comment that the markers and rationale were copied from Paneth Cells. The marker list and rationale below were not sent; they are kept here in case the authors ask.

| field | proposal |
|---|---|
| CL term | CL:4047017 *transit amplifying cell of gut* (the authors' own fill-in) |
| canonical markers | MKI67, TOP2A, UBE2C |
| marker genes | MKI67, TOP2A, UBE2C, CCNA2, PCLAF, OLFM4 |
| negative markers | LGR5, SMOC2, ATOH1 |
| rationale (draft) | "Proliferating crypt epithelial cells, mostly from ileum, sitting between stem cells and the absorptive and secretory progenitors. They have the highest cell-cycle gene expression in the epithelium (MKI67, TOP2A, UBE2C, CCNA2, PCLAF) and keep OLFM4, but have lower LGR5 and SMOC2 than ISC and lack ATOH1, unlike secretory progenitors. Cycling genes alone do not separate them from Secretory or Enterocyte Progenitors, which also cycle." |
| rationale DOI | 10.1084/jem.20191130 (Wang et al. 2019, human TA markers MKI67, TOP2A, MCM5, PCNA, CCNA2) |

Keeping PCNA, MCM5 or HELLS is the authors' call. They are true cell-cycle genes, but they do not point to TA in this dataset. UBE2C was not in the literature search above; its support here is from data only.

The v0 cross-tab inside the TA label (`--group-by hgca_celltype_v0`) returned no sub-label values from CAP, so detection per v0 sub-label was not measured.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:4047017 *transit amplifying cell of gut*
- **Parents:** CL:0002563 *intestinal epithelial cell*; CL:0009010 *transit amplifying cell*
- **Against CAP:** **Change needed.** The CAP term was copied from Paneth Cells in error; this is the authors' own term.
- **Definition:** "A transit amplifying cell of the gut epithelium, located in the wall of the intestinal crypt, just above intestinal stem cells from which they derive. These are rapidly dividing cells, capable of multiple rounds of division before differentiating into the various cell types of the gut epithelium (enterocyte, goblet, eneterodendocrine, paneth cells)."
- **Genes named in the definition:** None. The definition says these are rapidly dividing cells, which fits the authors' cycling markers (MKI67, TOP2A, MCM5, PCNA, CCNA2, PCLAF, HELLS) rather than the copied Paneth markers.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** MKI67, TOP2A, MCM5, PCNA, CCNA2
- **indirect:** PLA2G2A, PCLAF
- **none found:** DEFA5, DEFA6, PRSS2, ITLN2, REG3A, HELLS
- **contradicts:** LYZ
- The CAP markers (DEFA5, LYZ, PLA2G2A, DEFA6, PRSS2, ITLN2, REG3A) are the copied Paneth set. The markers to attach to CL:4047017 are the authors' cycling genes.

## Gaps

- The authors' TA markers (MCM5, TOP2A, CCNA2, PCLAF, HELLS, PCNA, MKI67) have not been checked for DE or detection in this dataset.
- DE ranks for the CAP markers are not in the context file.
- VG's suggested TA markers (OLFM4, LEFTY1, PARD6B) and RZ's secretory/absorptive TA markers were not searched.
- PCLAF and HELLS may appear in single-cell dot plots; ASTA does not index figures.
- DOIs for Coope et al. and Xie et al. were not fetched.
