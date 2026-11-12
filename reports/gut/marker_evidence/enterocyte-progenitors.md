# Enterocyte Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Enterocyte Progenitors", CAP label 951563, 12,589 cells
- **CAP term:** CL:4047019 *early enterocyte*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | OLFM4, ADH1C, REG1A |
| marker genes | OLFM4, ADH1C, REG1A, LCN2 |
| negative markers | none |
| synonyms | absorptive progenitor, absorptive TA |
| rationale | "These sit between the TA compartment and early enterocytes, with OLFM4, ADH1C, REG1A and LCN2 still up alongside a bit of leftover proliferation like PCNA and HELLS, and a lot of them are ribosomal-high which makes them hard to pull cleanly apart from cycling TA and early enterocytes so we annotate them as absorptive progenitors where the absorptive markers were coming up but maturation hadn't really kicked in yet." |
| rationale DOIs | none |
| ontology assessment | "No specific CL term for enterocyte progenitors - we separate these from early enterocytes to provide more resolution on epithelial subtypes" |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Enterocytes › Enterocyte Progenitors |
| `hgca_celltype_v0` | none (new in v1) |
| Markers | OLFM4, ADH1C, REG1A, LCN2 |
| Negative markers | none given |
| CL term | none given on this row |
| approvals | none recorded |
| comment | none |

On the parent "Enterocytes" row (markers REG1A, CCL25; CL:0000584 enterocyte), AA writes: "I don't think REG1A is a pan-enterocyte marker. Added CCL25 as is a good differentiator between colonocytes and enterocytes". On the "Epithelial" row, JRT notes that "the vast majority of markers here refer to the colon" and that "The SI data here is largely is derived from the ileum".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "enterocyte progenitors", OLFM4, ADH1C or REG1A. The only marker sentence is about LCN2 in a different label, in ulcerative colitis remission: "mid crypt colonocytes with high levels of interferon signaling-related genes (ISG20, LCN2, PI3)".

## Literature (ASTA)

### OLFM4: indirect support (a stem cell marker; progenitor use only in pig)

1. **Schuijers et al. 2014**, "Robust Cre-Mediated Recombination in Small Intestinal Stem Cells Utilizing the Olfm4 Locus", *Stem Cell Reports*. DOI 10.1016/j.stemcr.2014.05.018, PMC4175542, PMID 25254337. Mouse, with a human statement. Results:
   > "OLFM4 was also shown to be expressed in the stem cell compartment of the human small intestine, the colon, and a subset of colorectal cancers. In the mouse, it is restricted to the small intestine."

   For the human claim they cite **van der Flier et al. 2009**, "OLFM4 is a robust marker for stem cells in human intestine and marks a subset of colorectal cancer cells.", *Gastroenterology*, DOI 10.1053/j.gastro.2009.05.035, PMID 19450592. ASTA returned no text snippet from it, so the claim is not checked at its source.
2. **Xiao et al. 2024**, "Single-cell profiling of the pig cecum at various developmental stages", *Zoological Research*. DOI 10.24272/j.issn.2095-8137.2023.007, PMC10839672, PMID 38114433. Pig cecum, not human. Section "Epithelial cell heterogeneity in pig cecum":
   > "The enterocyte progenitor cells expressed both enterocyte marker genes APOBEC1 and CA1 and intestinal stem cell marker gene OLFM4."

   This is the only snippet found that names OLFM4 in a cell type called "enterocyte progenitor". The paper is in pig and in the large bowel (cecum).

OLFM4 is well cited as a crypt stem cell marker. No human paper in the ASTA index was found naming it as a marker of enterocyte progenitors or absorptive TA cells. Two searches were run.

### ADH1C: direct support in colon only

1. **Zeineldin et al. 2026**, "ADH1C Down-Regulation Is a Key Hypoxia Response in Colon Epithelium", *American Journal of Pathology*. DOI 10.1016/j.ajpath.2025.12.008, PMC13084684, PMID 41539438. Human colon. Section "ADH1C Transcripts Localize to Transit-Amplifying and Progenitor Cells in Normal Crypts":
   > "Immunohistochemistry of ischemic colitis and normal colonic mucosa revealed nonuniform ADH1C expression in colon crypts, with highest expression in the mid-lower portions of the crypt, corresponding to TA and absorptive progenitor cells (Figure 3D). … analysis of ADH1C transcripts from single-cell RNA sequencing of normal human colon epithelial cells similarly showed that transcripts were most enriched in cells mapping to the TA, stem cell, and absorptive lineages"

   This supports ADH1C in absorptive progenitors, but in the colon. This label is under "Enterocytes" (small intestine) in the authors' hierarchy.
2. No paper in the ASTA index was found naming ADH1C as a marker of small-intestinal enterocyte progenitors or early enterocytes. Three searches were run; one timed out with no result.

### REG1A: indirect support (small-intestine enterocytes and newly made crypt cells; also Paneth)

1. **Zhou et al. 2025**, "Inducible, but not constitutive, pancreatic REG/Reg isoforms are regulated by intestinal microbiota and pancreatic diseases", *Mucosal Immunology*. DOI 10.1016/j.mucimm.2025.05.003, PMC12798711, PMID 40398680. Human, re-analysis of a public scRNA-seq dataset. Section "Gut enterocytes and pancreatic acinar cells are enriched for REG/Reg transcripts and the upstream signaling receptor IL22RA1/Il22ra1":
   > "REG1A was the most abundant isoform, predominantly expressed by small intestinal epithelial cells, with much lower levels in large intestine (Fig. S3I). Small intestinal enterocytes were the dominant population expressing REG1A and REG1B"

   The dataset they use (their ref 35) is **Burclaff et al.**, "A Proximal-to-Distal Survey of Healthy Adult Human Small Intestine and Colon Epithelium by Single-Cell Transcriptomics", DOI 10.1016/j.jcmgh.2022.02.007, PMC9043569, PMID 35176508. The cell-type detail is in a supplementary figure, which ASTA does not index.
