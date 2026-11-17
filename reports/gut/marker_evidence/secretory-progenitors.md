# Secretory Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Secretory Progenitors", CAP label 951565, 4,875 cells
- **CAP term:** CL:1100001 *secretory epithelial cell*
- **Best term in CL v2026-11-13:** CL:0019044 *gut secretory progenitor cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | ATOH1, TFF3, CLCA1 |
| marker genes | ATOH1, TFF3, CLCA1, HEPACAM2, ANXA13, PHLDA2, KLK1 |
| negative markers | none |
| synonyms | secretory TA, secretory progenitor |
| rationale | "Epithelial secretory lineage progenitors clearly separate from early absorptive lineages in the gut cell atlas. These appear to be on their way to goblet, paneth, or EEC fates, with treffoils (TFF3), KLK1, CLCA1, and clear proliferative markers. Overlaps with TA and goblet cells so could be clearer." |
| rationale DOIs | none |
| ontology assessment | "GCA supports an intermediate between TA/ISCs and mature, subtype differentiated secretory lineage cells like EEC progenitors or early goblet cells." |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Proliferative Epithelial › Transiently Amplifying Cells (TA) › Secretory Progenitors |
| `hgca_celltype_v0` | Secretory TA |
| Markers | ATOH1, TFF3, CLCA1, HEPACAM2, ANXA13, PHLDA2, KLK1 |
| Negative markers | none given |
| CL term | CL:1100001, named in the table as "secretory progenitor cell"; fill-in column gives CL:4047019 |
| comment | "Synonym: secretory progenitor" |

The table's name for CL:1100001 ("secretory progenitor cell") differs from CAP's ("secretory epithelial cell"). The table also gives a different fill-in id, CL:4047019. OLS4 (2026-11-17): CL:1100001 is *secretory epithelial cell* and CL:4047019 is *early enterocyte*, so neither the table's name nor its fill-in fits.

On the parent "Transiently Amplifying Cells (TA)" row (markers MCM5, TOP2A, CCNA2, PCLAF, HELLS, PCNA, MKI67), RZ writes: "In some papers, TAs are further grouped to secretory TA (ATOH1, TFF3, CLCA1 + cycling markers), absorptive TA (NOTCH1 + cycling markers), cycling TA." AA replies: "I think TAs can be very hard to separate as there is a lot of overlap between cycling markers and most TAs captured tend to lean towards absorptive. It would be great to separate absorptive and secretory lineages, but from a practical point of view, not sure how well the integrated data will support this."

The CAP markers match this table exactly. The table cites no papers for them. RZ's comment is the likely source of the three canonical markers.

## HGCA preprint text

The preprint's main text never mentions "secretory progenitors", "secretory TA" or any of the seven markers.

## Literature (ASTA)

### ATOH1: direct support (mouse); not specific to progenitors

1. **Sato et al. 2020**, "Characterization of radioresistant epithelial stem cell heterogeneity in the damaged mouse intestine", *Scientific Reports*. DOI 10.1038/s41598-020-64987-1, PMC7244543, PMID 32444673. Section "Minor contribution of secretory progenitors to damage-induced epithelial regeneration.":
   > "The tdTomato labeled Atoh1-expressing cells included CD24 hi Side scatter hi (SSC hi ) Paneth cells (labeled cell frequency; 1.77 ± 0.63% in crypt epithelial cells, n = 5) and CD24 int SSC lo secretory progenitors 7,19 (labeled cell frequency; 1.59 ± 0.56% in crypt epithelial cells, n = 5) at a comparable frequency (Fig. S2A,B). As expected, CD24 int secretory progenitors prominently expressed Mki67, a proliferation marker gene, compared with non-proliferating CD24 hi Paneth cells (Fig. S2C)."

   This is mouse. It shows Atoh1+ crypt cells include cycling secretory progenitors, as the CAP rationale describes. It also shows Atoh1 in mature Paneth cells.
2. **Tomić et al. 2018**, "Phospho-regulation of ATOH1 Is Required for Plasticity of Secretory Progenitors and Tissue Regeneration", *Cell Stem Cell*. DOI 10.1016/j.stem.2018.07.002, PMC6138952, PMID 30100168. Abstract:
   > "In lineage tracing experiments Atoh1+ cells (Atoh1(WT)CreERT2 mice) show stem cell activity by giving rise to multilineage intestinal clones both in the steady state and after tissue damage. Notably in the colonic epithelium a single generation of Atoh1+ progenitors sustains 1 in 15 stem cells."
