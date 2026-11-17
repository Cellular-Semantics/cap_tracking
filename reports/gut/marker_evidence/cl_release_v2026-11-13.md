# HGCA v1 Epithelial labels against CL release v2026-11-13

- **Release checked:** CL GitHub release v2026-11-13 (published 2026-11-16), file `cl-basic.obo`. OLS4 loaded this release on 2026-11-17. Every CL id in the marker-evidence reports (64) was then checked there: labels, definitions and direct parents match the release file, and none is obsolete.
- **Compared with:** v2026-06-08, the previous release.
- **Checked:** 2026-11-17.
- **Method:** a mapping check (step 2). Each annotation is taken at face value.

The release adds 360 CL terms; 14 are for gut epithelium. It also **renames six existing ids** to narrower meanings, and five terms became obsolete; none of those five is used in this dataset.

## Renamed existing ids

The id stays the same and the meaning narrows. Any CAP mapping using one of these ids now carries the new meaning.

| id | old name (v2026-06-08) | new name (v2026-11-13) | new parent(s) |
|---|---|---|---|
| CL:0000584 | enterocyte | **mature enterocyte** | CL:0019033 enterocyte (new); brush border epithelial cell; intestinal epithelial cell |
| CL:1000347 | colonocyte | **crypt top colonocyte** | CL:0000584 mature enterocyte; CL:0019036 colonocyte (new) |
| CL:4047018 | early colonocyte | **lower crypt colonocyte** | CL:0019034 immature enterocyte; CL:0019036 colonocyte |
| CL:4047019 | early enterocyte | **lower villus enterocyte** | CL:0019034 immature enterocyte; enterocyte of epithelium of intestinal villus |
| CL:1000334 | enterocyte of epithelium of small intestine | **villus tip enterocyte** | mature enterocyte; epithelial cell of small intestine; enterocyte of epithelium of intestinal villus |
| CL:0019032 | intestinal tuft cell | **mature intestinal tuft cell** | CL:0019046 intestinal tuft cell (new) |

CL:1000334's definition was not updated with its new name. It still reads "An enterocyte that is part of the epithelium of small intestine."

## New gut epithelial terms

| id | name | parent(s) |
|---|---|---|
| CL:0019033 | enterocyte | gut absorptive cell |
| CL:0019034 | immature enterocyte | enterocyte |
| CL:0019035 | small intestine enterocyte | enterocyte |
| CL:0019036 | colonocyte | enterocyte of epithelium of large intestine; colon epithelial cell |
| CL:0019037 | enterocyte progenitor cell | gut absorptive cell; gut epithelial progenitor cell |
| CL:0019038 | small intestine enterocyte progenitor cell | enterocyte progenitor cell |
| CL:0019039 | colonocyte progenitor cell | enterocyte progenitor cell |
| CL:0019040 | intermediate enterocyte | enterocyte |
| CL:0019041 | mid villus enterocyte | intermediate enterocyte; enterocyte of epithelium of intestinal villus |
| CL:0019042 | mid crypt colonocyte | colonocyte; intermediate enterocyte |
| CL:0019043 | gut epithelial progenitor cell | progenitor cell |
| CL:0019044 | gut secretory progenitor cell | gut epithelial progenitor cell |
| CL:0019046 | intestinal tuft cell | tuft cell; intestinal epithelial cell |
| CL:0019047 | immature intestinal tuft cell | intestinal tuft cell |

The release also adds CL:0020123 *submucosal gut fibroblast*. It is not relevant to the epithelial dataset, but it bears on tracker row 072.

## Every label against the new release

| label | cells | CAP term now | what that id means in v2026-11-13 | best term in v2026-11-13 | action |
|---|---|---|---|---|---|
| Villus Tip Enterocytes | 62,858 | CL:0000584 | mature enterocyte | **CL:1000334** villus tip enterocyte | change |
| Mid Villus Enterocytes | 30,619 | CL:0000584 | mature enterocyte | **CL:0019041** mid villus enterocyte | change |
| Lower Villus Enterocytes | 18,149 | CL:4047019 | lower villus enterocyte | CL:4047019 | none (now exact) |
| Enterocyte Progenitors | 12,589 | CL:4047019 | lower villus enterocyte | **CL:0019038** small intestine enterocyte progenitor cell | change: the current id is now wrong |
| Lower Crypt Colonocytes | 21,199 | CL:4047018 | lower crypt colonocyte | CL:4047018 | none (now exact) |
| Colonocyte Progenitors | 13,609 | CL:4047018 | lower crypt colonocyte | **CL:0019039** colonocyte progenitor cell | change: the current id is now wrong |
| Mid Crypt Colonocytes | 5,431 | CL:1000347 | crypt top colonocyte | **CL:0019042** mid crypt colonocyte | change: the current id is now wrong |
| Crypt Top Colonocytes | 18,075 | CL:1000347 | crypt top colonocyte | CL:1000347 | none (now exact) |
| Secretory Progenitors | 4,875 | CL:1100001 | secretory epithelial cell | **CL:0019044** gut secretory progenitor cell | change |
| Tuft Cells | 2,993 | CL:0002204 | tuft cell | **CL:0019032** mature intestinal tuft cell | change |
| Tuft Progenitors | 686 | CL:0002204 | tuft cell | **CL:0019047** immature intestinal tuft cell | change (see note) |
| Goblet Cells | 20,309 | CL:0000160 | goblet cell | CL:0019031 intestine goblet cell | change (no new maturity terms) |
| Mature Goblet Cells | 17,419 | CL:0000160 | goblet cell | CL:0019031 intestine goblet cell | change (no new maturity terms) |
| BEST4 Enterocytes | 2,691 | CL:4030026 | BEST4+ enterocyte | CL:4047051 small intestine BEST4+ enterocyte | change |
| Transiently Amplifying Cells (TA) | 18,299 | CL:0000510 | paneth cell | CL:4047017 transit amplifying cell of gut | change (copy error) |
| EEC S | 177 | CL:0002281 | type S enteroendocrine cell; **definition rewritten** (see below) | CL:0002281 | none, but see note |
| BEST4 Colonocytes, ISC, Paneth, M cells, EEC Progenitors, EEC EC, EEC L, EEC N, broad EEC, Neutrophils | | unchanged | unchanged (EEC L and N definitions gained one sentence) | unchanged | none from this release |
| Foveolar Cells | 119 | CL:0002179 | foveolar cell of stomach | no new term | see `foveolar-cells.md` |
| Brunners Gland Cells | 247 | CL:1001589 | duodenum secretory cell | no new term | see `brunners-gland-cells.md` |

