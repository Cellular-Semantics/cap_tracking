# Villus Tip Enterocytes: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Villus Tip Enterocytes", CAP label 951572, 62,858 cells
- **CAP term:** CL:0000584 *enterocyte*. In CL v2026-11-13 this id is renamed *mature enterocyte*.
- **Best term in CL v2026-11-13:** CL:1000334 *villus tip enterocyte*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | APOA1, APOC3, APOB |
| marker genes | APOA1, APOC3, APOB, GUCA2A, CDHR5, DUOX2 |
| negative markers | none |
| synonyms | enterocytes late, mature enterocyte |
| rationale | "Mature enterocytes at the tip of the villus, defined by absorptive machinery APOA1, APOC3, APOB, MTTP, CDHR5 and ACE2." |
| rationale DOIs | none |

The rationale names MTTP and ACE2, which are not in the marker list.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Enterocytes › Villus Tip Enterocytes |
| `hgca_celltype_v0` | Enterocytes Late |
| Markers | APOA1, APOC3, APOB, GUCA2A, CDHR5, DUOX2 |
| Negative markers | none given |
| other names | Mature |
| CL term | CL:0000584 enterocyte |
| approvals | three 👍 |
| comment | "AA - DUOX2 is often inflammation induced, care is needed" |
| curation note | "Decided late enterocytes are what the CL term enterocyte is refering to in the ontology. added DUOX2" |

On the parent "Enterocytes" row (markers REG1A, CCL25), AA writes: "I don't think REG1A is a pan-enterocyte marker. Added CCL25 as is a good differentiator between colonocytes and enterocytes".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "villus tip enterocytes" or any of the six markers.

## Literature (ASTA)

### APOA1: direct support (mouse, villus tip); direct support for mature enterocytes (human)

1. **Cohen et al. 2021**, "Spatial gene expression maps of the intestinal lymphoid follicle and associated epithelium identify zonated expression programs", *PLoS Biology*. DOI 10.1371/journal.pbio.3001214, PMC8530339, PMID 34634036. Mouse. Section "FAE top enterocytes exhibit a partial villus tip program":
   > "We found that some villus tip enterocyte genes, such as Cdh1, Cdkn1a (encoding the protein P21), and the apolipoprotein genes Apoa1 and Apoa4 were elevated at the FAET."

   They base the villus tip program on their ref 11, **Moor et al. 2018**, "Spatial reconstruction of single enterocytes uncovers broad zonation along the intestinal villus axis" (bioRxiv DOI 10.1101/261529, PMID 30270040; ASTA lists the preprint record). Moor's abstract puts fat absorption in "distinct mid-top villus zones", and gives the tip signature as "Klf4, Egfr, Neat1, Malat1, cell adhesion and purine metabolism genes". So in mouse, apolipoproteins are high near the top, but they are not the defining tip genes. A search inside Moor et al. found no body text on Apoa1; the gene-level detail is likely in figures, which ASTA does not index.
2. **Gomez-Martinez et al. 2022**, "A Planar Culture Model of Human Absorptive Enterocytes Reveals Metformin Increases Fatty Acid Oxidation and Export", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2022.04.009, PMC9305019, PMID 35489715. Human jejunum and ileum scRNA-seq. Section "Computational Lineage Trajectory Analyses Show Human Absorptive Enterocytes Progress Through Maturation Stages With Increasing Fatty Acid-Handling Gene Expression":
   > "Expression of genes associated with chylomicron assembly (APOA1, APOA4, APOB) were enriched in intermediate absorptive enterocyte and mature absorptive enterocyte populations"

   Same section, by in situ hybridization:
   > "APOA4 (chylomicron assembly) was enriched at the villus tip (Figure 1K)."

   This places APOA4, not APOA1, at the human villus tip. APOA1 is enriched in intermediate as well as mature cells.
