# HGCA v1 Epithelial: annotation issues for the authors

**Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070,
dataset 3546 (CAP project version 5.0).
https://celltype.info/project/1070/dataset/3546

**Sources checked on 2026-11-12:**

- CAP's CAS JSON export for the dataset
  (`public-anndata-project_766_5_PXTRMJjZIvYXmSNpGtPGf_3546.json`).
- The obs table of the public h5ad CAP links
  (`public-anndata-project_766_5_PXTRMJjZIvYXmSNpGtPGf_3546.h5ad`, 269,927 cells).

For the `hgca_celltype_v1` fields, the two sources match exactly: same labels,
same cell counts, same terms, markers and rationale. So the issues in Part 1 are
in the source data, not in CAP's export.

This note only points out where the annotation contradicts itself. We have not
re-checked expression, and none of it is a judgement on the biology.

## Summary

| # | Where | Label / column | Issue |
|---|---|---|---|
| 1 | `hgca_celltype_v1` | Transiently Amplifying Cells (TA) | Term, markers and rationale copied from Paneth Cells |
| 2 | `hgca_celltype_v1` | Goblet Cells / Mature Goblet Cells | Identical markers and rationale |
| 3 | `hgca_celltype_v1` | Neutrophils | Canonical markers share no genes with the marker list |
| 4 | `hgca_celltype_v1` | EEC S, EEC N, EEC EC, EEC Progenitors | Canonical markers missing from the marker list |
| 5 | `hgca_celltype_v1` | Mid Villus Enterocytes | Rationale says "crypt" |
| 6 | `hgca_celltype_v1` | Brunners Gland Cells | Duodenal term, but the rationale places the cells in the ileum |
| 7 | `hgca_celltype_v1` | Several colonocyte/enterocyte labels | Rationale names genes that are in neither marker list |
| 8 | `hgca_celltype_v1` | Tuft Cells, Microfold Cells | Marker symbols not found in the dataset (old symbol / alias) |
| 9 | `hgca_celltype_v1` | Enteroendocrine Cells (EEC) | Marker entries worth a second look |
| 10 | h5ad obs only | `closest_GCA_celltype` → `cell_type` | 56,974 LGR5+ stem cells mapped to "M cell of gut" |

## Part 1: curated labels (`hgca_celltype_v1`, shown on CAP)

### 1. TA cells carry the Paneth cell annotation

Label "Transiently Amplifying Cells (TA)" (CAP label 951555, 18,299 cells) has the
same values as "Paneth Cells" (label 951578, 468 cells) in every field:

| field | value on the TA label |
|---|---|
| full name / ontology term | paneth cell, CL:0000510 |
| canonical markers | DEFA5, LYZ, PLA2G2A |
| marker genes | DEFA5, DEFA6, LYZ, PRSS2, ITLN2, REG3A, PLA2G2A |
| rationale | "Paneth cells are found mostly in small intestine and are identified here with defensins DEFA\* alongside high PLA2G2A. These are even rarer than tuft cells" |

The rationale itself describes a rare cell type, but this is the fifth-largest
label in the dataset. The `synonyms` field is also "unknown". It looks like the
Paneth entry was copied into the TA row.

Suggested term: CL:4047017 *transit amplifying cell of gut*. Its definition
covers rapidly dividing cells in the crypt wall above the stem cells. CL also has
site-specific children for colon (CL:0009011) and small intestine (CL:0009012).
TA markers and a rationale would need to be supplied.

### 2. Goblet Cells and Mature Goblet Cells are the same

"Goblet Cells" (951558, 20,309 cells) and "Mature Goblet Cells" (951562,
17,419 cells) have identical canonical markers (MUC2, TFF3, SPINK4), identical
marker genes (CLCA1, TFF3, MUC2, SPINK4, REG4, ITLN1, FXYD3) and the same
rationale, word for word. Both map to CL:0000160 *goblet cell*. Nothing in the
annotation says how the two populations differ.

### 3. Neutrophils: two unrelated marker sets

"Neutrophils" (951582, 251 cells):

- canonical markers: PROK2, IFIT2, CCL3L1
- marker genes: G0S2, CXCR2, S100A8, S100A9
- rationale: "Neutrophils by G0S2, CXCR2, S100A8 and S100A9 ..."