3. **Lo et al. 2016**, "Transcriptional Regulation by ATOH1 and its Target SPDEF in the Intestine", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2016.10.001, PMC5247424, PMID 28174757. Section "ATOH1 Transcriptional Profile in the Adult Distal Small Intestinal and Colon Crypts":
   > "Conditional deletion of Atoh1 in the adult intestine confirmed that ATOH1 is expressed in and essential for the formation of all secretory cells."

   And in the Discussion: "adjacent progenitors that escape Notch activation express ATOH1, which commits these cells to the secretory lineage."
4. **Noah et al. 2011**, "Intestinal development and differentiation", *Exp Cell Res* (review). DOI 10.1016/j.yexcr.2011.09.006, PMC3210330, PMID 21978911. It describes a figure: "Atoh1 expressing secretory progenitor cells (light purple) coexpress Dll1, a Notch ligand."

All four are mouse. Lo et al. also show ATOH1 in mature goblet, Paneth and enteroendocrine cells. That fits this dataset, where ATOH1 is higher in Mature Goblet Cells and Goblet Cells than in this label. Two searches found no human single-cell paper naming ATOH1 as a secretory progenitor marker.

### TFF3: indirect support; a pan-secretory and goblet marker

1. **Miller et al. 2020**, "LSD1 promotes secretory cell specification to drive BRAF mutant colorectal cancer", *bioRxiv* preprint. DOI 10.1101/2020.09.25.313536. ASTA gives no PMID or PMCID. Section "Secretory cells and their progenitors secrete tumor-associated proteins in CRC":
   > "TFF3 is canonically considered a goblet cellsecreted factor that displaces an antagonist of the EGFR, thereby enabling enhanced activation of the PI3K-AKT pathway (Belle et al., 2019). Uniquely, TFF3 is highly expressed in all three secretory cell types. Our trajectory analysis indicates that TFF3 gains velocity in stable EEC progenitors, where it is highly expressed (Figures 4E & 5A)."

   The same section says: "Secretory progenitors exist in highly transient states so are rarely captured in the normal intestine". This is human, but mostly from colorectal cancer cell lines (HT29, H508), compared with normal colon.
2. **Janečková et al. 2025**, "Tcf4 regulates secretory cell fate decisions in the small intestine and colon tumors: insights from transcriptomic, histological, and microbiome analyses", *Stem Cell Res Ther*. DOI 10.1186/s13287-025-04280-y, PMC11993999, PMID 40221753. Section "The gene expression program regulating antimicrobial peptide production is activated in early intestinal adenomas":
   > "Cell cluster 3, which we labeled \"secretory progenitor cells\" based on the expression of Atoh1 [66] was significantly enriched in Defa6-tdTom cells … In addition to Atoh1, cells in this cluster also expressed Lgr5, Sox9 and a number of goblet cell markers, such as the aforementioned Tff3, Muc2 and Agr2, as well as Spdef [108] and Spink4 [109]."

   This is a mouse tumour model, not normal gut. It is still a single-cell cluster named "secretory progenitor cells" that expresses Atoh1 and Tff3 together.

TFF3 is a goblet and pan-secretory gene, not a progenitor-specific one. In this dataset it is detected in ≥50% of cells in 25 of 27 labels.

### CLCA1: contradicts (mouse); marks mature upper-crypt goblet cells

1. **Vornewald et al. 2023**, "Mmp17-deficient mice exhibit heightened goblet cell effector expression in the colon and increased resistance to chronic Trichuris muris infection", *Front Immunol*. DOI 10.3389/fimmu.2023.1243528, PMC10587605, PMID 37869014. Discussion:
   > "CLCA1 is a marker for upper crypt goblet cells that are among the main mucus producers in the colon. The presence of CLCA1 towards the bottom of the crypt may indicate a more mature goblet cell state."
2. **Erickson et al. 2015**, "The Goblet Cell Protein Clca1 (Alias mClca3 or Gob-5) Is Not Required for Intestinal Mucus Synthesis, Structure and Barrier Function in Naive or DSS-Challenged Mice", *PLoS ONE*. DOI 10.1371/journal.pone.0131991, PMC4498832, PMID 26162072. Results:
   > "Previous studies have identified the highest levels of murine Clca1 expression as being located in the intestinal tract where it is restricted to mucin producing goblet cells in the upper half of the colonic crypts and to villus goblet cells of the small intestine [10,13]."
