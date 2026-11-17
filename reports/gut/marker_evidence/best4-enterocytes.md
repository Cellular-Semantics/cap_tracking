# BEST4 Enterocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "BEST4 Enterocytes", CAP label 951576, 2,691 cells
- **CAP term:** CL:4030026 *BEST4+ enterocyte*
- **Best term in CL v2026-11-13:** CL:4047051 *small intestine BEST4+ enterocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | BEST4, OTOP2 |
| marker genes | BEST4, OTOP2, KLK15, SPIB, CA7, CFTR |
| negative markers | none |
| rationale | "A BEST4 enterocyte population annotated for clusters enriched in the small intestine. CFTR marks BEST4 enterocytes differential from BEST4 colonocytes" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Enterocytes › BEST4 Enterocytes |
| `hgca_celltype_v0` | Enterocytes BEST4 |
| Markers | BEST4, OTOP2, KLK15, SPIB, CA7, CFTR |
| Negative markers | none given |
| CL term | CL:4047051 small intestine BEST4+ enterocyte (links cell-ontology issue #2410, "Distinguish BEST 4 enterocytes from BEST 4 colonocytes") |
| approvals | two 👍 |
| comment | none |

On the parent "Enterocytes" row (markers REG1A, CCL25), AA writes: "I don't think REG1A is a pan-enterocyte marker. Added CCL25 as is a good differentiator between colonocytes and enterocytes".

The CAP markers match this table exactly. The table cites no papers for them.

The authors' table gives a more specific term (CL:4047051) than the one on CAP (CL:4030026). This report does not check the mapping.

## HGCA preprint text

The preprint discusses BEST4 cells in several places:

- "High-resolution epithelial annotation distinguished BEST4 enterocytes and BEST4 colonocytes as zonation-resolved entities".
- "CFTR marked proximal BEST4 enterocytes and declined toward the distal gut, whereas colonic BEST4 were marked by VSIG2, C10orf99 (GPR15L), CA2, and HMGCS2 ( Fig. 3d )."
- In organoids grown with EREG, "151 of 152 EREG-associated BEST4 cells mapped to BEST4+ colonocytes rather than BEST4+ enterocytes. These cells lacked expression of CFTR but were enriched for VSIG2, CA2, and HMGCS2".
- "BEST4 enterocytes and BEST4 colonocytes were classified as differentiated absorptive states."

It also cites a paper titled "Interferon-responsive intestinal BEST4/CA7+ cells are targets of bacterial diarrheal toxins". The preprint text does not mention OTOP2, KLK15 or SPIB.

## Literature (ASTA)

ASTA's paper records gave titles, venues and years but no DOIs or PMIDs in this session. PMC ids below are from the open-access notices on ASTA snippets.

### BEST4: direct support (human)

1. **Ito et al. 2013**, "Lineage-Specific Expression of Bestrophin-2 and Bestrophin-4 in Human Intestinal Epithelial Cells", *PLoS ONE* 8. PMC3818177. Section "Human intestinal absorptive cells express BEST4":
   > "BEST4-positive IECs were clearly absent within the crypt region and never coexpressed lysozyme, a specific marker for Paneth cells (Figure 3B). … In addition, BEST4-positive IECs clearly co-expressed Villin at their apical side, both in the small intestine and in the colon (Figure 4B, C). These results showed that BEST4 is expressed specifically in human absorptive cells."

   Section "Both BEST2 and BEST4 are expressed in human IECs in vivo": "BEST4-positive IECs were found at the small intestinal villus, colonic surface epithelium or at the upper part of the colonic crypt."
2. **Burclaff et al. 2022**, "A Proximal-to-Distal Survey of Healthy Adult Human Small Intestine and Colon Epithelium by Single-Cell Transcriptomics", *Cell Mol Gastroenterol Hepatol* 13. PMC9043569. Section "BEST4+ Cells":
   > "Recent human scRNAseq studies have described a novel intestinal lineage, absent in mice, expressing BEST4, SPIB, and CA7, with SI-specific CFTR and colon-specific OTOP2. Because these cells often are described by their expression of BEST4, here we label these SI and colon clusters BEST4+ cells."

BEST4 marks both small-intestine and colon BEST4+ cells. It does not by itself separate this label from BEST4 Colonocytes. Note from the review below: BEST4 is a pseudogene in mouse, so all support is human (or other species with the cells).

### OTOP2: direct support (human), but described as colon-leaning

1. **Burclaff et al. 2022** (above) calls OTOP2 "colon-specific" within BEST4+ cells (quote above).
2. **Malonga et al. 2024**, "BEST4+ cells in the intestinal epithelium", *Am J Physiol Cell Physiol* 326 (review). PMC11371329. Section "Cells in the Intestinal Epithelium":
   > "Epithelial cell clustering based on transcriptomic profiles indicated that human BEST4+ cells express a unique set of genes including BEST4, Otopetrin 2 (OTOP2), Guanylate cyclase activator 2A (GUCA2A), Guanylate cyclase activator 2B (GUCA2B), Carbonic anhydrase 7 (CA7), and Spi-B transcription factor (SPIB)"

   The review cites Parikh et al. 2019 ("Colonic epithelial cell diversity in health and inflammatory bowel disease", *Nature* 567) and Elmentaite et al. 2021 ("Cells of the human intestinal tract mapped across space and time", *Nature* 597), among others.
3. A zebrafish paper (Sur et al., "Single-cell analysis of shared signatures and transcriptional diversity during zebrafish development", PMC10055256) notes that human studies "describe otop2 expression within best4+ cells only within particular parts of the intestine, though that location is posterior in humans (the colon)".

OTOP2 is a sound BEST4+ cell marker. The literature and this dataset both say it is higher in colon BEST4+ cells. It is a weak marker for the small-intestine label.

### KLK15: none found

Two searches ("KLK15 BEST4 cells intestine"; "KLK15 BEST4 OTOP2 marker gene") found no paper linking KLK15 to BEST4+ cells or to any gut epithelial cell. The search that timed out was re-run as two more snippet searches ("KLK15 expression BEST4+ CA7+ cells single-cell human intestine"; "kallikrein KLK15 colon epithelium expression"). Neither found a link to BEST4+ cells: none found after 4 searches. The only gut mention is bulk-tissue RT-PCR in the paper that cloned the gene (Yousef et al., "Molecular Cloning of the Human Kallikrein 15 Gene (KLK15)", *J Biol Chem*, DOI 10.1074/jbc.M005432200), abstract: "KLK15 … is primarily expressed in the thyroid gland and to a lower extent in the prostate, salivary, and adrenal glands and in the colon testis and kidney." That says nothing about which colon cell type expresses it. The BEST4+ cell reviews found (Malonga 2024; Qu and Wang, "BEST4⁺ cells: a potential hub of intestinal ion transport and diarrhea manipulation", PMC13469264) do not list it in their indexed text. It may appear in a figure or supplementary table of a single-cell atlas, which ASTA does not index.

### SPIB: direct support (human), shared with M cells

1. **Wang et al. 2025**, "Interferon-responsive intestinal BEST4/CA7+ cells are targets of bacterial diarrheal toxins", *Cell Stem Cell*. DOI 10.1016/j.stem.2025.02.003. Abstract (human intestinal organoids):
   > "Differentiation of BEST4/CA7+ cells requires activation of Notch signaling and the transcription factor SPIB."
2. **Malonga et al. 2024** (above) lists SPIB among BEST4+ cell genes (quote under OTOP2). Section "Cells in the Intestinal Epithelium" also warns:
   > "The expression of SPIB by BEST4+ cells led some authors to consider them as microfold (M) cells (23) since the Spi-B transcription factor has mainly been described for its role in the maturation of M cells (4)."
3. **Burclaff et al. 2022** (above), section "Paneth Cells", says cells called Paneth cells in an earlier study "are actually BEST4+ cells because they are marked by high LYZ, SPIB, BEST4, and CA7."

SPIB is a real BEST4+ cell gene and is needed for their formation. It is not specific: it is also the M cell transcription factor. This matches the dataset, where M cells detect it more (99% vs 98%).

### CA7: direct support (human)

1. **Wang et al. 2025** (above) names the population "BEST4/CA7+ cells" in its title and abstract.
2. **Burclaff et al. 2022** (above): BEST4+ lineage "expressing BEST4, SPIB, and CA7".
3. **Malonga et al. 2024** (above) lists CA7, and notes some studies named the population "CA7+ cells".

CA7 is a well-supported BEST4+ cell marker. As with BEST4, the literature gives it to both small-intestine and colon BEST4+ cells.

### CFTR: direct support (human) for the small-intestine subtype

1. **Burclaff et al. 2022** (above), section "BEST4+ Cells":
   > "cystic fibrosis transmembrane conductance regulator (CFTR) protein was shown to mark the apical tips of SI BEST4+ cells (Figure 8C) but not colonic BEST+ cells (Figure 8D)."
2. **Malonga et al. 2024** (above), section "Localization of BEST4+ Cells in the Crypt-Villus Axis":
   > "The most striking difference is the expression of CFTR by BEST4+ cells in the small intestine but not in the colon (11,15,24,25) (Fig. 2B)."

   Ref 11 is Elmentaite et al. 2021 (*Nature* 597); ref 15 matches Burclaff 2022.
3. **dos Reis et al. 2025**, "CFTR High Expresser BEST4+ cells are pH-sensing neuropod cells: new implications for intestinal physiology and Cystic Fibrosis disease", *bioRxiv* preprint. PMC11838207. Introduction: "BEST4+ cells in the proximal small intestine (but not colon) express CFTR implicating a specific role in secretion and cystic fibrosis (CF) intestinal disease pathophysiology". Their own data are from rat jejunum.

CFTR is the one marker in this list that the literature uses to split small-intestine from colon BEST4+ cells. This matches the CAP rationale and the HGCA preprint. But CFTR is also broadly expressed in other absorptive cells, so it only works within BEST4+ cells.

## This dataset: DE and expression

- DE is vs-rest, from CAP's on-demand DE for this label, ranked by logFC and by score.
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| BEST4 | 8 | 3 | 88.8 | 1/27 | BEST4 Colonocytes 80% |
| OTOP2 | 23 | 22 | 61.4 | 2/27 | BEST4 Colonocytes 69% |
| KLK15 | not ranked | not ranked | 0.2 | 22/27 | Goblet Cells 9% |
| SPIB | 15 | 1 | 98.0 | 2/27 | Microfold Cells (M Cells) 99% |
| CA7 | 10 | 2 | 90.4 | 1/27 | BEST4 Colonocytes 87% |
| CFTR | 63 | 10 | 85.8 | 1/27 | Colonocyte Progenitors 84%; Lower Crypt Colonocytes 82%; Mid Crypt Colonocytes 82%; ≥50% in 10 of 27 labels |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| BEST4 | listed | direct, human: Ito 2013; Burclaff 2022 | rank 8 (logFC), 3 (score) | 89%, 1st; BEST4 Colonocytes 80% | supported; marks BEST4+ cells, not the SI subtype |
| OTOP2 | listed | direct, human, but "colon-specific" within BEST4+ cells (Burclaff 2022) | rank 23 / 22 | 61%, 2nd; BEST4 Colonocytes 69% | supported for BEST4+ cells; points the wrong way for the SI subtype |
| KLK15 | listed | none found after 4 searches; only low bulk colon expression (Yousef 2000) | not ranked | 0.2%, 22nd | not supported; drop |
| SPIB | listed | direct, human: Wang 2025; Malonga 2024; also M cell factor | rank 15 / 1 | 98%, 2nd; M cells 99% | supported; not specific vs M cells |
| CA7 | listed | direct, human: Wang 2025; Burclaff 2022 | rank 10 / 2 | 90%, 1st; BEST4 Colonocytes 87% | supported; marks BEST4+ cells, not the SI subtype |
| CFTR | listed | direct, human: Burclaff 2022; Malonga 2024 | rank 63 / 10 | 86%, 1st; ≥50% in 10 of 27 labels | supported as the SI-vs-colon split within BEST4+ cells; not a standalone marker |

- BEST4, CA7 and SPIB are well-cited BEST4+ cell genes. None separates this label from BEST4 Colonocytes.
- OTOP2 is a canonical marker on CAP, but both the literature and this dataset say it is higher in colon BEST4+ cells. CFTR would be a better second canonical marker for the small-intestine subtype, paired with BEST4.
- KLK15 has no literature support and is barely detected here (0.2%). It should be removed from the marker list.
- The preprint names VSIG2, C10orf99, CA2 and HMGCS2 as colon BEST4+ markers. These could be added as negative markers on CAP. Their levels in this label have not been checked.
- The authors' table maps this label to CL:4047051 *small intestine BEST4+ enterocyte*; CAP uses CL:4030026 *BEST4+ enterocyte*. The marker evidence (CFTR, small-intestine enrichment) fits the more specific term. OLS4 (2026-11-17) confirms CL:4047051 is a subclass of CL:4030026.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:4047051 *small intestine BEST4+ enterocyte*
- **Parents:** CL:0019035 *small intestine enterocyte*; CL:4030026 *BEST4+ enterocyte*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:4030026 *BEST4+ enterocyte* covers small intestine and colon. CL:4047051 is not new, but its parent changed in this release to the new CL:0019035 *small intestine enterocyte*.
- **Definition:** "An enterocyte of the human small intestine expressing bestrophin-4 (BEST4) calcium-activated ion channels.  These enterocytes have a distinctive transcriptomic profile and are scattered through the small intestine epithelium."
- **Genes named in the definition:** BEST4. Direct support in human, but it marks all BEST4+ cells and does not separate this label from BEST4 Colonocytes.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** BEST4, OTOP2, SPIB, CA7, CFTR
- **none found:** KLK15

## Gaps

- ASTA gave no DOIs or PMIDs for Ito 2013, Burclaff 2022, Malonga 2024, Parikh 2019 or Elmentaite 2021 in this session. PMC ids come from snippet notices.
- Parikh 2019 and Elmentaite 2021 were not searched directly. Their BEST4+ cell marker lists are likely in figures.
- KLK15: none found after 4 searches (the timed-out search was re-run). A source for it may sit in a figure or supplementary table of a single-cell atlas, which ASTA does not index.
- VSIG2, C10orf99, CA2 and HMGCS2 detection in this label has not been measured.
- CL mapping checked in OLS4 (2026-11-17): CL:4047051 *small intestine BEST4+ enterocyte* is a subclass of CL:4030026 *BEST4+ enterocyte*, so the authors' term is the more specific correct one. See `cl_term_check.md`.
