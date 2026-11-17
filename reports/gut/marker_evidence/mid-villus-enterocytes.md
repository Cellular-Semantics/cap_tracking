# Mid Villus Enterocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Mid Villus Enterocytes", CAP label 951574, 30,619 cells
- **CAP term:** CL:0000584 *enterocyte*. In CL v2026-11-13 this id is renamed *mature enterocyte*.
- **Best term in CL v2026-11-13:** CL:0019041 *mid villus enterocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | APOA1, APOC3, ALDOB |
| marker genes | APOA1, APOC3, ALDOB, ANPEP |
| negative markers | none |
| synonyms | enterocytes mid villus |
| rationale | "Enterocytes partway up the crypt, these display ANPEP and ALDOB alongside APOA1 and APOC3. They are placed clearly in the middle of the enterocyte maturation trajectory." |
| rationale DOIs | none |
| ontology assessment | "GCA supports an intermediate between early and late absorptive colonocytes and enterocytes, based on coexpression of early and late markers and middling positioning on the continuum of epithelia" |

The rationale says "partway up the crypt", but the label is a villus enterocyte. "Partway up the villus" is probably meant.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Enterocytes › Mid Villus Enterocytes |
| `hgca_celltype_v0` | Enterocytes |
| Markers | APOA1, APOC3, ALDOB, ANPEP |
| Negative markers | none given |
| CL term | none given on this row; parent "Enterocytes" row gives CL:0000584 enterocyte |
| approvals | none on this row |
| comment | none |

On the parent "Enterocytes" row (markers REG1A, CCL25; two 👍), AA writes: "I don't think REG1A is a pan-enterocyte marker. Added CCL25 as is a good differentiator between colonocytes and enterocytes".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "mid villus enterocytes", APOA1, APOC3, ALDOB or ANPEP.

## Literature (ASTA)

The key primary source for villus zonation is **Moor et al. 2018**, "Spatial reconstruction of single enterocytes uncovers broad zonation along the intestinal villus axis" (mouse). ASTA indexes it as the bioRxiv preprint, DOI 10.1101/261529, PMID 30270040. ASTA gave no DOI for the journal version. ASTA holds only its title and abstract. The abstract says:

> "Translation, splicing and respiration genes steadily decreased in expression towards the villi tops, whereas distinct mid-top villus zones sub-specialized in the absorption of carbohydrates, peptides and fat."

It names no single mid-villus gene. Gene-level claims below come from papers that cite it. A review restates its findings (**Yan et al. 2022**, "Single-Cell RNA Sequencing for Analyzing the Intestinal Tract in Healthy and Diseased Individuals", *Front Cell Dev Biol*, DOI 10.3389/fcell.2022.915654, PMC9300858, PMID 35874838; section "Enterocytes"):

> "The expression of cholesterol transporter genes peaked in the villi tips, peptide transport-related genes were enriched in the upper villus, amino acid and carbohydrate transporters were highly expressed in the middle of the villus zone, and the anti-bacterial Reg gene was specifically expressed at the villi bottoms (Figure 2)."

The human equivalent, **Harnik et al. 2024**, "A spatial expression atlas of the adult human proximal small intestine", *Nature*, DOI 10.1038/s41586-024-07793-3, PMID 39112711, returned no snippets for these markers; its gene lists are likely in figures or supplementary tables, which ASTA does not index.

### APOA1: direct for villus enterocytes, but tip-biased (mouse)

1. **Xin et al. 2025**, "Single-cell RNA sequencing uncovers intestinal immune alterations and cellular diversity from chronic fluoride exposure in mice", *Theranostics*. DOI 10.7150/thno.116567, PMC12315694, PMID 40756359. Section "Fluoride exposure influences normal enterocyte differentiation":
   > "The enrichment of bottom villi genes (Reg3a, Il18, and Plac8) was observed in enterocyte cluster 1, top villi genes (Apoa1, Apob, and Mttp) in enterocyte cluster 2, and a mixed signature of both spatial markers in enterocyte cluster 3 (Figure 2E). These expression patterns indicate that enterocyte cluster 1 is located at the villus base, enterocyte cluster 2 at the villus top, and enterocyte cluster 3 at the villus middle."

   Mouse ileum. Apoa1 is called a "top villi" gene. The mid-villus cluster is defined by a mix of bottom and top genes, not by Apoa1 alone. Xin et al. cite Moor et al. 2018 for zonation.
2. **Cohen et al. 2021**, "Spatial gene expression maps of the intestinal lymphoid follicle and associated epithelium identify zonated expression programs", *PLoS Biol*. DOI 10.1371/journal.pbio.3001214, PMC8530339, PMID 34634036. Section "FAE top enterocytes exhibit a partial villus tip program":
   > "We found that some villus tip enterocyte genes, such as Cdh1, Cdkn1a (encoding the protein P21), and the apolipoprotein genes Apoa1 and Apoa4 were elevated at the FAET."

   Mouse. Again calls Apoa1 a villus tip gene, citing Moor et al. 2018.