3. **Lennicke et al. 2017**, "Loss of epithelium-specific GPx2 results in aberrant cell fate decisions during intestinal differentiation", *Oncotarget*. DOI 10.18632/oncotarget.22640, PMC5787487, PMID 29416634. Discussion: "CLCA1 expression was rather restricted to goblet cells located in the upper part of the crypts".

4. **Xie et al. 2022**, "Robust Colonic Epithelial Regeneration and Amelioration of Colitis via FZD-Specific Activation of Wnt Signaling", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2022.05.003, PMC9305022, PMID 35569814. Methods (mouse colon single-cell RNA-seq). A "BasalGoblet" cluster with "low-level cell cycle gene expression" may hold progenitors; by contrast:
   > "There were 2 other clusters of goblet cells that had relatively higher expression of Dll4, Fcgbp, Clca1, Tff3, and Gal3st2c … the Goblet1 cluster had relatively lower levels of Spdef and higher Fcgbp and Clca1 relative to the Goblet2 cells."

   The same text calls these the "2 more differentiated goblet clusters".

All four are mouse. They place CLCA1 in mature goblet cells high in the crypt, not in crypt-base progenitors. This fits this dataset, where CLCA1 is higher in Mature Goblet Cells (97%) and Goblet Cells (93%) than here (80%).

One further search, restricted to Smillie et al. 2019 ("Cellular and inter-cellular rewiring of the human colon during ulcerative colitis", *Cell*, DOI 10.1016/j.cell.2019.06.029, PMC6662628, PMID 31348891), returned only its title and abstract. Smillie et al. define a "Secretory TA" cluster in human colon, as noted by **Devall and Casey 2021** (*Oncotarget*, DOI 10.18632/oncotarget.27935, PMC8057268, PMID 33889300): "Secretory TA cells were removed given their similar transcriptional profile to mature secretory cell populations and cycling TA cells." Smillie's markers for that cluster are likely in a figure or supplementary table, which ASTA does not index. This is the likely source of RZ's "secretory TA (ATOH1, TFF3, CLCA1 + cycling markers)", but that is not confirmed.

### HEPACAM2: none found

Two searches found no paper naming HEPACAM2 as a marker of secretory progenitors or any gut epithelial cell type. Hits were about cancer prognosis. One is worth noting for context only:

- **Shen et al. 2026**, "HEPACAM2 expression for prognostic stratification in rectal adenocarcinoma treated with neoadjuvant chemoradiotherapy", *BMC Cancer*. DOI 10.1186/s12885-026-16338-y, PMC13480033, PMID 42271277. Discussion:
  > "From a mechanistic standpoint, HEPACAM2 functions as a centrosomal protein that facilitates microtubule nucleation during mitosis through poly(ADP-ribosyl) ation by tankyrase-1 [8]."

  This ties HEPACAM2 to cell division, not to a gut cell type. In this dataset HEPACAM2 is detected in ≥50% of cells in 13 of 27 labels, and is higher in Goblet Cells and Tuft Cells.

### ANXA13: none found for this cell type

Two searches found no paper naming ANXA13 as a marker of secretory progenitors, goblet cells or tuft cells. What was found points to absorptive cells:

1. **McCulloch et al. 2019**, "An alternative N-terminal fold of the intestine-specific annexin A13a induces dimerization and regulates membrane-binding", *J Biol Chem*. DOI 10.1074/jbc.RA118.004571, PMID 30610115 (no PMCID in ASTA). Introduction:
   > "Cellular localization studies of ANX A13 homologs from rabbit (11) and fluke (12) confirmed the narrow intestine-specific expression pattern. … The enrichment of ANX A13 in vesicles shedding from the lumenal tips of intestinal microvilli (14) suggests a possible biological role in the creation of these exosomelike vesicles."
2. **Jiang et al. 2017**, "Annexin A13 promotes tumor cell invasion in vitro and is associated with metastasis in human colorectal cancer", *Oncotarget*. DOI 10.18632/oncotarget.15523, PMC5400614, PMID 28423508. Results (human tissue, immunohistochemistry):
   > "We observed that annexin A13 was not expressed in normal epithelial cells, but expressed at moderate or  high level in tumor cells in 58.4% (73/125) of CRC cases (Figure 8 and Table 1)."

