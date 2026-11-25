# Enterocyte Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Enterocyte Progenitors", CAP label 951563, 12,589 cells
- **CAP term:** CL:4047019 *early enterocyte*. In CL v2026-11-13 this id is renamed *lower villus enterocyte*.
- **Best term in CL v2026-11-13:** CL:0019038 *small intestine enterocyte progenitor cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | OLFM4, ADH1C, REG1A |
| marker genes | OLFM4, ADH1C, REG1A, LCN2 |
| negative markers | none |
| synonyms | absorptive progenitor, absorptive TA |
| rationale | "These sit between the TA compartment and early enterocytes, with OLFM4, ADH1C, REG1A and LCN2 still up alongside a bit of leftover proliferation like PCNA and HELLS, and a lot of them are ribosomal-high which makes them hard to pull cleanly apart from cycling TA and early enterocytes …" |
| rationale DOIs | none |
| ontology assessment | "No specific CL term for enterocyte progenitors - we separate these from early enterocytes to provide more resolution on epithelial subtypes" |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Enterocytes › Enterocyte Progenitors |
| `hgca_celltype_v0` | none given |
| Markers | OLFM4, ADH1C, REG1A, LCN2 |
| Negative markers | none given |
| CL term | none given (tissue: UBERON:0001277 intestinal epithelium) |
| approvals | none recorded |
| comment | none |

On the parent "Enterocytes" row (markers REG1A, CCL25; CL:0000584 enterocyte), AA writes: "I don't think REG1A is a pan-enterocyte marker. Added CCL25 as is a good differentiator between colonocytes and enterocytes".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "enterocyte progenitors", OLFM4, ADH1C or REG1A. LCN2 appears once, in another label and another context:

> "mid crypt colonocytes with high levels of interferon signaling-related genes (ISG20, LCN2, PI3) …"

## Literature (ASTA)

### OLFM4: direct support for early (not yet mature) enterocytes; best known as a stem cell marker

1. **Zhao et al. 2025**, "Multiomic analysis reveals cellular, transcriptomic and epigenetic changes in intestinal pouches of ulcerative colitis patients", *Nat Commun*. DOI 10.1038/s41467-025-56212-2, PMC11751449, PMID 39837850. Human ileum and pouch. Methods, "Cell-type annotation based on scRNA-seq data":
   > "Enterocytes in the EC1-1 cluster is at an earlier differentiation stage than EC1-2, with higher OLFM4 expression."

   They say the same of colonic-type enterocytes: "EC2-1 cluster is at an earlier differentiation stage than EC2-2, with higher OLFM4 expression."
2. **Xiao et al. 2024**, "Single-cell profiling of the pig cecum at various developmental stages", *Zoological Research*. DOI 10.24272/j.issn.2095-8137.2023.007, PMC10839672, PMID 38114433. Pig, not human or mouse. Section "Epithelial cell heterogeneity in pig cecum":
   > "The enterocyte progenitor cells expressed both enterocyte marker genes APOBEC1 and CA1 and intestinal stem cell marker gene OLFM4."
3. **Reynolds et al. 2013**, "Canonical Wnt signals combined with suppressed TGFβ/BMP pathways promote renewal of the native human colonic epithelium", *Gut*. DOI 10.1136/gutjnl-2012-304067, PMC3963552, PMID 23831735. Human colon. Discussion:
   > "it is likely that immunolabelling of LGR5 Hi /OLFM4 + cells indicate the human intestinal stem cells proper and that LGR5 Lo /OLFM4 + are progenitors. Indeed, OLFM4 mRNA expression has been shown to extend beyond LGF5 Hi cells."
4. OLFM4 is mainly cited as a stem cell marker. Schuijers et al. 2014 (*Stem Cell Reports*, mouse) conclude "Olfm4 is a bona fide intestinal stem cell marker". I did not look up its identifiers. This fits our data: OLFM4 is detected in 90% of Intestinal Stem Cells and 94% of TA cells here.

Two searches were run.

### ADH1C: direct support for absorptive progenitors, but in the colon only

1. **Zeineldin et al. 2026**, "ADH1C Down-Regulation Is a Key Hypoxia Response in Colon Epithelium", *American Journal of Pathology*. DOI 10.1016/j.ajpath.2025.12.008, PMC13084684, PMID 41539438. Human colon. Section "ADH1C Transcripts Localize to Transit-Amplifying and Progenitor Cells in Normal Crypts":
   > "Immunohistochemistry of ischemic colitis and normal colonic mucosa revealed nonuniform ADH1C expression in colon crypts, with highest expression in the mid-lower portions of the crypt, corresponding to TA and absorptive progenitor cells … analysis of ADH1C transcripts from single-cell RNA sequencing of normal human colon epithelial cells similarly showed that transcripts were most enriched in cells mapping to the TA, stem cell, and absorptive lineages."

   And: "ADH1C transcripts were relatively lower in differentiated cell types, including Paneth cells, goblet cells, and tuft cells".
