# Foveolar Cells: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Foveolar Cells", CAP label 951581, 119 cells
- **CAP term:** CL:0002179 *foveolar cell of stomach*
- **Best term in CL v2026-11-13:** CL:0002179 *foveolar cell of stomach*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | TFF2, TFF1, MUC5AC |
| marker genes | TFF2, TFF1, MUC5AC, AGR2 |
| negative markers | none |
| synonyms | surface mucous cell, foveolar cell |
| rationale | "This is the other type of metaplastic cell in the INFLARE signal, found in disease-adjacent tissue of the ileum. As INFLAREs these are lower quality, but show clear expression of MUC5AC and treffoils (TFF*)" |
| rationale DOIs | none |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Foveolar Cells |
| Markers | TFF2, TFF1, MUC5AC, AGR2 |
| Negative markers | none given |
| CL term | CL:0002179 foveolar cell of stomach |
| UBERON term | UBERON:0000483 epithelium, with the note "Update uberon to epithelium of stomach " |
| comment | none |

The parent rows are "Secretory Epithelial" (CL:1100001 *secretory epithelial cell*) and "Epithelial" (CL:0002251). On the "Epithelial" row JRT notes that "The SI data here is largely is derived from the ileum".

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The context file holds no preprint sentences that mention "foveolar cells" or any of the four markers.

## Literature (ASTA)

### Context: foveolar-like cells in the inflamed ileum

The CAP rationale ties this label to the INFLARE signal. That term comes from **Oliver et al. 2024**, "Single-cell integration reveals metaplasia in inflammatory gut diseases", *Nature*. DOI 10.1038/s41586-024-07571-1, PMC11578898, PMID 39567783. Section "Epithelial metaplasia in gut disease":

> "In the healthy duodenum, we observed MUC6 + mucous gland neck (MGN) cells and MUC5AC + surface foveolar cells phenotypically resembling cells of the Brunner's glands … Disease cells annotated as MGN or surface foveolar populations were enriched in the ileum of patients with IBD"

> "Owing to the low MUC5AC expression in scRNA-seq (Extended Data Fig. 6c-f and Supplementary Note 5), we refer to this distinct population in disease as 'surface foveolar-like'."

> "We located INFLAREs (MUC6 + AQP5 + BPIFB1 + ) at the crypt base and surface foveolar cells (MUC5AC + ) at the crypt top of metaplastic glands in Crohn's disease mucosa … MUC6 + or MUC5AC + cells were not found in the healthy ileum"

So in Oliver et al. the INFLAREs are the MUC6+ cells. The MUC5AC+ cells are a separate "surface foveolar-like" population at the top of the same metaplastic glands. The CAP rationale's "other type of metaplastic cell in the INFLARE signal" fits this. Oliver et al. name CEACAM7, CEACAM1, DUOX2 and LCN2 for the disease foveolar-like cells; TFF1, TFF2 and AGR2 are not named in the indexed text. Their marker plots are in Extended Data Fig. 6, which ASTA does not index.

### TFF2: indirect, and partly contradicts

TFF2 is a classic marker of mucous neck, antral gland and Brunner's gland cells, not of surface foveolar cells.

1. **Heuer et al. 2019**, "Different Forms of TFF2, A Lectin of the Human Gastric Mucus Barrier: In Vitro Binding Studies", *Int J Mol Sci*. DOI 10.3390/ijms20235871, PMC6928932, PMID 31771101. Introduction (human):
   > "The major expression sites in humans are the gastric mucous neck and antral gland cells and duodenal Brunner's glands, where it is co-secreted with the mucin MUC6 … Pathologically, TFF2 is expressed by the ulcer-associated cell lineage, e.g., in the ileum of patients with Crohn's disease [10]."