Both papers put Apoa1 at the villus tip, not the middle. This fits our data: APOA1 is higher in Villus Tip Enterocytes (96%) than here (64%).

### APOC3: indirect support only

1. **Krzak et al. 2023**, "Single-cell RNA sequencing reveals dysregulated cellular programmes in the inflamed epithelium of Crohn's disease patients", *medRxiv*. DOI 10.1101/2023.09.06.23295056. Section "Crypt-villus score":
   > "We scored stem cells and enterocytes for genes such as APOA4, APOC3, ALPI, PKIB, PMP22, SLC28A2, derived from spatial transcriptomics that define the crypt/villus intestinal cells (Moor et al. 2018)."

   Human ileum and colon, but the gene set is taken from mouse (Moor et al. 2018). APOC3 is used as a villus (upper) gene, not a mid-villus gene.
2. **Wang et al. 2023**, "Intestinal cell type-specific communication networks underlie homeostasis and response to Western diet", *J Exp Med*. DOI 10.1084/jem.20221437, PMC10038833, PMID 36880999. Section "Diversity in structural cells and altered nutrient absorption uncovered":
   > "enterocytes by expression of Alpi, Apoa1, Apob, Apoa4, Apoc3, Fabp1, Atp5a1, Selenop, and Slc27a4"

   Mouse. Apoc3 is a general enterocyte marker here, not a zonal one.

No paper in the ASTA index was found naming APOC3 as a marker of mid-villus enterocytes. Two searches were run.

### ALDOB: indirect support only (pan-villus enterocyte, mouse)

1. **Caracci et al. 2026**, "Proliferation and differentiation in intestinal organoids are balanced by ligand-modulated EGFR trafficking", *Life Sci Alliance*. DOI 10.26508/lsa.202603733, PMC13524303, PMID 42660654. Section "EGF promotes crypt proliferation and EREG promotes villus differentiation":
   > "we stained organoids with CD44, a bona fide crypt marker (Sumigray et al, 2018), and enterocyte marker AldoB to identify the differentiated villus region (Serra et al, 2019)."

   Mouse organoids. AldoB marks differentiated villus enterocytes in general. They cite **Serra et al. 2019**, "Self-organization and symmetry breaking in intestinal organoid development", *Nature*, DOI 10.1038/s41586-019-1146-y, PMC6544541, PMID 31019299. That source was not checked.
2. No paper in the ASTA index was found placing ALDOB in the middle of the villus. ALDOB is a fructose-metabolism enzyme, so it may fall under the mid-villus "carbohydrate" zone in Moor et al. 2018, but that is an inference and not a cited claim. Two searches were run, plus one restricted to Moor 2018 and Harnik 2024.

### ANPEP: direct for villus enterocytes (human and mouse); not mid-specific

1. **Lou et al. 2024**, "Identification of feature genes in intestinal epithelial cell types", *Cell Regeneration*. DOI 10.1186/s13619-024-00208-8, PMC11564585, PMID 39542983. Section "The location of specific membrane proteins in mouse and human intestine":
   > "In the intestine, ANPEP shows a specific higher expression in absorptive enterocytes (Fig. 1). The heightened levels of ANPEP predominantly localized to the apical membrane of enterocytes in the villus region in both mouse and human intestine tissues (Fig. 2E, H and Fig. S1F). Notably, in contrast to the human large intestine, where ANPEP expression is prominent, there was minimal expression of ANPEP detected in the epithelium of the mouse large intestine (Fig. S1F)."

   Human and mouse. Villus enterocytes, with no position along the villus given. It also notes ANPEP is high in human colon, which fits its broad detection here (≥50% in 12 of 27 labels).
2. **González-Loyola et al. 2022**, "c-MAF coordinates enterocyte zonation and nutrient uptake transcriptional programs", *J Exp Med*. DOI 10.1084/jem.20212418, PMC9486085, PMID 36121415. Section "Maf loss perturbs the enterocyte zonation transcriptional program":
   > "In the absence of Maf, production of brush-border-specific carbohydrate metabolism transcripts such as Treh or Sis (Hauri et al., 1979) was enhanced, whereas the amino acid transporters Slc7a9 and Slc6a14 (Karunakaran et al., 2011), the dipeptide degrading aminopeptidase Anpep (Luan and Xu, 2007), and the purine transporter Slc28a2 (Young et al., 2013) were diminished (Fig. 2 G)."

   Mouse. Anpep sits in a c-MAF-driven zonation programme, alongside the villus-tip gene Slc28a2. Where Anpep peaks along the villus is likely shown in a figure, which ASTA does not index.