3. **Triana et al. 2021**, "Single-cell transcriptomics reveals immune response of intestinal cell types to viral infection", *Mol Syst Biol*. DOI 10.15252/msb.20209833, PMC8311733, PMID 34309190. Human ileum organoids: "four populations of enterocytes (ALPI, APOA1, FABP6, BEST4)". Enterocyte marker, not specific to the tip.

### APOC3: indirect support only

1. **Negoro et al. 2018**, "Efficient Generation of Small Intestinal Epithelial-like Cells from Human iPSCs for Drug Absorption and Metabolism Studies", *Stem Cell Reports*. DOI 10.1016/j.stemcr.2018.10.019, PMC6294172, PMID 30472010. Section "Expression Analysis of Small Intestinal and Colonic Epithelial Cell Markers":
   > "the gene expression levels of the small intestinal epithelial cell markers-i.e., apolipoprotein A4 (APOA4), apolipoprotein C2 (APOC2), apolipoprotein C3 (APOC3), fibroblast growth factor 19 (FGF19), and GATA binding protein 4 (GATA4)-were examined"

   This treats APOC3 as a small intestine vs colon marker, from bulk RT-PCR. It says nothing about villus position.
2. Two searches found no paper naming APOC3 as a marker of mature or villus tip enterocytes. The mouse fluoride study (Xin et al., not looked up further) lists Apoc3 among apolipoproteins in "top and middle enterocytes", which is consistent but second-hand.

### APOB: direct support (human protein, villus surface)

1. **Patterson et al. 2003**, "Developmental Regulation of Apolipoprotein B mRNA Editing Is an Autonomous Function of Small Intestine Involving Homeobox Gene Cdx1", *J Biol Chem*. DOI 10.1074/jbc.M201601200, PMID 12493769. Human small intestine IHC. Results:
   > "apoB proteins were predominantly distributed in the well differentiated enterocytes along the villus surface when using an antibody recognizing both apoB-48 and apoB-100."

   This is the whole villus surface, not the tip alone.
2. **Gomez-Martinez et al. 2022** (above): APOB enriched in intermediate and mature absorptive enterocytes, human.
3. **Lévy et al.**, "Human crypt intestinal epithelial cells are capable of lipid production, apolipoprotein synthesis, and lipoprotein assembly" (not looked up further). Discussion: "we recently reported an increased gradient of apolipoprotein expression from the crypt to the tip of the villus in the human fetal small intestine and colon". This is fetal tissue, and the same paper shows crypt cells can make apolipoproteins too.

### GUCA2A: direct support in mouse (villus tips); mixed in human

1. **Dye et al. 2019**, "Characterisation of proguanylin expressing cells in the intestine – evidence for constitutive luminal secretion", *Sci Rep*. DOI 10.1038/s41598-019-52049-0, PMC6821700, PMID 31666564. Mouse reporter. Discussion:
   > "In the remainder of the gut, these cell types were also fluorescent, but we additionally observed expression in "mature" enterocytes at the small intestinal villus tips and the colonic surface epithelium."

   And: "proguanylin is constitutively secreted into the gut lumen, predominantly by mature enterocytes in the distal small and the large intestine, but in the duodenum only by Goblet and Paneth cells."
2. **Brenna et al. 2016**, "Cellular localization of guanylin and uroguanylin mRNAs in human and rat duodenal and colonic mucosa", *Cell Tissue Res*. DOI 10.1007/s00441-016-2393-y, PMC4943973, PMID 27044258. Human and rat ISH. Abstract:
   > "GUCA2A/Guca2a expression was localized to goblet cells and colonocytes in human and rat colon. In human duodenum, GUCA2A was expressed in Paneth cells and was scarce in villous epithelial cells."

   This contradicts GUCA2A as a villus enterocyte marker in human duodenum. It fits with Dye et al.: the duodenum is the exception. Ileum was not studied.

GUCA2A is also expressed in Paneth cells, goblet cells and colonocytes in both papers. This matches our data (Paneth Cells 94%, Crypt Top Colonocytes 92%).

