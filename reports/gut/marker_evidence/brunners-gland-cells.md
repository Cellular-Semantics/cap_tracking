# Brunners Gland Cells: marker evidence

**Status:** complete

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Brunners Gland Cells", CAP label 951580, 247 cells
- **CAP term:** CL:1001589 *duodenum secretory cell*
- **Best term in CL v2026-11-13:** CL:1001589 *duodenum secretory cell*. See [below](#best-term-in-cl-v2026-11-13).
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | MUC6, PGC, TFF2 |
| marker genes | MUC6, PGC, TFF2, HDAC9, AQP5 |
| negative markers | none |
| synonyms | duodenal gland cell, Brunners gland cell, duodenal bicarbonate secretory cell, duodenal enterocyte |
| rationale | "Duodenal Brunner's gland cells. MUC6, PGC, TFF2 and AQP5 mark them. The Brunners gland cells here are disease-adjacent metaplastic INFLARE cells in the ileum, and have a clear Brunners gland expression set." |
| rationale DOIs | none |

The synonym "duodenal enterocyte" does not fit a gland secretory cell. The rationale says these cells sit in the ileum, not the duodenum.

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Secretory Epithelial › Brunners Gland Cells |
| `hgca_celltype_v0` | Secretory Brunners Gland Cells |
| Markers | MUC6, PGC, TFF2, HDAC9, AQP5 |
| Negative markers | none given |
| CL term | CL:1001589 duodenum secretory cell |
| comment | none |

The parent "Secretory Epithelial" row maps to CL:1100001 *secretory epithelial cell* and lists no markers. On the top "Epithelial" row, JRT notes that "The SI data here is largely is derived from the ileum and differentiated subtypes are functionally different to the duodenum/jejunum."

The CAP markers match this table exactly. The table cites no papers for them.

## HGCA preprint text

The preprint's main text never mentions Brunner's gland cells or any of the five markers.

## Literature (ASTA)

The key single-cell source is **Oliver et al. 2024**, "Single-cell integration reveals metaplasia in inflammatory gut diseases", *Nature*. DOI 10.1038/s41586-024-07571-1, PMC11578898, PMID 39567783. It names the healthy Brunner's gland-like cells "MGN" (mucous gland neck) cells and the metaplastic MUC6+ cells in disease "INFLAREs". The CAP rationale uses the same INFLARE term. Section "Epithelial metaplasia in gut disease":

> "In the healthy duodenum, we observed MUC6 + mucous gland neck (MGN) cells and MUC5AC + surface foveolar cells phenotypically resembling cells of the Brunner's glands … Disease cells annotated as MGN or surface foveolar populations were enriched in the ileum of patients with IBD … Marker genes of the MGN-like population included MUC6, PGC, AQP5 and BPIFB1 (Fig. 3b)."

The same section adds: "MUC6 + or MUC5AC + cells were not found in the healthy ileum". The full marker plot is in Fig. 3b; ASTA does not index figure legends.

### MUC6: direct support (human)

1. **Oliver et al. 2024** (above). Section "Epithelial metaplasia in gut disease":
   > "We located INFLAREs (MUC6 + AQP5 + BPIFB1 + ) at the crypt base and surface foveolar cells (MUC5AC + ) at the crypt top of metaplastic glands in Crohn's disease mucosa … In untreated patients with coeliac disease, MUC6 + INFLARE metaplastic glands were distinguished from healthy MUC6 + Brunner's gland cells by their mucosal localization"
2. **Hoshimoto et al. 2023**, "Relationship Between Immunophenotypes, Genetic Profiles, and Clinicopathologic Characteristics in Small Bowel Adenocarcinoma", *Am J Surg Pathol*. DOI 10.1097/PAS.0000000000002161, PMC10786444, PMID 38062562. Discussion:
   > "MUC6 is negative in normal small bowel epithelium but positive in Brunner's gland cells"
3. **Kamei et al. 2013**, "A Case of Adenocarcinoma of the Duodenum Arising from Brunner's Gland", *Case Rep Gastroenterol*. DOI 10.1159/000355881, PMC3884207, PMID 24403881. Discussion:
   > "The MUC6 gene is thought to produce the class III mucin, which is specific for Brunner's glands, pyloric glands and mucus neck cells of the stomach."

MUC6 is shared with stomach pyloric glands and mucous neck cells, so it marks a gland type rather than the duodenum alone.

### PGC: direct support (human)

1. **Oliver et al. 2024** lists PGC among the MGN-like markers (quote above). Its Discussion adds:
   > "another study of Crohn's disease and ulcerative colitis identified INFLAREs as MUC6 + PGC + DUOX2 + enterocytes, enriched in the inflamed Crohn's disease ileum"

   ASTA did not resolve which paper that is (ref 43).
2. **Banks et al. 2019**, "British Society of Gastroenterology guidelines on the diagnosis and management of patients at risk of gastric adenocarcinoma", *Gut*. DOI 10.1136/gutjnl-2018-318126, PMC6709778, PMID 31278206. Section "CAG, dysplasia and gastric adenocarcinoma":
   > "pepsinogen II (PGII) is also secreted by pyloric and duodenal Brunner's glands."
3. **Ning et al. 2005**, "Dynamic expression of pepsinogen C in gastric cancer, precancerous lesions and Helicobacter pylori associated gastric diseases", *World J Gastroenterol*. DOI 10.3748/WJG.V11.I17.2545, PMID 15849808. Introduction:
   > "PGC is mainly secreted by chief cells of gastric gland, also by cardiac gland and pyloric gland and Brunner gland."

Pepsinogen II is the protein made by PGC; the papers use both names. Items 2 and 3 are review-style statements with no primary source resolved in ASTA.

### TFF2: direct support (human, mouse), but lower in metaplastic cells

1. **Heuer et al. 2019**, "Different Forms of TFF2, A Lectin of the Human Gastric Mucus Barrier: In Vitro Binding Studies", *Int J Mol Sci*. DOI 10.3390/ijms20235871, PMC6928932, PMID 31771101. Introduction:
   > "The major expression sites in humans are the gastric mucous neck and antral gland cells and duodenal Brunner's glands, where it is co-secreted with the mucin MUC6 [5][6][7]. … Pathologically, TFF2 is expressed by the ulcer-associated cell lineage, e.g., in the ileum of patients with Crohn's disease [10]."

   Ref 10 is **Ahnen et al. 1994**, "The ulceration‐associated cell lineage (UACL) reiterates the Brunner's gland differentiation programme but acquires the proliferative organization of the gastric gland", *J Pathol*. DOI 10.1002/path.1711730406, PMID 7965391. ASTA holds no text or abstract for it.
2. **Znalesniak et al. 2023**, "The Forms of the Lectin Tff2 Differ in the Murine Stomach and Pancreas: Indications for Different Molecular Functions", *Int J Mol Sci*. DOI 10.3390/ijms24087059, PMC10138697, PMID 37108221. Mouse. Section "Tff2 Forms in the Duodenum":
   > "Expression of Tff2, Muc6, and A4gnt is known to occur in the Brunner glands, which are localized in the proximal duodenum only"
3. **Oliver et al. 2024**, section "Dual role of INFLAREs in disease":
   > "healthy MGN cells in the stomach and duodenum expressed mostly TFF2 (Extended Data Fig. 9a,b). INFLAREs had significantly decreased TFF2 expression"

   This fits our data: TFF2 is detected in fewer of these cells (29%) than in Foveolar Cells (48%).

### HDAC9: none found

Two searches found no paper linking HDAC9 to Brunner's glands, pyloric metaplasia or MGN cells. It may sit in the Oliver et al. 2024 marker figure or supplementary tables, which ASTA does not index.

### AQP5: direct support (human single-cell; rat histology)

1. **Oliver et al. 2024** lists AQP5 among the MGN-like markers and validates "INFLAREs (MUC6 + AQP5 + BPIFB1 + )" by smFISH (quotes above). Its Discussion also cites a paediatric Crohn's study that found "MUC6 + TFF2 + and BPIFB1 + AQP5 + populations, albeit annotated as goblet cells". ASTA did not resolve that reference.
2. **Matsuzaki et al. 2003**, "Immunolocalization of the water channel, aquaporin-5 (AQP5), in the rat digestive system", *Arch Histol Cytol*. DOI 10.1679/AOHC.66.307, PMID 14692686. Rat. Abstract:
   > "In the duodenum, AQP5 was restricted to duodenal glands, where it was localized to the apical membrane. AQP5 was not detected in the intestinal glands or cells in the villi."
3. **Calamita & Delporte 2023**, "Insights into the Function of Aquaporins in Gastrointestinal Fluid Absorption and Secretion in Health and Disease", *Cells*. DOI 10.3390/cells12172170, PMC10486417, PMID 37681902. A review. Section "Role of AQPs in Fluid Secretion of Duodenal Brunner's Gland and Intestinal Goblet Cells":
   > "In Brunner's gland cells, the expression of AQP5 has been detected at the apical, lateral and secretory granule membranes [120]"

   Ref 120 is "Expression and localization of AQP5 in the stomach and duodenum of the rat", *Biochim Biophys Acta* 2002, DOI 10.1016/S0167-4889(01)00172-0, PMID 11853885 (not read).

## This dataset: DE and expression

- DE is vs-rest, from CAP's on-demand DE for this label, ranked by logFC. No score ranks were returned.
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| MUC6 | 3 | not given | 17.0 | 1/27 | Foveolar Cells 3% |
| PGC | 1 | not given | 22.7 | 1/27 | BEST4 Enterocytes 2% |
| TFF2 | 82 | not given | 28.7 | 2/27 | Foveolar Cells 48% |
| HDAC9 | not ranked | not given | 9.7 | 4/27 | Crypt Top Colonocytes 30%; EEC Enterochromaffin (EC) 23%; Foveolar Cells 11% |
| AQP5 | 6 | not given | 17.0 | 1/27 | Foveolar Cells 8% |

## Summary

| marker | authors' table | literature | DE | expression | verdict |
|---|---|---|---|---|---|
| MUC6 | listed | direct, human: Oliver 2024; Hoshimoto 2023; Kamei 2013 | rank 3 (logFC) | 17%, 1st; next Foveolar 3% | supported; specific in this dataset; also marks stomach pyloric glands |
| PGC | listed | direct, human: Oliver 2024; Banks 2019; Ning 2005 | rank 1 (logFC) | 23%, 1st; next 2% | supported; the most specific marker here |
| TFF2 | listed | direct, human and mouse: Heuer 2019; Znalesniak 2023; lower in INFLAREs (Oliver 2024) | rank 82 (logFC) | 29%, 2nd; Foveolar 48% | supported for Brunner's glands; not specific vs Foveolar Cells |
| HDAC9 | listed | none found | not ranked | 10%, 4th; Crypt Top Colonocytes 30% | unsupported; weak, not specific; consider dropping |
| AQP5 | listed | direct: Oliver 2024 (human, single-cell); Matsuzaki 2003 (rat) | rank 6 (logFC) | 17%, 1st; next Foveolar 8% | supported; specific in this dataset |

- MUC6, PGC and AQP5 are the best markers here. All three rank first by detection and are named together by Oliver et al. 2024 for MGN-like cells and INFLAREs.
- Detection is low overall (17-29% for the top markers). The label has only 247 cells.
- The CAP rationale says these are metaplastic INFLARE cells in the ileum, not true duodenal Brunner's gland cells. Oliver et al. 2024 report that MUC6+ cells are absent from healthy ileum, and that INFLAREs differ from healthy duodenal MGN cells (less TFF2, more inflammatory and MHC class II genes). The CAP term CL:1001589 *duodenum secretory cell* names the duodenum. If these cells come from ileum, that term may not fit. This needs an annotation check (step 3: tissue and disease in obs) and then a mapping check (step 2) before any change.
- The CAP synonym "duodenal enterocyte" does not describe a gland secretory cell. It could be removed.
- Oliver et al. 2024 also name BPIFB1 as an INFLARE marker. It is not on CAP and has not been checked here.

## Update 2026-11-17: where these cells come from

From the h5ad obs, the 247 cells are mostly not from ileum, despite the CAP rationale:

| tissue | disease | donor / study | cells |
|---|---|---|---|
| colon | colorectal cancer | SC024 (tumour-adjacent, 30-39) / Lee2020 | 132 |
| duodenum | normal | A34_417C / Elmentaite2020 (52); HT-188 / Yu2021 (9); Burclaff2022_donor1 (2) | 63 |
| caecum | normal | A38_432C / Elmentaite2020 | 47 |
| ileum | Crohn disease, other or normal | 5 donors, 1 cell each | 5 |

- **Only the 63 duodenal cells match the CL term.** CL:1001589 is *duodenum secretory cell*, unchanged in CL v2026-11-13.
- **One donor dominates.** 132 cells (53%) come from one tumour-adjacent colon sample, where they make up 132 of that donor's 155 epithelial cells, in a single leiden subcluster (24_4).
- **The caecum donor is shared.** 47 cells come from the same healthy caecum donor (A38) that supplies 115 of the 119 Foveolar Cells.
- **Pyloric-gland (MUC6+) metaplasia** is documented in Crohn's ileum (Ramai et al. 2017, DOI 10.7759/cureus.1817; Goldenring 2018, DOI 10.1002/path.5066). That supports only the 5 ileal cells.

The label needs an annotation check (step 3) before its mapping is reviewed.

## Best term in CL v2026-11-13

Checked 2026-11-17 against `cl-basic.obo` from the CL GitHub release v2026-11-13. Labels, definitions, parents and obsolete status were then confirmed in OLS4 the same day, after OLS4 loaded this release. The annotation is taken at face value (mapping check, step 2).

- **Term:** CL:1001589 *duodenum secretory cell*
- **Parents:** CL:1001598 *small intestine secretory cell*
- **Against CAP:** No new term in this release. The CAP term is kept for now, but it is in doubt (see the update section above). The term names the duodenum, while most of the 247 cells come from colon and caecum.
- **Definition:** "Glandular cell of duodenal epithelium. Example: Enterocytes, Goblet cells, enteroendocrine cells; Paneth cells; M cells; Brunner's gland cell."
- **Genes named in the definition:** none.

Markers from this report, grouped by literature support. Detection and DE for each are in the Summary above.

- **direct:** MUC6, PGC, TFF2, AQP5
- **none found:** HDAC9

## Gaps

- The tissue and disease make-up of the 247 cells (ileum vs duodenum; IBD vs healthy) has not been checked in obs.
- HDAC9 may be in Oliver et al. 2024 figures or supplementary tables; these were not checked.
- Ahnen et al. 1994 and the rat AQP5 paper (2002) have not been read; ASTA holds no text for them.
- The two single-cell studies cited by Oliver et al. 2024 for PGC and AQP5 in Crohn's disease were not resolved in ASTA.
- BPIFB1 detection in this label has not been measured.
