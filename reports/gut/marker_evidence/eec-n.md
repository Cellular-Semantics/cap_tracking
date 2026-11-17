# EEC N: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "EEC N", CAP label 951575, 593 cells
- **CAP term:** CL:0002280 *type N enteroendocrine cell*
- **Best term in CL v2026-11-13:** CL:0002280 *type N enteroendocrine cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | NTS, CHGA, PCSK1 |
| marker genes | NTS |
| negative markers | none |
| synonyms | "unknown" |
| rationale | "NTS alone is enough to identify" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Enteroendocrine Cells (EEC) › N Cells (NTS+) › EEC N |
| `hgca_celltype_v0` | EEC N Cells |
| Markers | NTS |
| Negative markers | none given |
| CL term | CL:0002280 type N enteroendocrine cell |
| approvals | two 👍 |
| comment | "AA - added" |

The parent "Enteroendocrine Cells (EEC)" row lists CHGA, CHGB, NEUROD1, PCSK1N, FXYD3, CPE, SCG5, CA2, SLC26A2 and SLC4A4. On that row JC notes a missing ghrelin/motilin+ subset in proximal gut. That comment does not bear on N cells.

The table lists only NTS for this label. CHGA comes from the parent EEC row. PCSK1 is not in the table at all (the parent row has PCSK1N, a different gene). The table cites no papers.

## HGCA preprint text

The preprint's main text names "EEC N" once, in a list. Enteroendocrine cells "were subdivided into five peptide-defined populations (EEC L, EEC N, Enterochromaffin, EEC S, and EEC progenitors)". It does not mention NTS, CHGA or PCSK1 for this label.

## Literature (ASTA)

### NTS: direct support (defining hormone); not exclusive to N cells

NTS encodes neurotensin. N cells are defined by neurotensin, so NTS is the defining marker by name. Two searches.

1. **Helmstaedter et al. 1977**, "Ultrastructural identification of a new cell type — the N-cell as the source of neurotensin in the gut mucosa", *Cell and Tissue Research*. DOI 10.1007/BF00220968, PMID 338160. This is the paper that named the N cell. ASTA returned no snippet from it; the claim is checked here only through the papers that cite it (below).
2. **Degolier et al. 2013**, "Release of avian neurotensin in response to intraluminal contents in the duodenum of chickens", *Poultry Science*. DOI 10.3382/ps.2012-02595, PMID 23300309. Introduction (citing Helmstaedter 1977 and Sundler 1977):
   > "Mammalian intestinal NT is localized in enteroendocrine cells, called N cells, which are found scattered in the mucosal layer of the jejunum. There are a few N cells in the ileum, but they are very scarce in the duodenum (Helmstaedter et al., 1977a;Sundler et al., 1977a)."

   The same paragraph cites human data: "The presence of NT has also been demonstrated in the gastrointestinal tract of several other mammalian species including humans".
3. **Khan et al. 2024**, "Hungry for Relief: Potential for Neurotensin to Address Comorbid Obesity and Pain", *Appetite*. DOI 10.1016/j.appet.2024.107540, PMID 38852785. Section "Neurotensin and its receptors":
   > "Nts is also expressed in peripheral tissues, including the enteroendocrine N-cells of the intestinal jejunum and ileum (Frigerio et al., 1977;Gilliam-Vigh et al., 2023)."

   Gilliam-Vigh et al. 2023 is "Expression of Neurotensin and its Receptors Along the Intestinal Tract in Type 2 Diabetes Patients and Healthy Controls", *J Clin Endocrinol Metab*, DOI 10.1210/clinem/dgad146, PMID 36916883 (human). Its text was not searched.