### CDHR5: indirect support only (pan-enterocyte brush border)

1. **Mödl et al. 2023**, "Defects in microvillus crosslinking sensitize to colitis and inflammatory bowel disease", *EMBO Rep*. DOI 10.15252/embr.202357084, PMC10561180, PMID 37691494. Mouse. Results:
   > "Immunofluorescence revealed pronounced CDHR5 protein expression in the brush border of intestinal epithelial cells"

   and from a mouse scRNA-seq dataset: "Expression was low in stem cells, transitamplifying cells, and Paneth cells whereas other cell types show higher expression levels (Fig EV1A -C)."
2. **Pinette et al. 2019**, "Brush border protocadherin CDHR2 promotes the elongation and maximized packing of microvilli in vivo", *Mol Biol Cell*. DOI 10.1091/mbc.E18-09-0558, PMC6337912, PMID 30403560. Introduction: in the enterocyte, "two brush border-specific protocadherins, CDHR2 ... and CDHR5 ... form heterophilic complexes that link microvillar tips".

These papers make CDHR5 a brush border gene of differentiated enterocytes in general. None places it at the villus tip. Note "microvillar tips" means the tips of microvilli, not of villi. Our data agree that it is broad (50% or more in 19 of 27 labels).

### DUOX2: direct support in mouse (apical villus); mainly an inflammation gene

1. **Castrillón-Betancur et al. 2023**, "Epithelial Dual Oxidase 2 Shapes the Mucosal Microbiome and Contributes to Inflammatory Susceptibility", *Antioxidants*. DOI 10.3390/antiox12101889, PMC10603924, PMID 37891968. Mouse. Section "Epithelial DUOX2 Functions in Intestinal Homeostasis":
   > "in WT mice, the DUOX2 protein is predominantly present in differentiated enterocytes of the apical epithelium and to a lesser extent in epithelial cells of the crypt and lower villus (Figure 1A)."
2. **Paeslack et al. 2026**, "Toll-like receptor 2 impacts small intestinal villus capillarization through epithelial dual oxidase 2", *Redox Biology*. DOI 10.1016/j.redox.2026.104212, PMC13262290, PMID 42235419. Human and mouse. Section "DUOX2 is linked to villus capillarization in acute intestinal inflammation":
   > "in the small intestine DUOX2 expression has been shown to be significantly increased under inflammatory conditions, for example in Crohn's disease and ulcerative colitis"

   and "in the analysis of publicly available single cell sequencing data of small intestinal enterocytes isolated from Crohn's patients [44], the NADPH oxidase Duox2 and its maturation factor Duoxa2 were observed to be among the highest upregulated genes".

This backs the authors' own warning ("DUOX2 is often inflammation induced, care is needed"). In this dataset DUOX2 is detected in only 1.7% of the label's cells, so it does not work as a marker here.

### Other villus tip genes seen while searching

These were not in the search plan. They are noted as leads only.

