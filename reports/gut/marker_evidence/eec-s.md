# EEC S: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC S", CAP label 951579, 177 cells
- **CAP term:** CL:0002281 *type S enteroendocrine cell*
- **Best term in CL v2026-11-13:** CL:0002281 *type S enteroendocrine cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | SCT, GIPR, SLC5A1 |
| marker genes | SCT |
| negative markers | none |
| rationale | "SCT alone is enough to identify" |
| rationale DOIs | none |

GIPR and SLC5A1 are canonical markers on CAP but are not in the marker gene list.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) › S Cells (SCT+) › EEC S |
| `hgca_celltype_v0` | EEC S Cells (SCT+) |
| Markers | SCT |
| Negative markers | none given |
| CL term | CL:0002281 type S enteroendocrine cell |
| approvals | two 👍 |
| comment | "Recent evidence suggests that this may not be a cell type.  Multiple EEC lineages express SCT.  https://github.com/obophenotype/cell-ontology/issues/2902#issuecomment-2591998390" |

The table also gives CL:0000164 (enteroendocrine cell) as a fill-in term for this row.

On the parent "Enteroendocrine Cells (EEC)" row, the markers are CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2 and SLC4A4. JC comments that a ghrelin/motilin subset is missing.

The CAP marker gene list matches this table. GIPR and SLC5A1 are not in the table. The table cites no papers for SCT.

## HGCA preprint text

The preprint's main text names EEC S only once. It says enteroendocrine cells "were subdivided into five peptide-defined populations (EEC L, EEC N, Enterochromaffin, EEC S, and EEC progenitors)". It does not mention SCT, GIPR or SLC5A1.

## Literature (ASTA)

### SCT: direct, but contradicts SCT as a marker of a separate S cell

SCT is the hormone that defines S cells. But several papers find SCT in most mature EEC types, in human and mouse. They do not find a separate SCT-high population.