The canonical markers share no genes with the marker list or the rationale. One
of the two fields may have come from another label.

### 4. Canonical markers missing from the marker list

In most labels the canonical markers are a subset of the marker genes. These are
not:

| label | canonical markers not in marker genes | marker genes |
|---|---|---|
| EEC S (951579) | GIPR, SLC5A1 | SCT |
| EEC N (951575) | CHGA, PCSK1 | NTS |
| EEC Enterochromaffin (EC) (951573) | TAC1 | CHGA, TPH1, GULP1, IGFBP3 |
| EEC Progenitors (951568) | DLL1 | NEUROG3 |

For EEC S in particular, could you confirm that GIPR and SLC5A1 are meant as
S-cell markers? The rationale says only "SCT alone is enough to identify".

### 5. Mid Villus Enterocytes rationale says "crypt"

"Mid Villus Enterocytes" (951574, 30,619 cells): "Enterocytes partway up the
crypt ... They are placed clearly in the middle of the enterocyte maturation
trajectory." The label says villus. The wording mirrors the Mid Crypt
Colonocytes rationale ("Colonocytes partway up the crypt ... placed clearly in
the middle of the colonocyte maturation trajectory"), so it may have been
adapted from it.

### 6. Brunners Gland Cells: duodenal term, ileal cells

"Brunners Gland Cells" (951580, 247 cells) map to CL:1001589 *duodenum secretory
cell*. The rationale starts "Duodenal Brunner's gland cells" but goes on: "The
Brunners gland cells here are disease-adjacent metaplastic INFLARE cells in the
ileum". If these are ileal metaplastic cells with a Brunner's-gland-like profile,
a duodenum-specific term may not fit. Could you clarify which you intend?

### 7. Rationale genes not in either marker list

These rationales name genes that are in neither `canonical_marker_genes` nor
`marker_gene_evidence`. Some are probably meant as supporting context. Others
(such as AQP8, which some rationales cite as present and others as absent)
might belong in a marker or negative-marker field.

| label | genes named in the rationale only |
|---|---|
| Villus Tip Enterocytes (951572) | MTTP, ACE2 |
| Lower Villus Enterocytes (951577) | PTGR1 |
| Lower Crypt Colonocytes (951556) | LGALS4, CA2, FABP1, SLC26A2; AQP8 cited as absent |
| Colonocyte Progenitors (951557) | AQP8 cited as absent |
| Mid Crypt Colonocytes (951560) | CA2, PIGR, MUC1, MUC4 |
| Enterocyte Progenitors (951563) | PCNA, HELLS |

No label in this labelset uses `negative_marker_genes`.

### 8. Marker symbols not found in the dataset

Two marker symbols do not match any gene in the dataset's gene list. Tools
that look markers up by symbol (including CAP's own expression and DE views)
therefore find nothing for them. Both have a current HGNC symbol that is in
the dataset and behaves as a good marker for the label:

| label | field | symbol used | HGNC status | current symbol | % of label's cells detected (current symbol) | rank among 28 labels |
|---|---|---|---|---|---|---|
| Tuft Cells (951564) | canonical markers | LRMP | previous symbol | IRAG2 | 97.9% (next: Tuft Progenitors 89.5%) | 1st |
| Microfold Cells (M Cells) (951571) | marker genes | RANK | alias | TNFRSF11A | 88.7% (next: Enterocyte Progenitors 54%) | 1st |

For Tuft Cells, IRAG2 is already in the marker list, so LRMP and IRAG2 are the
same gene listed twice under two names. The rationale ("LRMP is a more
distinct marker") also uses the old symbol.

Suggested fix: replace LRMP with IRAG2 in the canonical markers (and drop the
duplicate), and replace RANK with TNFRSF11A.

### 9. Marker entries worth a second look

- **Enteroendocrine Cells (EEC)** (951570): the marker list includes CA2,
  SLC26A2 and SLC4A4, alongside the EEC genes CHGA, CHGB, NEUROD1, PCSK1N, CPE
  and SCG5. CA2 and SLC26A2 are cited in this labelset as colonocyte genes
  (Lower Crypt Colonocytes rationale). Are they intended here?

## Part 2: h5ad-only columns (not shown on CAP)

### 10. LGR5+ stem cells mapped to "M cell of gut"

These columns are in the h5ad obs. CAP marks them "unused" and does not show
them. They are still what anyone downloading the h5ad sees in the standard
`cell_type` column.

Every cell with `closest_GCA_celltype` = "Epithelial Stem Cells (LGR5+)"
(56,974 cells, 21% of the dataset) has its Cell Ontology term set to
**CL:0000682 "M cell of gut"**. M (microfold) cells are a rare absorptive cell
type that samples antigen. They are not LGR5+ crypt stem cells. The expected
term is **CL:0002250 "intestinal crypt stem cell"**, which is the term the
curated "Intestinal Stem Cells (ISC)" label already uses.

All four of these columns carry the same wrong value for these cells:

| column | value |
|---|---|
| `closest_GCA_celltype` / `cell_type_atlas_mapped` | Epithelial Stem Cells (LGR5+) |
| `author_cell_type_ontology_term_id` | CL:0000682 |
| `cell_type_ontology_term_id` | CL:0000682 |
| `cell_type` | M cell of gut |

`author_cell_type_ontology_term_id` already has the wrong id, so the error
probably comes from the label-to-term lookup, not from a later step.

The other eight `closest_GCA_celltype` values map to sensible terms:

| closest_GCA_celltype | cell_type | cells |
|---|---|---|
| Enterocytes | enterocyte (CL:0000584) | 108,208 |
| Colonocytes | colonocyte (CL:1000347) | 39,141 |
| Secretory Goblet cells Mature | intestine goblet cell (CL:0019031) | 26,413 |
| Secretory Goblet Cells | intestine goblet cell (CL:0019031) | 19,974 |
| Transiently Amplifying Cells (TA) | transit amplifying cell of gut (CL:4047017) | 12,543 |
| Secretory Tuft Cells | intestinal tuft cell (CL:0019032) | 3,300 |
| Enteroendocrine Cells (EEC) | enteroendocrine cell (CL:0000164) | 2,811 |
| Secretory Paneth Cells | paneth cell (CL:0000510) | 563 |

In the curated `hgca_celltype_v1` labels, these 56,974 cells are mostly
Intestinal Stem Cells (ISC), TA cells, Enterocyte Progenitors and Lower Villus
Enterocytes. The 230 cells curated as Microfold Cells (M Cells) are also mostly
in this group (219 of them).

**Suggested fix:** map "Epithelial Stem Cells (LGR5+)" to CL:0002250
*intestinal crypt stem cell* in `author_cell_type_ontology_term_id`, then
regenerate `cell_type_ontology_term_id` and `cell_type`.

## Terms checked

All CL terms suggested in this note were checked in OLS on 2026-11-12: they
exist and are not obsolete. CL:0000682 *M cell of gut*, CL:0002250 *intestinal
crypt stem cell*, CL:4047017 *transit amplifying cell of gut*, CL:0009011
*transit amplifying cell of colon*, CL:0009012 *transit amplifying cell of small
intestine*.

## Gene symbols and expression checked

Symbols in item 8 were checked against HGNC on 2026-11-12
(`rest.genenames.org/fetch/prev_symbol/LRMP` returns IRAG2;
`rest.genenames.org/fetch/alias_symbol/RANK` returns TNFRSF11A). Detection
figures come from CAP's per-gene expression for this dataset (% of cells in the
label with any detection).

## Not checked

- Expression: apart from item 8, none of the issues above has been checked
  against the expression matrix.
- The other HGCA v1 datasets in project 1070 (All Cells 3548, Lymphoid,
  Myeloid, Stroma) may share the same lookup and the same issues.
- Whether this file is published on CELLxGENE.

## How to reproduce

```python
import pandas as pd
obs = pd.read_parquet("obs.parquet")  # or anndata.read_h5ad(..., backed="r").obs
P = "hgca_celltype_v1--"

# Part 1: one row per curated label
obs.groupby("hgca_celltype_v1", observed=True)[
    [P + "cell_ontology_term_id", P + "canonical_marker_genes",
     P + "marker_gene_evidence", P + "rationale"]
].first()

# Part 2: label-to-term mapping in the h5ad-only columns
obs.groupby(["closest_GCA_celltype", "cell_type", "cell_type_ontology_term_id"],
            observed=True).size()
```