2. **Hu et al. 2003**, "Expression of TFF2 and Helicobacter pylori infection in carcinogenesis of gastric mucosa.", *World J Gastroenterol*. DOI 10.3748/WJG.V9.I5.910, PMID 12717829. Discussion (human):
   > "immunohistochemical expression of TFF2 was not observed at the surface epithelium, although expression of the corresponding mRNA was previously detected by in situ hybridization [2]."
3. **Zeng et al. 2023**, "Shared features of metaplasia and the development of adenocarcinoma in the stomach and esophagus", *Front Cell Dev Biol*. DOI 10.3389/fcell.2023.1151790, PMC10040611, PMID 36994101. Results (human):
   > "We also detected TFF2 in foveolar pit cells, which may be an inadvertent cross-reaction against TFF1 as the two antigens are over 60% homologous, and similar pit-cell TFF2 reactivity has been reported before"
4. **Goldenring 2018**, "Pyloric metaplasia, pseudopyloric metaplasia, ulcer-associated cell lineage and spasmolytic polypeptide-expressing metaplasia: reparative lineages in the gastrointestinal mucosa", *J Pathol*. DOI 10.1002/path.5066, PMC6026529, PMID 29508389. Section "Ulcer-associated cell lineage (UACL)" (human, Crohn's disease):
   > "This lineage was associated with production of EGF and demonstrated expression of trefoil factor 2 (TFF2) in cells at the bases of glands, with TFF1 expressed in mucous cells towards the lumen"

So in the Crohn's metaplastic gland, TFF2 is placed at the gland base (the INFLARE / MGN-like end) and TFF1 at the surface (the foveolar end). TFF2 mRNA in gastric surface cells is reported second-hand (Hu 2003, citing their ref 2; not looked up). Two searches.

### TFF1: direct support

1. **Clyne and May 2019**, "The Interaction of Helicobacter pylori with TFF1 and Its Role in Mediating the Tropism of the Bacteria Within the Stomach", *Int J Mol Sci*. DOI 10.3390/ijms20184400, PMC6769565, PMID 31500233. Section "Site-Specific Localisation of Trefoil Proteins and Co-Expression with Mucins in the Gastrointestinal Tract" (human):
   > "Within the stomach, TFF1 is expressed in large amounts in the mucus secretory foveolar cells throughout the stomach and is detected packaged alongside the secreted mucin, MUC5AC, in mucin granules of the apical mucous secretory vesicles"
2. **Muthupalani et al. 2019**, "Muc5ac null mice are predisposed to spontaneous gastric antro-pyloric hyperplasia and adenomas coupled with attenuated H. pylori induced corpus mucous metaplasia", *Lab Invest*. DOI 10.1038/s41374-019-0293-y, PMC6927550, PMID 31399638. Discussion (review of human and mouse):
   > "In the stomach, TFF1, also known as ps2/TFF1, is expressed in the superficial foveolar epithelium of the human corpus and antrum and binds to MUC5AC, the primary mucin in this location (24)."

   Their own staining (mouse): "Tff1 staining was primarily restricted to corpus surface foveolar epithelium."
3. In the Crohn's ulcer-associated lineage, TFF1 is in "mucous cells towards the lumen" (Goldenring 2018, above). In IBD colon, MUC5AC and TFF1 also turn up in goblet cells: "MUC5AC was sporadically expressed in goblet cells expressing MUC2 in both UC and CD … Some of the goblet cells expressing MUC5AC showed expression of TFF1." (**Kang et al. 2022**, "The Role and Function of Mucins and Its Relationship to Inflammatory Bowel Disease", *Front Med*, DOI 10.3389/fmed.2022.848344, PMC9120656, PMID 35602503; section "Differences Between Adult and Pediatric Patients"). This fits the high TFF1 detection in Mature Goblet Cells here.

### MUC5AC: direct support

1. **Zeng et al. 2023** (above). Results (human):
   > "Our IHC data demonstrated that MUC5AC was expressed by surface foveolar pit cells in the normal gastric corpus"
2. **Muthupalani et al. 2019** (above). Results (mouse):
   > "strong Muc5ac immunopositivity was observed primarily in the surface and foveolar epithelial pits of the gastric corpus of uninfected WT stomach, with infrequent staining of the glandular neck region."
3. **Oliver et al. 2024** (above) place MUC5AC+ surface foveolar cells at the crypt top of metaplastic glands in Crohn's disease ileum, by smFISH, and found none in healthy ileum (human).
4. **Arpa et al. 2021**, "Prognostic relevance and putative histogenetic role of cytokeratin 7 and MUC5AC expression in Crohn's disease-associated small bowel carcinoma", *Virchows Arch*. DOI 10.1007/s00428-021-03109-2, PMC8516779, PMID 33963925. Discussion (human), calls MUC5AC "the gastric foveolar cell marker" and notes "a lack of CK7 and MUC5AC expression in histologically normal ileal mucosa".

MUC5AC is the most specific of the four for gastric-type foveolar cells. Oliver et al. warn its scRNA-seq detection is low, which fits the 44.5% here.

### AGR2: indirect only; mouse data contradict a foveolar placement

1. **Gupta et al. 2012**, "Loss of Anterior Gradient 2 (Agr2) Expression Results in Hyperplasia and Defective Lineage Maturation in the Murine Stomach*", *J Biol Chem*. DOI 10.1074/jbc.M112.433086, PMID 23209296. Results (mouse):
   > "Agr2, Tff2, and GSII are thus expressed in mucous neck cells and deep antral gland cells in the Agr2 WT glandular stomach. Agr2 expression was not detected in any other cell type in the stomach."
2. **Boisteau et al. 2022**, "Anterior gradient proteins in gastrointestinal cancers: from cell biology to pathophysiology", *Oncogene*. DOI 10.1038/s41388-022-02452-1, PMID 36068336. Section "AGR family proteins expression in the gastrointestinal tract" (human, review):
   > "Cells exhibiting the highest expression of AGR2 throughout the entire gastrointestinal tract, and especially in the rectum, colon, ileum, and stomach, are mucus-secreting cells, namely goblet cells and gastric mucocytes. Undifferentiated cells, Paneth cells, and enterocytes are other specialized cells with high expression of AGR2 in the digestive tube."

AGR2 is a general mucus-cell gene across the gut. No paper found names it as a foveolar cell marker. Two searches.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.
- The label has only 119 cells.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| TFF2 | 54 | not ranked | 47.9 | 1/27 | Brunners Gland Cells 29% |
| TFF1 | 19 | 5 | 97.5 | 1/27 | Mature Goblet Cells 90% |
| MUC5AC | 17 | not ranked | 44.5 | 1/27 | Brunners Gland Cells 20% |
| AGR2 | not ranked | not ranked | 96.6 | 7/27 | Enterocyte Progenitors 100%; Colonocyte Progenitors 100%; Secretory Progenitors 99% (+3 more); detected in at least 50% of cells in 25 of 27 labels |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| TFF2 | listed | indirect / contradicts: mucous neck, antral gland and Brunner's gland marker; at gland base in Crohn's UACL (Heuer 2019; Goldenring 2018) | rank 54 (logFC) | 48%, 1st; Brunners Gland Cells 29% | weak as a foveolar marker; more a gland-base (MUC6+) cell marker |
| TFF1 | listed | direct: gastric foveolar cells, human and mouse (Clyne 2019; Muthupalani 2019) | rank 19 (logFC), 5 (score) | 98%, 1st; Mature Goblet Cells 90% | supported; not specific vs goblet cells, which also gain TFF1 in IBD |
| MUC5AC | listed | direct: gastric foveolar cells (Zeng 2023; Muthupalani 2019) and Crohn's ileum metaplasia (Oliver 2024) | rank 17 (logFC) | 45%, 1st; Brunners Gland Cells 20% | best-supported and most specific marker |
| AGR2 | listed | indirect: general GI mucus-cell gene (Boisteau 2022); mouse stomach mucous neck only (Gupta 2012) | not ranked | 97%, 7th; detected in ≥50% of cells in 25 of 27 labels | not a useful marker for this label |

- MUC5AC and TFF1 are well supported as foveolar markers. They match the "surface foveolar-like" cells that Oliver et al. 2024 found at the top of metaplastic glands in Crohn's ileum.
- TFF2 marks the gland-base, MUC6+ cells (mucous neck, Brunner's gland, INFLARE-like) more than foveolar cells. Its detection here (48%) may reflect mixing with those cells, or the metaplastic state.
- AGR2 is detected in almost every epithelial label. It could be dropped from the marker list, or kept as a non-specific mucus-cell gene.
- Oliver et al. 2024 name CEACAM7, CEACAM1, DUOX2 and LCN2 for the disease foveolar-like cells. These could be checked in this dataset.
- Mapping note: the CAP term is CL:0002179 *foveolar cell of stomach* (OLS4-checked; unchanged in CL v2026-11-13, which adds no intestinal foveolar term). See the section below: most cells in this label are not from ileum.

## Update 2026-11-17: foveolar cells outside the stomach, and where these cells come from

### Literature: foveolar-type cells in the ileum

In normal tissue, foveolar cells are gastric. Outside the stomach, foveolar-type (MUC5AC+) epithelium is reported in two settings: metaplasia after chronic injury, mainly Crohn's disease of the ileum and peptic injury of the duodenum, and congenital heterotopia, for example in Meckel's diverticulum.

1. **Kővári and Pai 2021**, "Upper Gastrointestinal Tract Involvement in Inflammatory Bowel Diseases: Histologic Clues and Pitfalls", *Adv Anat Pathol*. DOI 10.1097/PAP.0000000000000311, PMC8663524, PMID 34310370. Section "Histologic Features":
   > "Foveolar metaplasia has long been documented in various forms of duodenitis, including peptic injury, while pseudopyloric metaplasia is used as a sign of chronic ileitis. However, recently it was recognized that foveolar metaplasia is not specific to the UGI tract, and both forms of gastric metaplasia may develop in ileal Crohn's disease."

   Their primary source for the ileal claim (ref 81) was not matched in ASTA.
2. **Oliver et al. 2024**, "Single-cell integration reveals metaplasia in inflammatory gut diseases", *Nature*. DOI 10.1038/s41586-024-07571-1, PMC11578898, PMID 39567783. Section "Epithelial metaplasia in gut disease":
   > "In the healthy duodenum, we observed MUC6 + mucous gland neck (MGN) cells and MUC5AC + surface foveolar cells phenotypically resembling cells of the Brunner's glands … Disease cells annotated as MGN or surface foveolar populations were enriched in the ileum of patients with IBD … Owing to the low MUC5AC expression in scRNA-seq … we refer to this distinct population in disease as 'surface foveolar-like'."
3. **Goldenring 2018**, "Pyloric metaplasia, pseudopyloric metaplasia, ulcer-associated cell lineage and spasmolytic polypeptide-expressing metaplasia: reparative lineages in the gastrointestinal mucosa", *J Pathol*. DOI 10.1002/path.5066, PMC6026529, PMID 29508389:
   > "metaplastic glands which recapitulate the structure of mucous-secreting glands of the distal stomach with TFF2/Muc6-expressing mucous cells at the bases and TFF1/Muc5AC-expressing cells towards the lumen … Liber [2] noted the association of pyloric gland metaplasia in the ileum of over half of patients with regional enteritis."
4. **Stancu et al. 2024**, "Adenocarcinoma of the ileum: literature insights on pyloric gland metaplasia", *Rom J Morphol Embryol*. DOI 10.47162/RJME.65.4.05, PMC11924899, PMID 39957020. Section "Discussions":
   > "HGM is thought to be congenital in origin and histologically consists of gastric foveolar epithelium covering deeply situated gastric glands … in contrast, GM (sometimes referred to as acquired HGM) is a rather postnatal attainment and can be further subdivided in a foveolar type and a pyloric gland type."
5. **Ramai et al. 2017**, "Pyloric Gland Metaplasia of the Ileocecal Valve: Clinicopathologic Correlates of Inflammatory Bowel Disease", *Cureus*. DOI 10.7759/cureus.1817, PMC5752219, PMID 29312838:
   > "Pyloric metaplasia is typically observed at the site of the terminal ileum. This feature is seen in 2-27% of ileal biopsies in patients with chronically active Crohn's disease or patients with ileal pouch-anal anastomoses"

   This is pyloric-gland type, the MUC6+ gland base, not the foveolar surface. It is relevant to the Brunners Gland Cells label.

So yes, there is support for foveolar-type cells in the ileum, but only as metaplasia in disease (mainly Crohn's) or as heterotopia. Native foveolar cells are gastric.

For the large bowel, the only reports found were case reports of gastric heterotopia, for example **Ko et al. 2013**, "Colonic Adenocarcinoma Arising from Gastric Heterotopia: A Case Study", *Korean J Pathol*. DOI 10.4132/KoreanJPathol.2013.47.3.289, PMC3701827, PMID 23837024:
> "the cystically dilated glands and adenocarcinoma were CK7+/CK20-/ CDX2-/MUC5AC+/MUC2-whereas the adjacent colonic mucosa was CK7-/CK20+/CDX2+/MUC5AC-/MUC2+"

No paper was found describing foveolar cells in normal caecum.

### This dataset: where the 119 cells come from

From the h5ad obs (`tissue`, `disease`, `donor_id`, `dataset_id`):

| tissue | disease | donor | study | cells |
|---|---|---|---|---|
| caecum | normal | A38_432C (60-69, healthy, postmortem) | Elmentaite2020 | 115 |
| ileum | Crohn disease | 148519 | Kong2023_v3 | 3 |
| ascending colon | adenocarcinoma | D3_54M_Wang2020 | Wang2020 | 1 |

- **97% of this label comes from one healthy adult caecum.** That contradicts the CAP rationale ("found in disease-adjacent tissue of the ileum"). Only 3 cells come from Crohn's ileum, the setting the literature supports.
- **The literature found does not explain foveolar cells in a healthy caecum.** Possible explanations include a gastric-heterotopia focus, a sample-labelling problem, or cells that are not truly foveolar. This needs an annotation check (step 3) before any mapping or literature claim leaves this repo. That check could cover the donor's other labels and samples, and MUC5AC, TFF1 and gastric genes (e.g. GKN1, GKN2) in these 115 cells.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:0002179 *foveolar cell of stomach*
- **Parents:** CL:0000075 *columnar/cuboidal epithelial cell*; CL:0002180 *mucous cell of stomach*
- **Against CAP:** No new term in this release. The CAP term is kept for now, but it is in doubt (see the update section above). The term is stomach-specific, while 115 of the 119 cells come from caecum.
- **Definition:** "A simple columnar cell that populates the entire luminal surface including the gastric pits. This cell types secrete mucus to form a thick protective, lubricant layer over the gastric wall."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** TFF1, MUC5AC
- **indirect:** AGR2
- **contradicts:** TFF2

## Gaps

- Oliver et al. 2024 Extended Data Fig. 6 and Supplementary Note 5 hold the marker plots for the foveolar-like cells; ASTA does not index figures, so they were not checked.
- The primary sources behind the TFF2 surface-mRNA claim (Hu 2003 ref 2) and the UACL TFF1/TFF2 placement (Goldenring 2018 refs 13-16) were not looked up.
- No human paper was found placing AGR2 in or out of gastric foveolar cells.
- Detection of MUC6, CEACAM7, DUOX2 and LCN2 in this label has not been measured.
- The label has 119 cells and the CAP rationale calls it lower quality; DE ranks may be unstable.