So ANXA13 is intestine-specific, but the literature links it to microvilli, not to secretory progenitors. Jiang et al. saw no protein in normal human colon epithelium, which does not fit 78% detection here; antibody sensitivity may explain this. In this dataset Tuft Cells are higher (90%).

### PHLDA2: none found

Two searches found no paper linking PHLDA2 to secretory progenitors, goblet cells or any gut epithelial cell type. The nearest hit was about a different gene, PHLDA1, in the crypt base stem cell compartment (Sakthianandeswaren et al., *Cancer Res*); it does not bear on PHLDA2. In this dataset PHLDA2 ranks 12th of 27 labels and is higher in Brunners Gland Cells (91%), Foveolar Cells (87%) and Colonocyte Progenitors (76%).

### KLK1: indirect support; a goblet cell product, not a progenitor marker

1. **Stadnicki 2011**, "Kallikrein – Kinin System and Coagulation System in Inflammatory Bowel Diseases", book chapter (InTech). DOI 10.5772/26815. ASTA gives no PMID or PMCID. Section "Intestinal tissue kallikrein":
   > "In human studies we have demonstrated that ITK was in goblet cells in normal and inflamed human colon which was in agreement with previous findings in rats ."

   ITK is intestinal tissue kallikrein. The chapter does not name the gene, so the link to KLK1 is assumed. The primary human study is not named in the snippet.
2. **Pastorelli et al. 2013**, "Central Role of the Gut Epithelial Barrier in the Pathogenesis of Chronic Intestinal Inflammation: Lessons Learned from Animal Models and Human Genetics", *Front Immunol* (review). DOI 10.3389/fimmu.2013.00280, PMC3775315, PMID 24062746. Section "Genetic regulation of epithelial mucus production":
   > "Tissue expression of kallikrein and kallistatin significantly varies in active IBD; in fact, localization in normal intestinal tissues, in non-involved area of IBD patients, and in specimens from diverticulitis patients, is confined to the cytoplasm of intestinal goblet cells."
3. **Forsthoefel et al. 2020**, "Cell-type diversity and regionalized gene expression in the planarian intestine", *eLife*. DOI 10.7554/eLife.52613, PMC7117911, PMID 32240093. A planarian paper, cited only for its summary of mammals: "Kallikreins are expressed by goblet cells in rat, cat, and mouse intestines (Schachter et al., 1986;Gru ¨n et al., 2016)". Those sources were not looked up.

All of this places tissue kallikrein in goblet cells (human and rodent), mostly by protein staining. None of it is about progenitors. In this dataset KLK1 is higher in Goblet Cells (83%) than here (75%).

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| ATOH1 | not ranked | not ranked | 39.7 | 3/27 | Mature Goblet Cells 58%; Goblet Cells 56% |
| TFF3 | 3 | 4 | 99.4 | 2/27 | Mature Goblet Cells 100%; ≥50% in 25 of 27 labels |
| CLCA1 | 48 | 28 | 79.7 | 3/27 | Mature Goblet Cells 97%; Goblet Cells 93% |
| HEPACAM2 | not ranked | 62 | 72.7 | 8/27 | Goblet Cells 89%; Tuft Cells 86%; Mature Goblet Cells 84% (+4 more); ≥50% in 13 of 27 labels |
| ANXA13 | not ranked | 56 | 77.7 | 2/27 | Tuft Cells 90% |
| PHLDA2 | not ranked | not ranked | 42.3 | 12/27 | Brunners Gland Cells 91%; Foveolar Cells 87%; Colonocyte Progenitors 76% (+8 more) |
| KLK1 | not ranked | 76 | 74.7 | 2/27 | Goblet Cells 83% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| ATOH1 | listed; RZ cites it for "secretory TA" | direct, mouse: Sato 2020, Tomić 2018, Lo 2016 | not ranked | 40%, 3rd; goblet labels higher | right lineage gene; also in mature secretory cells, so not progenitor-specific |
| TFF3 | listed; RZ | indirect: Miller 2020 (human CRC lines), Janečková 2025 (mouse tumour cluster) | rank 3 (logFC) | 99%, 2nd; ≥50% in 25 of 27 labels | pan-secretory / goblet; not specific |
| CLCA1 | listed; RZ | contradicts, mouse: marks mature upper-crypt goblet cells (Vornewald 2023, Erickson 2015, Lennicke 2017, Xie 2022) | rank 48 (logFC) | 80%, 3rd; goblet labels higher | goblet maturation marker; weak for a progenitor |
| HEPACAM2 | listed | none found | rank 62 (score) | 73%, 8th; broad | unsupported |
| ANXA13 | listed | none found for this type; literature links it to microvilli | rank 56 (score) | 78%, 2nd; Tuft higher | unsupported |
| PHLDA2 | listed | none found | not ranked | 42%, 12th | unsupported; higher in many labels |
| KLK1 | listed | indirect: tissue kallikrein in goblet cells, human and rodent (Stadnicki 2011; Pastorelli 2013) | rank 76 (score) | 75%, 2nd; Goblet higher | goblet product; not progenitor-specific |