4. **Hysenaj et al. 2024**, "Single-cell transcriptome analysis reveals secretin as a hallmark of human enteroendocrine cell maturation", *Sci Rep*. DOI 10.1038/s41598-024-63699-0, PMC11169271, PMID 38866945. Abstract (human, Gut Cell Atlas data):
   > "N cells producing neurotensin (NTS) … this study consolidates that the original dogma is outdated not only for murine and human organoid-derived EECs, but also for primary human EECs, showing that the expression of certain hormones is not restricted to their designated cell type."

**Caveat: NTS is shared with L cells.** Several single-cell studies find NTS in L-cell clusters rather than in a separate N cell cluster.

- **Billing et al. 2019**, "Single cell transcriptomic profiling of large intestinal enteroendocrine cells in mice …", *Mol Metab*. DOI 10.1016/j.molmet.2019.09.001, PMC6812004, PMID 31668387. Section "EEC heterogeneity in the colon" (mouse):
  > "Comparing the two L-cell clusters, one expressed high levels of Nts and Cck (denoted L Nts -cells) whereas the other had high levels of Insl5 (L Insl5 -cells)"
- **Baattrup et al. 2025** (section "Disease Models & Mechanisms"; mouse), citing **Gehart et al. 2019**, "Identification of Enteroendocrine Regulators by Real-Time Single-Cell Differentiation Mapping", *Cell*, DOI 10.1016/j.cell.2018.12.029, PMID 30712869 (mouse):
  > "Nts, Sct and Cck were reported to be co-expressed with Pyy and Gcg in a common EEC lineage (Gehart et al., 2019)."

  Baattrup et al. 2025 is "ETV1 is a key regulator of enteroendocrine PYY production", *Dis Model Mech*, DOI 10.1242/dmm.052610, PMC12746708, PMID 41048045.
- **Beumer et al. 2022**, "Mapping prohormone processing by proteases in human enteroendocrine cells using genetically engineered organoid models", *PNAS*. DOI 10.1073/pnas.2212057119, PMC9674236, PMID 36343264. Results (human organoids, citing Beumer et al. 2018):
  > "L cells express the GCG gene in crypts but switch to a cell type that enriches for neurotensin (NTS) when migrating toward the tip of the villus. This phenotype switch is controlled by a bone morphogenic protein (BMP) signaling gradient"

  The cited paper is Beumer et al. 2018, "Enteroendocrine cells switch hormone expression along the crypt-to-villus BMP signaling gradient", *Nat Cell Biol*, DOI 10.1038/s41556-018-0143-y, PMC6276989, PMID 30038251 (mouse, with human organoids). Its text was not searched. So NTS+ cells may be villus-stage L cells rather than a separate lineage.
- **Egozi et al. 2021**, "Insulin is expressed by enteroendocrine cells during human fetal development", *Nat Med*. DOI 10.1038/s41591-021-01586-1, PMID 34887578 (human fetal and neonatal small intestine): the authors found "N/I cells expressing neurotensin (NTS) and cholecystokinin (CCK)". So in their data NTS marks a mixed N/I cluster.
- **Hickey et al. 2023**, "Organization of the human intestine at single-cell resolution", *Nature*. DOI 10.1038/s41586-023-05915-x, PMC10356619, PMID 37468586. Their adult human EEC subtypes are D, I, K, Mo, S, L and enterochromaffin cells. They list no N cell cluster. Marker details are in Extended Data Fig. 6g,h, which ASTA does not index.

Species: human (Hysenaj 2024, Egozi 2021, Gilliam-Vigh 2023 by citation), mouse (Billing 2019, Gehart 2019), plus older multi-species immunostaining.

### CHGA: direct support as a pan-EEC marker; not specific to N cells

Two searches. Papers call CHGA a marker of all enteroendocrine cells. None found names it for N cells in particular, and none tested NTS and CHGA together in the same human cells.

1. **Atanga et al. 2024**, "Single Cell Analysis of Human Colonoids Exposed to Uranium-Bearing Dust", *Environ Health Perspect*. DOI 10.1289/EHP13855, PMC11108582, PMID 38771937. Section "Measurement of EECs in UBD-Treated Human Colonoids" (human organoids):
   > "We identified EECs by the expression of chromogranin A (CHGA) and chromogranin B (CHGB), both well characterized pan-EEC markers."
