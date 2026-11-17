# CL term check (OLS4)

> **Superseded in part.** This check used OLS4 while it still held CL v2026-06-08. OLS4 loaded v2026-11-13 later the same day, which renames CL:0000584, CL:1000347, CL:4047018, CL:4047019, CL:1000334 and CL:0019032 and adds new gut terms. For current names and best terms see [`cl_release_v2026-11-13.md`](cl_release_v2026-11-13.md).

Checked 2026-11-17 against OLS4 (`mcp__ols4__fetch`, `getAncestors`, `searchClasses`). This covers every CL id that appears in the marker-evidence reports for HGCA v1 Epithelial (CAP dataset 3546).

This is a mapping check (step 2): each annotation is taken at face value.

## All ids exist and are current

All 29 ids exist in CL and none is obsolete. Every report uses each id with its correct OLS label. CL:0000682, CL:0002250 and CL:4047017 were fetched earlier in the same session; the rest were fetched on 2026-11-17.

| id | OLS label | used in |
|---|---|---|
| CL:0000094 | granulocyte | Neutrophils (parent row) |
| CL:0000160 | goblet cell | Goblet, Mature Goblet |
| CL:0000164 | enteroendocrine cell | broad EEC, EEC S (fallback), EEC EC, EEC Progenitors |
| CL:0000510 | paneth cell | Paneth, TA (copy error) |
| CL:0000577 | type EC enteroendocrine cell | EEC Enterochromaffin |
| CL:0000584 | enterocyte | Villus Tip, Mid Villus, Enterocyte Progenitors |
| CL:0000682 | M cell of gut | Microfold Cells |
| CL:0000763 | myeloid cell | Neutrophils (parent row) |
| CL:0000775 | neutrophil | Neutrophils |
| CL:0002179 | foveolar cell of stomach | Foveolar Cells |
| CL:0002204 | tuft cell | Tuft Cells, Tuft Progenitors |
| CL:0002250 | intestinal crypt stem cell | ISC |
| CL:0002251 | epithelial cell of alimentary canal | Foveolar (parent row) |
| CL:0002279 | type L enteroendocrine cell | EEC L |
| CL:0002280 | type N enteroendocrine cell | EEC N |
| CL:0002281 | type S enteroendocrine cell | EEC S |
| CL:0019031 | intestine goblet cell | Goblet, Mature Goblet (authors' term) |
| CL:0019032 | intestinal tuft cell | Tuft Cells, Tuft Progenitors (authors' term) |
| CL:1000347 | colonocyte | Crypt Top, Mid Crypt, Colonocyte Progenitors |
| CL:1001589 | duodenum secretory cell | Brunners Gland Cells |
| CL:1100001 | secretory epithelial cell | Secretory Progenitors; parent rows elsewhere |
| CL:4030026 | BEST4+ enterocyte | BEST4 Enterocytes |
| CL:4047017 | transit amplifying cell of gut | TA (authors' term) |
| CL:4047018 | early colonocyte | Lower Crypt Colonocytes, Colonocyte Progenitors |
| CL:4047019 | early enterocyte | Lower Villus, Enterocyte Progenitors; authors' fill-in for Secretory Progenitors |
| CL:4047051 | small intestine BEST4+ enterocyte | BEST4 Enterocytes (authors' term) |
| CL:4047052 | BEST4+ colonocyte | BEST4 Colonocytes |
| CL:4052006 | intestinal enteroendocrine progenitor | EEC Progenitors |
| CL:4052011 | follicle associated enterocyte | Microfold Cells (parent row) |

## Where CAP and the authors' table differ

| label | CAP term | authors' term | relation in CL | reading |
|---|---|---|---|---|
| Goblet Cells, Mature Goblet Cells | CL:0000160 goblet cell | CL:0019031 intestine goblet cell | CL:0019031 is a subclass of CL:0000160 | The authors' term is the more specific correct term. |
| Tuft Cells | CL:0002204 tuft cell | CL:0019032 intestinal tuft cell | CL:0019032 is a subclass of CL:0002204 ("A tuft cell that is part of the intestinal epithelium") | The authors' term is the more specific correct term. |
| BEST4 Enterocytes | CL:4030026 BEST4+ enterocyte | CL:4047051 small intestine BEST4+ enterocyte | CL:4047051 is a subclass of CL:4030026 | The authors' term is the more specific correct term. BEST4 Colonocytes already uses the sibling term CL:4047052. |
| Secretory Progenitors | CL:1100001 secretory epithelial cell | names CL:1100001 "secretory progenitor cell"; fill-in CL:4047019 | CL:1100001's OLS label is "secretory epithelial cell". CL:4047019 is **early enterocyte**, an absorptive cell | The authors' fill-in is wrong for a secretory label. Two OLS searches ("intestinal secretory progenitor cell", "secretory progenitor") found no intestinal secretory progenitor term. This is a new-term case: tracker row 071 and `reports/gut/cl_term_requests/071_gut_secretory-progenitors_ntr.md` already cover it. |
| TA cells | CL:0000510 paneth cell (copy error) | CL:4047017 transit amplifying cell of gut | different branches | Use CL:4047017. Colon and small-intestine children exist: CL:0009011, CL:0009012. |

## Terms whose site does not fit the cells

These terms are valid, but they name a site the cells may not come from. Step 3 needs to check the cells' tissue in obs before any change.

| label | CAP term | issue |
|---|---|---|
| Foveolar Cells | CL:0002179 foveolar cell of stomach | The definition is gastric ("populates the entire luminal surface including the gastric pits"). The CAP rationale places these cells in disease-adjacent ileum, as metaplasia. |
| Brunners Gland Cells | CL:1001589 duodenum secretory cell | The term is duodenal ("Glandular cell of duodenal epithelium"). The CAP rationale says these are metaplastic cells in the ileum. |
| EEC S | CL:0002281 type S enteroendocrine cell | The term is fine if the label is real. The report suggests CL:0000164 as a fallback if step 3 finds no distinct S-cell population. |

## Suggested mapping changes (step 2, annotation assumed)

1. **Goblet Cells and Mature Goblet Cells:** change CL:0000160 to CL:0019031 *intestine goblet cell*.
2. **Tuft Cells:** change CL:0002204 to CL:0019032 *intestinal tuft cell*. Tuft Progenitors could follow, but there is no tuft progenitor term.
3. **BEST4 Enterocytes:** change CL:4030026 to CL:4047051 *small intestine BEST4+ enterocyte*.
4. **TA cells:** change CL:0000510 to CL:4047017 *transit amplifying cell of gut*. This fixes the copy error; the markers and rationale must be fixed as well.
5. **Secretory Progenitors:** keep CL:1100001 until a new term exists (NTR 071). Do not use CL:4047019.