3. **Lévy et al. 2000**, "Human crypt intestinal epithelial cells are capable of lipid production, apolipoprotein synthesis, and lipoprotein assembly", *J Lipid Res*. DOI 10.1016/S0022-2275(20)32069-1, PMID 10627497. Introduction:
   > "two classes of brush border markers in the human gut: one specific to differentiated enterocytes (maltase-glucoamylase) and the other expressed in both undifferentiated crypt cells and differentiated villus cells (sucrase-isomaltase, aminopeptidase N and dipeptidyl peptidase IV (22,23)."

   Human. Aminopeptidase N (ANPEP protein) is found in crypt cells too, so it is not a marker of a villus position. The same passage says apolipoprotein A-I is expressed "in both crypt and villus cells" of human jejunum. Their sources (refs 22 to 24) were not checked.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| APOA1 | 176 | 170 | 63.7 | 3/27 | Villus Tip Enterocytes 96%; EEC S 80% |
| APOC3 | not in top 200 | not in top 200 | 46.6 | 3/27 | Villus Tip Enterocytes 90%; EEC S 73% |
| ALDOB | 2 | 2 | 99.7 | 2/27 | Villus Tip Enterocytes 100%; ≥50% in 10 of 27 labels |
| ANPEP | 11 | 4 | 99.7 | 2/27 | Villus Tip Enterocytes 100%; ≥50% in 12 of 27 labels |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| APOA1 | listed | direct for villus enterocytes, but called a villus tip gene (Xin 2025; Cohen 2021; mouse) | rank 176 (logFC) | 64%, 3rd; Villus Tip 96% | enterocyte marker; tip-biased, not mid-specific |
| APOC3 | listed | indirect: villus gene set from Moor 2018 used in human (Krzak 2023); general enterocyte marker in mouse (Wang 2023) | not in top 200 | 47%, 3rd; Villus Tip 90% | enterocyte marker; tip-biased, not mid-specific |
| ALDOB | listed | indirect: pan-villus enterocyte marker in mouse organoids (Caracci 2026) | rank 2 | 99.7%, 2nd; Villus Tip 100% | strong enterocyte marker; no cited mid-villus placement |
| ANPEP | listed | direct for villus enterocytes, human and mouse (Lou 2024); in a zonation programme (González-Loyola 2022); also in human crypt cells (Lévy 2000) | rank 11 (logFC), 4 (score) | 99.7%, 2nd; Villus Tip 100% | enterocyte marker; broad, not mid-specific |

- All four markers are supported as enterocyte markers. None is cited as a mid-villus marker.
- The two apolipoproteins are cited as villus-tip genes in mouse. Our data agree: both are higher in Villus Tip Enterocytes.
- ALDOB and ANPEP are near-universal in this label and in Villus Tip Enterocytes. They separate enterocytes from other labels but not mid from tip.
- So the label is defined by position on a gradient, as the CAP rationale says ("middle of the enterocyte maturation trajectory"), not by any one marker. That fits mid-villus zonation in Moor et al. 2018, which is the best citation for the concept but not for these genes.
- The CAP rationale says "partway up the crypt". For a villus enterocyte this should probably read "partway up the villus".
- The CAP term, CL:0000584 *enterocyte*, matches the authors' parent row. No more specific term was checked here.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019041 *mid villus enterocyte*
- **Parents:** CL:0019040 *intermediate enterocyte*; CL:1000335 *enterocyte of epithelium of intestinal villus*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:0000584 is now *mature enterocyte*. CL:0019041 is new in this release.
- **Definition:** "An enterocyte located partway up the intestinal villus, in which the apical microvilli and absorptive transporter expression characteristic of the mature state are partially but not fully developed."
- **Genes named in the definition:** None. The definition rests on position and partial maturity. This report found no marker specific to mid villus: APOA1 and APOC3 are higher in Villus Tip Enterocytes.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** APOA1, ANPEP
- **indirect:** APOC3, ALDOB

## Gaps

- Moor et al. 2018 has only its abstract in ASTA. Its gene lists by villus zone (likely figures and tables) have not been checked for APOA1, APOC3, ALDOB or ANPEP.
- Harnik et al. 2024 (human proximal small intestine) returned no snippets. Its zonation tables have not been checked. Note that HGCA small-intestine data are largely ileum, while Harnik is proximal.
- Serra et al. 2019 (AldoB as enterocyte marker) and Lévy et al. 2000's sources were not read.
- No mid-villus-specific genes from the literature (for example, carbohydrate or amino acid transporters) were tested in this dataset.