2. **McRae et al. 2024**, "Regulator of G-protein signaling expression in human intestinal enteroendocrine cells and potential role in satiety hormone secretion in health and obesity", *eBioMedicine*. DOI 10.1016/j.ebiom.2024.105283, PMC11367526, PMID 39142076. Section "Human colonic Mucosa clusters into 20 subsets and identifies an enteroendocrine subset" (human colon):
   > "The EEC cluster was identified by conserved expression of Chromogranin A (CgA), a hallmark for gut EECs."
3. **Bur et al. 2025**, "Duodenal neuroendocrine cells and neuromedin U in subjects with obesity …", *Physiol Rep*. DOI 10.14814/phy2.70489, PMC12339408, PMID 40790227. Discussion (human duodenum) gives a caveat:
   > "It has been suggested previously that chromogranin A labels the majority, but not all of the cells with known endocrine function in the intestinal epithelium, such as GLP-1 positive cells (Facer et al., 1985;Jorsal et al., 2018;Kampmann et al., 2016)."

Species: human. CHGA fits a parent-level EEC marker. It cannot separate N cells from other EEC subtypes. In this dataset it is higher in Enterochromaffin cells (100%) and EEC L (87%) than in EEC N (83%).

### PCSK1: indirect support; a general EEC processing enzyme

Two searches. PCSK1 encodes prohormone convertase 1/3 (PC1/3). No paper found names it as a marker of N cells. The support is that PC1/3 is an EEC enzyme and that it can process pro-neurotensin the way the gut does.

1. **Verde et al. 2025**, "The Interplay of UCP3 and PCSK1 Variants in Severe Obesity", *Curr Obes Rep*. DOI 10.1007/s13679-025-00631-1, PMC12031958, PMID 40281302. Section "PCSK1 and its Role in Obesity" (review):
   > "It is predominantly expressed in neuroendocrine tissues, including the hypothalamus, pancreas, and intestinal enteroendocrine cells, where it facilitates the precise cleavage of prohormones and proneuropeptides at specific recognition sites"
2. **Rovère et al. 1996**, "Evidence That PC2 Is the Endogenous Pro-neurotensin Convertase in rMTC 6-23 Cells and That PC1- and PC2-transfected PC12 Cells Differentially Process Pro-neurotensin", *J Biol Chem*. DOI 10.1074/JBC.271.19.11368, PMID 8626691. Abstract (rat cell lines):
   > "stable PC12/PC1 transfectants reproduced the pro-NT/NN processing pattern seen in the gut … PC2 and PC1 differentially process pro-NT/NN with brain and intestinal phenotype, respectively."

   This links PC1 (PCSK1) to gut-type neurotensin processing. It is a cell-line result, not a statement about N cells in tissue.
3. **Lund et al. 2018**, "Enterochromaffin 5-HT cells – A major target for GLP-1 and gut microbial metabolites", *Mol Metab*. DOI 10.1016/j.molmet.2018.03.004, PMC6001397, PMID 29576437. Section "Co-expression and storage of peptides and proteins with 5-HT in EC cells" (mouse):
   > "only prohormone convertase 1/3 (PC1/3), and not prohormone convertase 2, was expressed in the EC cells from both small and large intestine"

   So PCSK1 is also expressed in enterochromaffin cells. This fits our data, where EEC Enterochromaffin (EC) cells detect PCSK1 more often (88%) than EEC N (77%).
4. **Babcock et al. 2022**, "The genetics of monogenic intestinal epithelial disorders", *Hum Genet*. DOI 10.1007/s00439-022-02501-5, PMC10182130, PMID 36422736. Section "Enteroendocrine function" (human genetics): PCSK1 is listed among genes "largely involved in normal enteroendocrine-cell development / differentiation".