1. **Hysenaj et al. 2024**, "Single-cell transcriptome analysis reveals secretin as a hallmark of human enteroendocrine cell maturation", *Scientific Reports*. DOI 10.1038/s41598-024-63699-0, PMC11169271, PMID 38866945. Human, using the Gut Cell Atlas (an earlier version of this atlas's data). Abstract:
   > "specific analyses into SCT-expressing cells reject the presence of any cell population that exhibits significantly elevated secretin expression compared to other cell populations, previously referred to as S cells. Instead, this investigation indicates that secretin production is realized jointly by other enteroendocrine subpopulations, validating corresponding observations in murine EECs also for human EECs. Furthermore, our findings corroborate that SCT expression peaks in mature EECs, in contrast, progenitor EECs exhibit markedly lower expression levels"
2. **Haber et al. 2017**, "A single-cell survey of the small intestinal epithelium", *Nature*. DOI 10.1038/nature24489, PMC6022292, PMID 29144463. Mouse. Section "EEC subsets taxonomy and characterization":
   > "Secretin (Sct), reported to be produced solely by S-cells 14 , was expressed by cells in all mature EEC subsets (Fig. 3c)"
3. **Beumer et al. 2018**, "Enteroendocrine cells switch hormone expression along the crypt-to-villus BMP signaling gradient", *Nature Cell Biology*. DOI 10.1038/s41556-018-0143-y, PMC6276989, PMID 30038251. Mouse, with human organoids. Abstract:
   > "We show that EEC hormones are differentially expressed between crypts (for example, Glp1) and villi (for example, secretin)."

   A review by the same group (Beumer, Gehart and Clevers, "Enteroendocrine Dynamics – New Tools Reveal Hormonal Plasticity in the Gut", section "Hormone plasticity") sums it up: "When BMP signaling is activated in organoids, L-cells lose Glp-1 and increase secretin, neurotensin and Pyy expression. ECs similarly gain secretin". I did not look up this review's identifiers.
4. **Manco et al. 2020**, "Clump sequencing exposes the spatial expression programs of intestinal secretory cells", *Nature Communications*. DOI 10.1038/s41467-021-23245-2, PMC8144370, PMID 34031373. Mouse. Results:
   > "Cells expressing Nts, Sct, Cck, and Gip showed late time stamps and peaked in expression at the villus tip"

These papers fit the authors' own comment in Supplemental Table 2 that "Multiple EEC lineages express SCT". They also fit this dataset, where SCT is detected in more EEC N cells (98%) than EEC S cells (71%). Hysenaj et al. found the same order in the earlier Gut Cell Atlas data (section "Exploratory analysis of SCT expression"):

> "N cells showed the highest expression of SCT, closely followed by K cells. Moderate SCT expression was also shown by EC, I, L and D cells."

### GIPR: none found

GIPR is the receptor for the hormone GIP. GIP itself is the K-cell hormone, a different gene. No paper in ASTA was found that names GIPR as a marker of S cells or of any EEC type. Three searches were run, one restricted to Hysenaj et al. 2024.

The one direct hit on gut GIPR points away from the epithelium. **Hammoud et al. 2024**, "Glucose-dependent insulinotropic polypeptide receptor signaling alleviates gut inflammation in mice", *JCI Insight*. DOI 10.1172/jci.insight.174825, PMC11948578, PMID 39723966. Mouse small intestine. Results:

> "Gipr mRNA transcripts were enriched within the lamina propria and muscle of the proximal (i.e., duodenum and jejunum) but not distal SB (i.e., ileum) (Figure 7D). Gipr expression in the lamina propria was further delineated by costaining Gipr-tdTomato-expressing cells with the epithelial cell marker E-cadherin (CDH1) and the immune cell marker CD45 showing that the receptor is not localized to either of these cell types"

This is mouse only, and it does not rule out low GIPR in human EECs. In this dataset GIPR is detected in only 13% of EEC S cells, less than in EC (34%), EEC L (31%) and the EEC parent label (31%).

### SLC5A1: indirect only; not specific to S cells

SLC5A1 encodes SGLT1, the main glucose transporter of absorptive enterocytes. Papers report it in several EEC types as a glucose sensor (K, L and EC cells). One paper links SGLT-dependent glucose sensing to secretin release, in rat. None names SLC5A1 as a marker of S cells.

1. **Modvig et al.**, "Secretin release after Roux-en-Y Gastric Bypass reveals a population of glucose-sensitive S-cells in distal small intestine". DOI 10.1038/s41366-020-0541-7, PMC7445113, PMID 32015474. ASTA lists the venue as bioRxiv, 2019; the DOI is a journal DOI, so this is probably the published version. Rat and human. Abstract:
   > "Glucose increased the secretion of secretin in a sodium-glucose cotransporter dependent manner when administered to the distal part but not into the proximal part of the rat small intestine."

   This is function, not a gene marker. It does not say which SGLT gene.
2. **Prescott and Liberles 2022**, "Internal senses of the vagus nerve", *Neuron*. DOI 10.1016/j.neuron.2021.12.020, PMC8857038, PMID 35051375. Review, mostly mouse:
   > "SGLT1 is expressed in several intestinal cell types, including both enterocytes and some enteroendocrine cells, and in enterocytes is thought to use sodium co-transport to drive glucose absorption up a steep concentration gradient."
3. **Lumsden et al. 2019**, "Sugar Responses of Human Enterochromaffin Cells Depend on Gut Region, Sex, and Body Mass", *Nutrients*. DOI 10.3390/nu11020234, PMC6412251, PMID 30678223. Human. Discussion:
   > "SGLT1 transcripts are present in EC cells from mouse and human [4,6], while SGLT1-dependent glucose transport in proximal (but not distal) L-cells triggers a glucose-dependent release of the incretin, glucagon-like peptide 1 (GLP-1)"
4. **Parker et al. 2012**, "Predominant role of active versus facilitative glucose transport for glucagon-like peptide-1 secretion", *Diabetologia*. DOI 10.1007/s00125-012-2585-2, PMC3411305, PMID 22638549. Mouse L cells. Discussion:
   > "We demonstrate here that genetic or pharmacological interference with SGLT1 abolishes glucose-triggered Ca 2+ responses and GLP-1 secretion from L cells in primary culture."

In this dataset SLC5A1 is detected in 74% of EEC S cells, but in 81-96% of villus enterocytes. It ranks 150th by score in the DE.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| SCT | 20 | 5 | 70.6 | 2/27 | EEC N 98% |
| GIPR | not in top 200 | not in top 200 | 13.0 | 8/27 | EEC Enterochromaffin (EC) 34%; EEC L 31%; Enteroendocrine Cells (EEC) 31% (+4 more) |
| SLC5A1 | not in top 200 | 150 | 74.0 | 4/27 | Mid Villus Enterocytes 96%; Villus Tip Enterocytes 92%; Lower Villus Enterocytes 81% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| SCT | listed; authors' own note says multiple EEC lineages express SCT | direct for SCT in EECs, but contradicts a separate S cell: Hysenaj 2024 (human), Haber 2017 (mouse), Beumer 2018 (mouse) | rank 20 (logFC), 5 (score) | 71%, 2nd; EEC N higher (98%) | the defining hormone, but not specific; EEC N has more |
| GIPR | not listed | none found; mouse gut Gipr is in lamina propria, not epithelium (Hammoud 2024) | not in top 200 | 13%, 8th; EC, EEC L higher | unsupported; consider removing |
| SLC5A1 | not listed | indirect: SGLT1 in enterocytes and K, L, EC cells; SGLT-dependent secretin release in rat (Modvig) | rank 150 (score) | 74%, 4th; villus enterocytes higher | not an S-cell marker; consider removing |

- SCT is the only marker the authors gave, and the only one with a clear DE signal here. But it is higher in EEC N than in EEC S.
- The literature, including a study of earlier Gut Cell Atlas data (Hysenaj 2024), finds no separate SCT-high population in human gut. The authors flagged the same doubt in Supplemental Table 2 and linked CL issue #2902.
- GIPR and SLC5A1 are on CAP as canonical markers but not in the authors' table. No paper supports either as an S-cell marker. Both are higher in other labels in this dataset.
- This label has 177 cells. Whether it is a real cell type or SCT-high cells from other EEC groups needs the annotation check (step 3): compare it with EEC N, EC and EEC L, and check regional source (duodenum vs ileum vs colon) in obs.
- The CAP term CL:0002281 *type S enteroendocrine cell* matches the label name. The authors' fill-in, CL:0000164 *enteroendocrine cell*, may be the safer mapping if this is not a distinct type. Neither term id has been re-checked in OLS4 here.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0002281 *type S enteroendocrine cell*
- **Parents:** CL:0000167 *peptide hormone secreting cell*; CL:0000458 *serotonin secreting cell*; CL:0009006 *enteroendocrine cell of small intestine*
- **Against CAP:** No change. The CAP term is still the best match. **The definition was rewritten in this release.** It now says S cells are "not a single transcriptomically distinct type" but a secretin-expressing state of several mature EEC types. That agrees with this report's literature finding. The label can keep the term, but the definition implies these 177 cells are SCT-high cells from several EEC types rather than a type of their own, which the step 3 check would test.
- **Definition:** "Any intestinal enteroendocrine cell that expresses secretin (sct). This is not a single transcriptomically distinct type, but rather a state exhibited by multiple transcriptomically distinct types of intestinal enteroendocrine cell when they mature."
- **Genes named in the definition:** SCT. Expressed across most mature EEC types in the literature, and higher in EEC N (98%) than in this label (71%), which fits the new definition.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **indirect:** SLC5A1
- **none found:** GIPR
- **contradicts:** SCT

## Gaps

- The CL issue #2902 comment linked by the authors has not been read.
- Hysenaj et al. 2024 figures (SCT per EEC subtype) have not been checked; ASTA does not index figure legends.
- Modvig et al. not checked for which SGLT gene or whether S cells express SLC5A1 directly; this may be in a figure.
- No search for other genes that might mark S cells better than SCT.
- Region of origin of the 177 cells has not been checked.
- Why GIPR and SLC5A1 were added on CAP is not recorded in the rationale.
