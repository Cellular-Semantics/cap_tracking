# Colonocyte Progenitors: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Colonocyte Progenitors", CAP label 951557, 13,609 cells
- **CAP term:** CL:4047018 *early colonocyte*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | NOTCH1, EDN1 |
| marker genes | NOTCH1, EDN1 |
| negative markers | none |
| synonyms | absorptive progenitor, colonocyte early progenitor |
| rationale | "Absorptive colonic progenitors, NOTCH1 and EDN1 with some residual cycling, committed towards the colonocyte lineage but not yet showing surface maturation like AQP8. There isn't a colonocyte progenitor term so these map to early colonocyte." |
| rationale DOIs | none |
| ontology assessment | "No specific CL term for colonocyte progenitors - we separate these from early colonocytes to provide more resolution on epithelial subtypes" |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Absorptive Epithelial › Colonocytes › Colonocyte Progenitors |
| `hgca_celltype_v0` | none given |
| Markers | NOTCH1, EDN1 |
| Negative markers | none given |
| CL term | none given on this row |
| comment | none |

On the parent "Colonocytes" row, VG writes: "a possibility could be using AQP8+ as marker of the most differentiated/top-crypt colonocyte. In that sense, I think ADH1C is a marker of AQP8-/less differentiated colonocyte." JRT adds: "AQP8 is a marker of surface colonocytes". That row maps to CL:1000347 *enterocyte of colon*.

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions "colonocyte progenitors", NOTCH1 or EDN1.

## Literature (ASTA)

### NOTCH1: indirect support only

1. **Garrido-Trigo et al. 2023**, "Macrophage and neutrophil heterogeneity at single-cell spatial resolution in human inflammatory bowel disease", *Nat Commun*. DOI 10.1038/s41467-023-40156-6, PMC10372067, PMID 37495570. Human colon, scRNA-seq and CosMx spatial imaging. Section "Inflammation-dependent alternative macrophages express neuregulin 1":
   > "HES1 and NOTCH1 were expressed in the intestinal epithelial compartment (Supplementary Fig. 7a). In contrast to HES1, NOTCH1 expression was lower in fully differentiated epithelial cell types."

   The same paragraph places NOTCH1 in "a progenitor cell type in healthy tissues (Epithelium Ribhi, Secretory Progenitors)". So it ties NOTCH1 to progenitors and the crypt in general, not to absorptive or colonocyte progenitors. The detail is in a supplementary figure, which ASTA does not index.
2. **Dali et al. 2025**, "Prenatal nicotine exposure induces epigenetic alterations in the Notch signaling genes in the proximal colon in rats", *BMC Genomics*. DOI 10.1186/s12864-025-11960-9, PMC12466058, PMID 41013184. Section "The Notch signaling is altered in nicotine samples":
   > "NOTCH1-positive cells were detected in the colonic crypt in the absorptive progenitor cell population [40,41]."

   This is a second-hand claim. ASTA resolves its ref 40 to **Castillo-Azofeifa et al. 2019**, "Atoh1+ secretory progenitors possess renewal capacity independent of Lgr5+ cells during colonic regeneration", *EMBO J*, DOI 10.15252/embj.201899984, PMID 30635334 (mouse). Ref 41 resolves to a Faculty Opinions note on "Notch/gamma-secretase inhibition turns proliferative cells in intestinal crypts and adenomas into goblet cells" (2005), DOI 10.3410/f.1026794.323541. A search restricted to these two found no text that supports the claim, so it is not checked at source.
3. Mouse lineage tracing (Mourão et al., "Lineage tracing of Notch1-expressing cells in intestinal tumours reveals a distinct population of cancer stem cells") is about tumour stem cells, not normal colonocyte progenitors. Not used.

No paper in the ASTA index was found naming NOTCH1 as a marker of colonocyte or absorptive progenitors in human single-cell data. NOTCH1 is a Notch receptor, and Notch signalling drives absorptive over secretory fate, so the choice is biologically sensible; but that general point was not searched for here and is not cited.

### EDN1: indirect, and points to stem cells rather than progenitors

1. **Mikuda et al. 2020**, "Deficiency in IκBα in the intestinal epithelium leads to spontaneous inflammation and mediates apoptosis in the gut", *J Pathol*. DOI 10.1002/path.5437, PMID 32222043. Mouse. Section "Hyperplasia and Paneth cell loss in crypts":
   > "A recent single-cell survey of intestinal epithelium identified Lgr5+ and Endothelin 1 (Edn1) as stem-cell specific markers for the least differentiated stem cells (intestinal stem cells (ISC)-I), and Olfactomedin 4 (Olfm4) as a pan-stem cell marker [45]."

   The same paragraph adds: "Both Lgr5 and Edn1 are targets of Wnt signalling". This is a second-hand claim. ASTA does not resolve their ref 45 to a paper, so the primary single-cell source is not identified or checked here.
2. A second search for Edn1 as a stem-cell marker found only the same passage. No paper in the ASTA index was found naming EDN1 as a marker of colonocyte or absorptive progenitors, in human or mouse.

The one claim found ties Edn1 to the least differentiated stem cells in mouse, not to committed absorptive progenitors. That fits this dataset, where EDN1 is as common in Intestinal Stem Cells (41.9%) as in this label (42.0%).

## This dataset: DE and expression

- DE is vs-rest, from CAP's precomputed DE for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| NOTCH1 | not in top 200 | not in top 200 | 47.9 | 1/27 | Intestinal Stem Cells (ISC) 39% |
| EDN1 | not in top 200 | not in top 200 | 42.0 | 1/27 | Intestinal Stem Cells (ISC) 42%; BEST4 Enterocytes 41%; Crypt Top Colonocytes 37% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| NOTCH1 | listed | indirect: lower in differentiated epithelium, highest in progenitors (Garrido-Trigo 2023, human); "absorptive progenitor" claim second-hand only (Dali 2025, rat paper citing mouse work) | not in top 200 | 48%, 1st; ISC 39% | plausible, weakly cited; not specific vs ISC |
| EDN1 | listed | indirect: mouse stem-cell (ISC-I) marker, second-hand (Mikuda 2020) | not in top 200 | 42%, 1st; ISC 42%, BEST4 41%, Crypt Top 37% | weak; literature and data both point to stem cells too; not specific |

- Neither marker is in this label's top 200 DE genes vs rest.
- Both are detected in this label more than any other, but only just. EDN1 is no better than in Intestinal Stem Cells, and is also common in BEST4 Enterocytes and Crypt Top Colonocytes.
- The CAP rationale defines the label partly by the absence of AQP8. AQP8 could be added as a negative marker on CAP, as suggested for Lower Crypt Colonocytes.
- The ontology note says there is no CL term for colonocyte progenitors. These cells are mapped to CL:4047018 *early colonocyte*, the same term as Lower Crypt Colonocytes. This may be a new-term candidate; that needs the full four-step check.
- In the Lower Crypt Colonocytes report, LEFTY1 was detected in 84% of Colonocyte Progenitors. LEFTY1 may mark this label better than either curated marker; this has not been checked against the literature.

## Gaps

- The primary source for Edn1 as a stem-cell marker (Mikuda 2020 ref 45) is not identified.
- Castillo-Azofeifa et al. 2019 has not been read for NOTCH1 in absorptive progenitors.
- Garrido-Trigo et al. 2023 Supplementary Fig. 7 (NOTCH1 by epithelial type) has not been seen; ASTA does not index figures.
- No better DE markers for this label were looked for. AQP8 and LEFTY1 levels were not re-measured here.