**Five CAP mappings become wrong once CAP adopts this release, unless they are changed at the same time.**

- **Enterocyte Progenitors:** CL:4047019 now means lower villus enterocyte.
- **Colonocyte Progenitors:** CL:4047018 now means lower crypt colonocyte.
- **Mid Crypt Colonocytes:** CL:1000347 now means crypt top colonocyte.
- **Villus Tip and Mid Villus Enterocytes:** CL:0000584 now means mature enterocyte. That is still true of these cells, but it is no longer the most specific term.

## Tracker NTRs this release appears to answer

| tracker row | label | new term |
|---|---|---|
| 066 | Colonocyte Progenitors | CL:0019039 colonocyte progenitor cell |
| 067 | Crypt Top Colonocytes | CL:1000347, renamed crypt top colonocyte |
| 068 | Mid Crypt Colonocytes | CL:0019042 mid crypt colonocyte |
| 069 | Enterocyte Progenitors | CL:0019038 small intestine enterocyte progenitor cell |
| 070 | Mid Villus Enterocytes | CL:0019041 mid villus enterocyte |
| 071 | Secretory Progenitors | CL:0019044 gut secretory progenitor cell |
| 072 | Submucosal Fibroblasts (S3) | CL:0020123 submucosal gut fibroblast (stroma dataset) |

The tracker has not been changed. Recording these is a curator step (`mark-ntr-filed` / `sync-tickets`).

## Definitions changed on existing ids

Found on 2026-11-17, after the first version of this note, which wrongly said these were unchanged.

- **CL:0002281 *type S enteroendocrine cell*** was rewritten. Old: "Scattered in duodenojejunal mucosa, this enteroendocrine cell secretes secretin and serotonin." New: "Any intestinal enteroendocrine cell that expresses secretin (sct). This is not a single transcriptomically distinct type, but rather a state exhibited by multiple transcriptomically distinct types of intestinal enteroendocrine cell when they mature." This matches the EEC S report: SCT is higher in EEC N (98%) than in EEC S (71%).
- **CL:0002279 *type L enteroendocrine cell*** and **CL:0002280 *type N enteroendocrine cell*** each gained "This is a transcriptomically distinct type."
- **CL:4047051 *small intestine BEST4+ enterocyte*** had a typo fixed, and its parent moved from CL:1000334 to the new CL:0019035 *small intestine enterocyte*.

## Notes on new definitions against this dataset

- **CL:0019044 *gut secretory progenitor cell*** lists ATOH1, TFF3, CLCA1, KLK1, HEPACAM2, ANXA13 and PHLDA2 as human markers. These are the seven CAP markers for Secretory Progenitors, and the definition cites the HGCA project on CAP. The marker report found that ATOH1 has direct support from mouse only, TFF3 and KLK1 indirect support, CLCA1 is contradicted, and HEPACAM2, ANXA13 and PHLDA2 have none. In this dataset all seven are higher in a goblet or tuft label. The definition fits the CAP rationale ("on their way to goblet, paneth, or EEC fates"), but says the cells are "remaining proliferative", and the CAP list has no cycling gene.
- **CL:0019047 immature intestinal tuft cell** says this cell is "lacking the mature tuft markers TRPM5 and LRMP". That matches the CAP annotation: Tuft Progenitors list only POU2F3 and STMN1, and TRPM5 and LRMP are marker genes of Tuft Cells only. Detection in this dataset is a different matter. Tuft Progenitors detect TRPM5 in 70.4% of cells and IRAG2 (LRMP) in 89.5%, against 89.1% and 97.9% in Tuft Cells; POU2F3 is 59.0% and STMN1 54.5%. So in these data the two genes are lower in progenitors but not absent. Either "lacking" is stronger than these data support, or the label includes maturing cells. Gerbe et al. 2016 (PMID 26762460, mouse) describes POU2F3+ "early differentiating tuft cells" at the crypt base, about 13% of them proliferating. It separates them from villus cells by Gfi1b and Dclk1, not by TRPM5 or LRMP.
- **CL:1000334 villus tip enterocyte** has a definition that does not mention the villus tip (see above).