- **Barkai et al. 2026**, "Spatial Rewiring of Enterocyte Identity in Celiac Disease", bioRxiv, DOI 10.64898/2026.02.14.705877. Human VisiumHD and snRNA-seq. Section "Enterocytes in CeD undergo zonal reprogramming": "villus tip-specific expression of the water channel AQP10".
- **Berková et al. 2022**, "Terminal differentiation of villus-tip enterocytes is governed by distinct members of Tgfβ superfamily", bioRxiv, DOI 10.1101/2022.11.11.516138. Mouse. "the villus-tip enterocytes specifically express proteins acting as immunomodulators Ada and Nt5e (Cd73)."
- Moor et al. 2018 (above), mouse tip signature: Klf4, Egfr, Neat1, Malat1, adhesion and purine metabolism genes.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| APOA1 | 1 | 2 | 95.5 | 1/27 | EEC S 80% |
| APOC3 | 3 | 8 | 89.6 | 1/27 | EEC S 73% |
| APOB | 4 | 1 | 99.0 | 1/27 | Mid Villus Enterocytes 87%; EEC S 80% |
| GUCA2A | 16 | 28 | 94.2 | 1/27 | Paneth Cells 94%; Crypt Top Colonocytes 92%; EEC S 89% |
| CDHR5 | 104 | 10 | 98.9 | 1/27 | Mid Villus Enterocytes 97%; EEC S 97%; Crypt Top Colonocytes 91%; 50% or more in 19 of 27 labels |
| DUOX2 | not in top 200 | not in top 200 | 1.7 | 15/27 | Foveolar Cells 66% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| APOA1 | listed (canonical) | direct: villus tip in mouse (Cohen 2021); intermediate and mature enterocytes in human (Gomez-Martinez 2022) | rank 1 (logFC) | 96%, 1st; EEC S 80% | supported as a mature enterocyte marker; not tip-specific in human |
| APOC3 | listed (canonical) | indirect: small intestine vs colon marker (Negoro 2018) | rank 3 (logFC) | 90%, 1st; EEC S 73% | plausible, weakly cited |
| APOB | listed (canonical) | direct: protein in villus surface enterocytes, human (Patterson 2003); mature enterocytes (Gomez-Martinez 2022) | rank 1 (score) | 99%, 1st; Mid Villus Enterocytes 87% | supported for villus enterocytes; not tip-specific |
| GUCA2A | listed | direct in mouse: mature enterocytes at villus tips (Dye 2019); contradicts in human duodenum (Brenna 2016) | rank 16 (logFC) | 94%, 1st; Paneth 94%, Crypt Top Colonocytes 92% | region-dependent; not specific |
| CDHR5 | listed | indirect: brush border of differentiated enterocytes (Mödl 2023; Pinette 2019) | rank 104 (logFC) | 99%, 1st; broad | pan-enterocyte; weak as a tip marker |
| DUOX2 | listed; AA warns it is inflammation induced | direct in mouse: apical villus enterocytes (Castrillón-Betancur 2023); induced in IBD (Paeslack 2026) | not in top 200 | 1.7%, 15th; Foveolar Cells 66% | not a marker here; consider removing |

- The three canonical apolipoproteins are well supported as markers of mature absorptive enterocytes. They rank top in DE. But they are high in Mid Villus Enterocytes and EEC S too, and no paper found puts APOA1, APOC3 or APOB at the tip alone.
- The papers that do define the villus tip name other genes: APOA4 (human ISH, Gomez-Martinez 2022), AQP10 (human, Barkai 2026), and ADA, NT5E, KLF4 in mouse. These could be checked in this dataset as better tip markers.
- DUOX2 should probably be dropped. It is barely detected here, and both the authors and the literature tie it to inflammation.
- The mapping to CL:0000584 *enterocyte* was taken at face value; this report does not test it.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:1000334 *villus tip enterocyte*
- **Parents:** CL:0000584 *mature enterocyte*; CL:0002254 *epithelial cell of small intestine*; CL:1000335 *enterocyte of epithelium of intestinal villus*
- **Against CAP:** Change. A more specific term fits the label. CAP's CL:0000584 is now *mature enterocyte*, which is still true but less specific. CL:1000334 was renamed *villus tip enterocyte* in this release, but its definition was not updated and still describes any small-intestine enterocyte.
- **Definition:** "An enterocyte that is part of the epithelium of small intestine."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** APOA1, APOB, GUCA2A, DUOX2
- **indirect:** APOC3, CDHR5

## Gaps

- Moor et al. 2018 figures were not checked for Apoa1, Apob or Apoc3 zonation. ASTA does not index figure legends.
- APOA4, AQP10, ADA and NT5E have not been checked in this dataset's DE or expression.
- The CAP rationale names MTTP and ACE2, which are not in the marker list. They were not searched.
- No human paper was found naming APOC3 as a mature or villus tip enterocyte marker.
- Lévy et al. and Xin et al. were not looked up for full citation details.