Beumer et al. 2022 (above) knocked out PCSK1 in human EEC organoids. The ASTA snippets did not show its effect on neurotensin; that result is likely in figures.

Species: human (review, genetics), mouse, rat cell lines.

## This dataset: DE and expression

- DE is vs-rest, computed on demand by CAP for this label (top 200 genes, ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| NTS | 51 | 6 | 94.1 | 1/27 | Enteroendocrine Cells (EEC) 56% |
| CHGA | 86 | 16 | 83.3 | 3/27 | EEC Enterochromaffin (EC) 100%; EEC L 87% |
| PCSK1 | 66 | 26 | 76.9 | 2/27 | EEC Enterochromaffin (EC) 88% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| NTS | listed (only marker) | direct: N cells are defined by neurotensin (Helmstaedter 1977, via Degolier 2013 and Khan 2024); human scRNA-seq (Hysenaj 2024, Egozi 2021). Also in L cells (Billing 2019, Beumer 2022) | rank 6 (score), 51 (logFC) | 94%, 1st; next EEC parent 56% | supported; the best marker here, but shared with villus L cells |
| CHGA | not listed for this label; on parent EEC row | direct as pan-EEC marker (Atanga 2024, McRae 2024); not N-specific | rank 16 (score), 86 (logFC) | 83%, 3rd; EC 100%, EEC L 87% | supported as EEC identity only; not a subtype marker |
| PCSK1 | not listed (parent row has PCSK1N, a different gene) | indirect: EEC prohormone convertase (Verde 2025); processes pro-neurotensin gut-style in cell lines (Rovère 1996); also in EC cells (Lund 2018) | rank 26 (score), 66 (logFC) | 77%, 2nd; EC 88% | plausible, not specific; weakest of the three |

- The CAP rationale ("NTS alone is enough to identify") fits the authors' table and our data. NTS is detected in 94% of EEC N cells and is ranked 6th by score.
- CHGA and PCSK1 were added as canonical markers on CAP but are not in the authors' table. Both are general EEC genes and are higher in Enterochromaffin cells. They confirm EEC identity but do not pick out N cells.
- Several single-cell papers find NTS in L cells, especially villus-tip L cells under BMP signalling (Beumer 2022, citing Beumer 2018). Adult human atlases often report no separate N cell cluster (Hickey 2023 lists D, I, K, Mo, S, L and EC cells only). So "EEC N" may partly be mature villus L cells. This is an annotation question (step 3), not a mapping one. GCG, PYY and SCT detection in this label has not been checked.
- The mapping to CL:0002280 *type N enteroendocrine cell* matches the label name and the authors' choice, taking the annotation at face value.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0002280 *type N enteroendocrine cell*
- **Parents:** CL:0000167 *peptide hormone secreting cell*; CL:0009006 *enteroendocrine cell of small intestine*
- **Against CAP:** No change. The CAP term is still the best match. The definition gained "This is a transcriptomically distinct type" in this release, with a comment citing DOI 10.1016/j.cell.2018.12.029.
- **Definition:** "An enteroendocrine cell found in the ileum and jejunum that produces neurotensin. This is a transcriptomically distinct type."
- **Genes named in the definition:** None by symbol; it names neurotensin as the product.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** NTS, CHGA
- **indirect:** PCSK1

## Gaps

- Helmstaedter et al. 1977 and Gilliam-Vigh et al. 2023 were not read; ASTA returned no snippets from them.
- Beumer et al. 2018 was not searched directly. Beumer et al. 2022's PCSK1 knockout effect on neurotensin is likely in a figure, which ASTA does not index.
- Hickey et al. 2023 EEC marker details are in Extended Data Fig. 6g,h, not checked.
- GCG, PYY, SCT and CCK detection in EEC N has not been measured, so overlap with EEC L (and I cells) is untested.
- No paper was found that names PCSK1 as an N cell marker.
