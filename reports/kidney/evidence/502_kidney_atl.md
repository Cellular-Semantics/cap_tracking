# 502_kidney_atl: ATL

Evidence dossier, started 2026-12-22 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Kidney |
| Dataset(s) | 3564,3565 |
| CAP link(s) | https://celltype.info/project/1073/dataset/3564/label/976789; https://celltype.info/project/1073/dataset/3565/label/982266 |
| Labelset | fine_annotation |
| Current CL mapping | `CL:1001108` thin ascending limb epithelial cell |
| Tracker's proposed mapping | `CL:1001107` kidney loop of Henle thin ascending limb epithelial cell |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | ATL: S100A6, WFDC2, S100A11 |
| Canonical markers | ATL: CLDN10, CASR, KCNIP4 \| ATL: CLDN10, TACSTD2 |
| Rationale | ATL: Annotation with CLDN10, CASR, KCNIP4 \| ATL: Annotation with cannonical markes CLDN10, and lack of UMOD. |
| Tracker evidence | triage signals: term-relabelled-in-cl |
| Tracker notes | reports/triage/2026-12-22_kidney-cl-scan-110.candidates.tsv T002: Found by the CL scan (#110, review of CL:1001108 recorded follow_up). CL relabelled CL:1001108 to medullary THICK ascending limb; ATL is the thin ascending limb, so the mapping is now on the wrong branch. 3564 ATL lists CASR among its markers, usually a thick limb gene; 3565 was called on CLDN10 without UMOD. CAP note: reports/kidney/cap_edit_notes/thin-ascending-limb_cap_note.md. |

## mapping-check — 2026-12-22

**Read as:** ATL = ascending thin limb of the loop of Henle (the KPMP
abbreviation used throughout this atlas, beside DTL, TAL, DCT). Taken from
the label, the CAP name "thin ascending limb epithelial cell" and the
canonical markers. Fine labelset: 3565's rationale is "cannonical markes CLDN10, and lack of UMOD".

**Searches:** `exact` and `stemmed` probes ("thin ascending limb
epithelial cell", "ascending thin limb") both reached only CL:1001107. OLS4
semantic search (llama-embed-nemotron-8b_pca512; "epithelial cell of the
thin ascending limb of the loop of Henle in the kidney inner medulla,
CLDN10 positive, lacking UMOD") returned CL:1001107 and the descending thin
limb and thick ascending limb terms, nothing closer. OLS4 serves a newer CL
release (2026-11-13) than Ubergraph, so names and parents were read from
OLS4.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:1001107 | kidney loop of Henle thin ascending limb epithelial cell | other branch (parents kidney inner medulla cell, kidney loop of Henle ascending limb epithelial cell) | chosen |
| CL:1001108 | kidney loop of Henle medullary thick ascending limb epithelial cell | is current (under CL:1001106) | rejected: relabelled in CL 2026-11-13 to the thick limb; ATL is the thin limb |
| CL:1001106 | kidney loop of Henle thick ascending limb epithelial cell | above current | rejected: thick limb |
| CL:1001111 | kidney loop of Henle thin descending limb epithelial cell | other branch | rejected: descending, not ascending |

**Why this and not the nearest rival:** CL:1001107 is the only CL term for
the thin ascending limb; the current id now names the thick ascending limb,
a different segment.

**Against the tracker:** agree with class `mis-mapping` and proposal
CL:1001107.

**One open question, for 3564 only.** 3564's canonical markers are CLDN10,
CASR and KCNIP4. CASR is usually read as a thick ascending limb gene. If
3564's ATL were thick limb cells, the current id would be right by
accident. 3565's ATL was called on CLDN10 with no UMOD, which fits the thin
limb. This is an annotation question, not a mapping one.

```verdict
step: mapping-check
date: 2026-12-22
verdict: >-
  mis-mapping; CL:1001107 kidney loop of Henle thin ascending limb
  epithelial cell is on a different branch from the current CL:1001108,
  which CL relabelled to the medullary thick ascending limb
confidence: high
confidence_reason: >-
  ATL is a standard abbreviation in this atlas, CL has one thin ascending
  limb term, and the current id's new name is a different segment
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  only to settle 3564's CASR marker before its edit; the 3565 label can be
  edited to CL:1001107 now
term: CL:1001107 kidney loop of Henle thin ascending limb epithelial cell
class: mis-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0, onto-query 0.4.0; OLS4 llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-22

**Question.** Is 3564's ATL the thin ascending limb, given that its
canonical markers include CASR? The mapping check settled the term for a
thin limb label (CL:1001107); this checks whether 3564's cells are thin
limb cells. Item 502 is the fine_annotation label; in each dataset it holds the same cells as the coarse ATL label (3564: 4,708; 3565: 15,170), so the coarse labelset's numbers apply.

**Data.** Both datasets current (cap-current-dataset, 2026-12-22). Per-gene
detection (% of cells, `cap expression`, coarse_annotation) for ATL and its
neighbouring segments in the same dataset. CRYAB and TACSTD2 are read as
thin limb genes here because the datasets themselves show it: they are
high in DTL and near zero in 3564's TAL, and 3565's curators used TACSTD2
as an ATL marker. SLC12A1, CASR and UMOD are the thick limb set.

| Dataset | Label | Cells | CASR | UMOD | SLC12A1 | CLDN10 | KCNIP4 | TACSTD2 | CRYAB | AQP1 | SLC14A2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3564 (sn) | ATL | 4,708 | 85.6 | 13.6 | 83.2 | 38.7 | 89.7 | 14.0 | 5.0 | 1.0 | 8.4 |
| 3564 (sn) | DTL | 4,664 | 11.3 | 5.5 | 16.2 | 37.9 | 23.9 | 50.5 | 46.3 | 20.9 | 21.7 |
| 3564 (sn) | TAL | 19,072 | 92.8 | 93.3 | 99.9 | 37.1 | 82.8 | 1.2 | 0.9 | 0.3 | 5.1 |
| 3565 (sc) | ATL | 15,170 | 43.7 | 32.9 | 69.0 | 72.5 | 57.5 | 73.1 | 69.6 | 6.9 | 2.6 |
| 3565 (sc) | aATL | 5,582 | 43.9 | 62.0 | 61.2 | 61.6 | 84.4 | 76.1 | 72.4 | 4.1 | 2.1 |
| 3565 (sc) | DTL | 8,792 | 3.8 | 10.5 | 24.0 | 13.8 | 15.2 | 82.4 | 94.2 | 17.9 | 6.2 |
| 3565 (sc) | TAL | 39,877 | 63.9 | 98.3 | 99.3 | 69.6 | 68.5 | 44.0 | 26.6 | 4.8 | 2.0 |

**Reading.**

- **3565's ATL has a thin limb profile.** TACSTD2 73% and CRYAB 70%, like
  DTL (82%, 94%) and unlike TAL's UMOD at 98%. It also carries SLC12A1
  (69%) and CASR (44%); single-cell data picks up ambient thick limb
  transcripts, and TAL is the largest tubule group here. CL:1001107 fits.
- **3564's ATL does not.** The thin limb genes are nearly absent (TACSTD2
  14%, CRYAB 5%), although the same genes are found in 3564's DTL (50%,
  46%), so it is not a detection failure in single-nucleus data. Instead it
  carries the thick limb transporter SLC12A1 (83%) and CASR (86%), close to
  TAL. It differs from TAL mainly by low UMOD (14% against 93%).
- So 3564's ATL looks like a UMOD-low thick ascending limb group, or cells
  at the thin-to-thick junction, rather than the thin limb cells of 3565's
  ATL. The two labels share a name but probably not a cell type.

**What fits 3564.** Not CL:1001107 (thin limb): the data argue against it.
Thick limb terms claim more than the data show, because the group differs
from TAL. CL:1001016 *kidney loop of Henle ascending limb epithelial cell*
(OLS4: not obsolete; "Any kidney loop of Henle epithelial cell that is part
of some ascending limb of loop of Henle"; children: the thick and thin
ascending limb terms) holds under either reading.

**Limits.** Nine genes, no subclustering and no DE. No literature read, so
the reading of UMOD-low thick limb cells is the data's, not a cited claim.
The authors may have had reasons not visible here.

```verdict
step: annotation-check
date: 2026-12-22
verdict: >-
  3565 ATL is thin ascending limb (TACSTD2 73%, CRYAB 70%): map to
  CL:1001107. 3564 ATL is not: thin limb genes are near absent (TACSTD2
  14%, CRYAB 5%) and thick limb SLC12A1 and CASR are high (83%, 86%), with
  low UMOD (14%). For 3564 use CL:1001016 kidney loop of Henle ascending
  limb epithelial cell, which holds whichever limb these cells are
confidence: med
confidence_reason: >-
  clear contrast with same-dataset DTL and TAL on a small gene panel; no
  DE, subclustering or literature
assumptions: >-
  CRYAB and TACSTD2 read as thin limb genes from these datasets' own DTL,
  TAL and 3565's curated ATL markers
next: stop
next_reason: >-
  split the CAP edit: 3565's label to CL:1001107 now, 3564's to CL:1001016
  with a comment asking the authors whether these are thin limb cells
term: CL:1001016 kidney loop of Henle ascending limb epithelial cell
class: mis-mapping
data: >-
  reports/kidney/raw/501_kidney_atl/expr_3564.json,
  reports/kidney/raw/501_kidney_atl/expr_3565.json
versions: cap-client 0.4.0 (cap-tools 0.4.1)
```