2. **van Beelen Granlund et al. 2013**, "REG gene expression in inflamed and healthy colon mucosa explored by in situ hybridisation", *Cell and Tissue Research*. DOI 10.1007/s00441-013-1592-z, PMC3663985, PMID 23519454. Human colon, mostly IBD tissue. Discussion:
   > "The REG1A expression pattern suggests that newly proliferated epithelial cells have REG1A expression capacity but that they lose this capability during differentiation."

   They also report no REG1A ISH signal in normal colon samples, and link epithelial REG1A to nearby Paneth cells.

Neither paper names REG1A as a marker of enterocyte progenitors as such. Together they place it in small-intestine enterocytes and in young crypt cells near Paneth cells. In this dataset REG1A is highest in Paneth Cells, which fits the second paper. One search was run.

### LCN2: contradicts, in healthy small intestine

1. **Thorsvik et al. 2018**, "Expression of neutrophil gelatinase-associated lipocalin (NGAL) in the gut in Crohn's disease", *Cell and Tissue Research*. DOI 10.1007/s00441-018-2860-8, PMC6209058, PMID 29869714. Human colon, ileum and jejunum, by IHC and ISH. Section "NGAL-expression in colon, ileum and jejunum":
   > "In healthy terminal ileum, there was prominent NGAL/LCN2 expression in a subset of PCs and EECs, with weak to no expression in epithelial goblet cells or enterocytes (Fig. 2e, f). Inflamed terminal ileum showed expression in granulocytes (IHC only) and epithelial cells, both in crypts and villi."

   And: "In healthy jejunum, there was weak to no NGAL/LCN2 expression in the epithelium and the EECs."

   So in healthy small intestine LCN2 is in Paneth and enteroendocrine cells, not enterocytes. It rises in enterocytes with inflammation.
2. The HGCA preprint itself uses LCN2 as an interferon-signalling gene in mid crypt colonocytes in ulcerative colitis, not as an enterocyte progenitor marker.

No paper was found naming LCN2 as a marker of enterocyte progenitors. Two searches were run; the second timed out with no result.

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| OLFM4 | 2 | 1 | 99.1 | 1/27 | TA 94%; ISC 90%; ≥50% in 11 of 27 labels |
| ADH1C | not in top 200 | not in top 200 | 59.9 | 2/27 | Lower Villus Enterocytes 67% |
| REG1A | 1 | 2 | 98.0 | 2/27 | Paneth Cells 99% |
| LCN2 | not in top 200 | not in top 200 | 48.3 | 7/27 | Foveolar Cells 89%; Colonocyte Progenitors 66%; Mid Crypt Colonocytes 65% (+3 more) |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| OLFM4 | listed | indirect: stem cell marker (Schuijers 2014 citing van der Flier 2009); "enterocyte progenitor" only in pig cecum (Xiao 2024) | rank 2 (logFC), 1 (score) | 99%, 1st; TA 94%, ISC 90% | marks the crypt/stem-TA end; not specific vs TA or ISC |
| ADH1C | listed | direct in colon: absorptive progenitors (Zeineldin 2026); none for small intestine | not in top 200 | 60%, 2nd; Lower Villus Enterocytes higher | plausible but cited only for colon; not specific |
| REG1A | listed; reviewer says not a pan-enterocyte marker | indirect: small-intestine enterocytes (Zhou 2025, from Burclaff data); newly made crypt cells near Paneth cells, colon (van Beelen Granlund 2013) | rank 1 (logFC), 2 (score) | 98%, 2nd; Paneth 99% | strong in DE; shared with Paneth cells |
| LCN2 | listed | contradicts in healthy ileum/jejunum: Paneth and EEC, not enterocytes (Thorsvik 2018) | not in top 200 | 48%, 7th; Foveolar 89%, colonocyte labels higher | weak; likely an inflammation signal, not a lineage marker |

- No marker is specific to this label. OLFM4 ties it to TA and stem cells. REG1A ties it to Paneth cells.
- The literature supports a crypt, early-absorptive identity in general. It does not name these four genes as a set for small-intestine enterocyte progenitors.
- The CAP rationale says the cells are hard to split from cycling TA and early enterocytes, and are often ribosomal-high. The DE and expression here agree: the top markers are shared with TA and ISC.
- LCN2 is a weak choice. It is higher in six other labels, and in healthy small intestine it is reported in Paneth and enteroendocrine cells. It could be dropped from the marker genes.
- The CAP term is CL:4047019 *early enterocyte*. The ontology assessment says there is no specific CL term for enterocyte progenitors. The mapping was not checked against the ontology here.

## Gaps

- van der Flier et al. 2009 (OLFM4 in human stem cells) has no indexed text in ASTA; not checked at source.
- Burclaff et al. 2022 supplementary figures were not checked for REG1A or ADH1C by cell type.
- Two searches (ADH1C in small intestine; LCN2 in immature enterocytes) timed out and were not re-run.
- PCNA and HELLS, named in the CAP rationale, were not checked.
- The CL mapping (step 2) was not checked in this report.