2. I found no paper naming ADH1C as a marker of small-intestine enterocyte progenitors. This label is under "Enterocytes", and the authors' table treats enterocytes as small-intestine cells (see the CCL25 comment above). In our data ADH1C is detected more in Lower Villus Enterocytes (67%) than here (60%).

Two searches were run.

### REG1A: direct support for immature (villus-base) enterocytes in mouse; small-intestine enterocytes and Paneth cells in human

1. **Díez-Sánchez et al. 2024**, "LSD1 drives intestinal epithelial maturation and controls small intestinal immune cell composition independent of microbiota in a murine model", *Nature Communications*. DOI 10.1038/s41467-024-47815-2, PMC11035651, PMID 38649356. Mouse duodenum. Section "LSD1 controls enterocyte maturation, independent of BMP signaling":
   > "This suggests that cKO villi are filled with immature enterocytes that would normally only reside at the villus-base. … In addition, we observed a change in distribution for villus-base marker Reg1, going from villus-base-restricted in WT animals to throughout the duodenal villus structure in cKO littermate animals (Fig. 1G)."

   Mouse Reg1 is the counterpart of human REG1A, but the mapping is not one-to-one; I have not checked it.
2. **Zhou et al. 2025**, "Inducible, but not constitutive, pancreatic REG/Reg isoforms are regulated by intestinal microbiota and pancreatic diseases", *Mucosal Immunology*. DOI 10.1016/j.mucimm.2025.05.003, PMC12798711, PMID 40398680. Re-analysis of a human scRNA-seq dataset. Section "Gut enterocytes and pancreatic acinar cells are enriched for REG/Reg transcripts …":
   > "REG1A was the most abundant isoform, predominantly expressed by small intestinal epithelial cells, with much lower levels in large intestine (Fig. S3I). Small intestinal enterocytes were the dominant population expressing REG1A and REG1B"

   This supports REG1A as a small-intestine enterocyte gene, not a progenitor-specific one. The detail is in a supplementary figure, which ASTA does not index.
3. **Koopen et al. 2021**, "Duodenal Anaerobutyricum soehngenii infusion stimulates GLP-1 production …", *Gut*. DOI 10.1136/gutjnl-2020-323297, PMC9279853, PMID 34697034. Human duodenum. Section "Gut microbiota":
   > "By immunostaining, we found that Reg1B and Reg1A are localised at the base of small-intestinal crypts with Reg1B being more prominently expressed by Paneth cells as compared with its expression (at a lower extent) in enterocytes; this is corroborated by a previous study describing REG1A, REG1B, and REG3 gene expression in Paneth cells."
4. **Granlund et al. 2013**, "REG gene expression in inflamed and healthy colon mucosa explored by in situ hybridisation", *Cell and Tissue Research*. DOI 10.1007/s00441-013-1592-z, PMC3663985, PMID 23519454. Human colon. Section "ISH and IHC analyses":
   > "Normal samples showed no ISH staining for REG1A, REG1B and REG3."

   The Paneth cells they link REG1A to are metaplastic Paneth cells in IBD colon (inflamed and un-inflamed) and in inflamed non-IBD colitis, not normal small-intestine Paneth cells. Section "Discussion":
   > "Our analysis shows that metaplastic Paneth cells in both un-inflamed samples from IBD patients and in inflamed colonic mucosa express REG1A, REG1B and REG3A mRNA."

   They suggest REG1A in healthy small intestine might also come from Paneth cells, but add: "we have as yet been unable to demonstrate such a correlation unequivocally." So this paper does not show REG1A in normal small-intestine Paneth cells. Our data does: REG1A is detected in 99% of Paneth Cells, slightly more than here (98%). That matches AA's comment that REG1A is not a pan-enterocyte marker.

Two searches were run.

### LCN2: none found for progenitors; known as an inflammation-induced epithelial gene