- Every marker is higher in a goblet or tuft label than in this one. None separates Secretory Progenitors from Goblet Cells or Mature Goblet Cells.
- The list describes a goblet-leaning secretory cell. It has no proliferation gene, although the CAP rationale says the cells show "clear proliferative markers". The parent TA row lists MCM5, TOP2A, CCNA2, PCLAF, HELLS, PCNA and MKI67. Adding one or two of these would match RZ's definition ("ATOH1, TFF3, CLCA1 + cycling markers"). Their levels in this label have not been checked.
- CLCA1 is the weakest of the three canonical markers. Mouse papers tie it to mature, upper-crypt goblet cells.
- The CL term is unclear. CAP gives CL:1100001 as "secretory epithelial cell"; the authors' table names the same id "secretory progenitor cell" and gives CL:4047019 as a fill-in. OLS4 shows CL:4047019 is *early enterocyte*, so it should not be used; no intestinal secretory progenitor term exists (NTR 071).

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019044 *gut secretory progenitor cell*
- **Parents:** CL:0019043 *gut epithelial progenitor cell*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:1100001 *secretory epithelial cell* is a broad grouping term. CL:0019044 is new in this release.
- **Definition:** "A gut epithelial progenitor cell that is committed to the secretory lineage rather than the absorptive lineage, giving rise to goblet, Paneth and enteroendocrine cells, and remaining proliferative. Commitment is driven by the transcription factor ATOH1, which specifies secretory over absorptive fate from the crypt progenitor pool (Lin et al., 2022). In mouse, these cells are marked by strong upregulation of the Notch ligand DLL1 in immediate stem cell daughters (van Es et al., 2012); in human, they express ATOH1 together with early secretory markers including TFF3, CLCA1, KLK1, HEPACAM2, ANXA13 and PHLDA2, and overlap transcriptionally with the transit-amplifying compartment and with nascent goblet cells."
- **Genes named in the definition:** ATOH1, TFF3, CLCA1, KLK1, HEPACAM2, ANXA13 and PHLDA2 in human, and DLL1 in mouse. The seven human genes are exactly the seven CAP markers, and the definition cites the HGCA project on CAP (doi:10.57772/cap.lr1qubc8lvq53byicflpmnedecs2.1030). This report found weak support for them: ATOH1 has direct support from mouse only; TFF3 and KLK1 have indirect support only; CLCA1 is contradicted (mouse papers place it in mature goblet cells); HEPACAM2, ANXA13 and PHLDA2 have none. In this dataset every one of the seven is higher in a goblet or tuft label. The definition also says the cells remain proliferative, but no cycling gene is in the list. The definition's human marker sentence may need revising.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** ATOH1
- **indirect:** TFF3, KLK1
- **none found:** HEPACAM2, ANXA13, PHLDA2
- **contradicts:** CLCA1

## Gaps

- Smillie et al. 2019 "Secretory TA" markers were not found in ASTA's text; they are likely in a figure or supplementary table.
- No human single-cell paper was found that names ATOH1 as a secretory progenitor marker. All direct ATOH1 evidence is from mouse.
- The primary human study placing tissue kallikrein in goblet cells (cited by Stadnicki 2011) was not identified.
- Cycling markers (MKI67, TOP2A, PCLAF) have not been measured in this label.
- Checked in OLS4 (2026-11-17): CL:1100001 is *secretory epithelial cell* (not "secretory progenitor cell"), and CL:4047019 is *early enterocyte*, an absorptive cell, so the authors' fill-in does not fit. No intestinal secretory progenitor term was found (2 searches); this is covered by NTR 071. See `cl_term_check.md`.