1. **Toyonaga et al. 2016**, "Lipocalin 2 prevents intestinal inflammation by enhancing phagocytic bacterial clearance in macrophages", *Scientific Reports*. DOI 10.1038/srep35014, PMC5062163, PMID 27734904. Mouse colon, citing human data. Discussion:
   > "Lcn2 expression was mainly observed in the colonic epithelial cells and partly in the infiltrating immune cells. Also, Østvik et al. reported upregulated Lcn2 expression in the colonic epithelia of patients with active IBD compared to patients with inactive IBD by in situ hybridisation"

   And in the introduction: "it is also expressed in macrophages and epithelial cells of the respiratory and gastrointestinal tracts in response to inflammatory signals". I did not look up Østvik et al.
2. I found no paper naming LCN2 as a marker of enterocyte progenitors or of any absorptive maturation stage. The HGCA preprint itself uses LCN2 as an interferon-related gene in mid crypt colonocytes. In our data LCN2 is detected in 48% of this label, and more in Foveolar Cells (89%), Colonocyte Progenitors (66%) and Mid Crypt Colonocytes (65%). Its level here may track inflammation in the donors rather than cell identity. I have not checked this.

Two searches were run.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| OLFM4 | 2 | 1 | 99.1 | 1/27 | TA 94%; Intestinal Stem Cells 90%; >=50% in 11 of 27 labels |
| ADH1C | not in top 200 | not in top 200 | 59.9 | 2/27 | Lower Villus Enterocytes 67% |
| REG1A | 1 | 2 | 98.0 | 2/27 | Paneth Cells 99% |
| LCN2 | not in top 200 | not in top 200 | 48.3 | 7/27 | Foveolar Cells 89%; Colonocyte Progenitors 66%; Mid Crypt Colonocytes 65% (+3 more) |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| OLFM4 | listed | direct: earlier-stage enterocytes have higher OLFM4 (Zhao 2025, human); OLFM4+ progenitors (Reynolds 2013, human colon) | rank 2 (logFC), 1 (score) | 99%, 1st; TA 94%, ISC 90% | supported for early absorptive cells; shared with stem and TA cells |
| ADH1C | listed | direct, colon only: TA and absorptive progenitors (Zeineldin 2026) | not in top 200 | 60%, 2nd; Lower Villus Enterocytes higher | plausible; not specific; no small-intestine evidence found |
| REG1A | listed; AA says not pan-enterocyte | direct in mouse: villus-base (immature) enterocyte marker (Díez-Sánchez 2024); human: small-intestine enterocytes (Zhou 2025) and Paneth cells (Koopen 2021); metaplastic Paneth cells in inflamed colon (Granlund 2013) | rank 1 (logFC), 2 (score) | 98%, 2nd; Paneth Cells 99% | supported for small-intestine early enterocytes; shared with Paneth cells |
| LCN2 | listed | none found for this cell type; inflammation-induced epithelial gene (Toyonaga 2016) | not in top 200 | 48%, 7th; Foveolar Cells 89% | weak; consider dropping |

- OLFM4 and REG1A are the strongest markers here. Together they fit a small-intestine absorptive cell just above the stem and TA zone.
- Neither is specific on its own. OLFM4 is shared with stem and TA cells, and REG1A with Paneth cells. The pair, plus the lack of Paneth and stem markers, is what defines the label.
- ADH1C evidence is from the colon. It does not separate this label from colon progenitors or from lower villus enterocytes.
- LCN2 has no literature support as a progenitor marker and is not in this label's top DE genes.
- The label sits on CL:4047019 *early enterocyte*. The authors say no CL term exists for enterocyte progenitors, and the CAP synonyms are "absorptive progenitor" and "absorptive TA". The markers fit "early enterocyte" as well as they fit a progenitor. Whether a new term is needed is a mapping question, not settled here.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0019038 *small intestine enterocyte progenitor cell*
- **Parents:** CL:0019037 *enterocyte progenitor cell*
- **Against CAP:** **Change needed.** The CAP id was renamed in this release and now means a different cell type. CAP's CL:4047019 was *early enterocyte* and is now *lower villus enterocyte*. CL:0019038 is new in this release.
- **Definition:** "An enterocyte progenitor cell that is part of the epithelium of small intestine."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** OLFM4, ADH1C, REG1A
- **none found:** LCN2

## Gaps

- Schuijers et al. 2014 (OLFM4) identifiers were not looked up.
- Østvik et al. (LCN2 in IBD colon epithelium) was not looked up.
- The mouse Reg1 to human REG1A match was not checked.
- Zhou 2025 and Zeineldin 2026 put key results in supplementary figures, which ASTA does not index.
- No small-intestine evidence was found for ADH1C.
- Whether LCN2 detection here tracks donor inflammation has not been checked.
