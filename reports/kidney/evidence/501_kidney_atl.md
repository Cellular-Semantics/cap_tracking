# 501_kidney_atl: ATL

Evidence dossier, started 2026-12-22 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Kidney |
| Dataset(s) | 3564,3565 |
| CAP link(s) | https://celltype.info/project/1073/dataset/3564/label/976181; https://celltype.info/project/1073/dataset/3565/label/982116 |
| Labelset | coarse_annotation |
| Current CL mapping | `CL:1001108` thin ascending limb epithelial cell |
| Tracker's proposed mapping | `CL:1001107` kidney loop of Henle thin ascending limb epithelial cell |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | ATL: S100A6, WFDC2, S100A11 |
| Canonical markers | ATL: CLDN10, CASR, KCNIP4 \| ATL: CLDN10, TACSTD2 |
| Rationale | ATL: Cell annotations based on collapsing sc-fine-annotation to broader cell categories. \| ATL: Cell annotations based on collapsing sc-fine-annotation to broader cell categories. |
| Tracker evidence | triage signals: term-relabelled-in-cl |
| Tracker notes | reports/triage/2026-12-22_kidney-cl-scan-110.candidates.tsv T001: Found by the CL scan (#110, review of CL:1001108 recorded follow_up). CL relabelled CL:1001108 to medullary THICK ascending limb; ATL is the thin ascending limb, so the mapping is now on the wrong branch. 3564 ATL lists CASR among its markers, usually a thick limb gene; 3565 was called on CLDN10 without UMOD. CAP note: reports/kidney/cap_edit_notes/thin-ascending-limb_cap_note.md. |

## mapping-check — 2026-12-22

**Read as:** ATL = ascending thin limb of the loop of Henle (the KPMP
abbreviation used throughout this atlas, beside DTL, TAL, DCT). Taken from
the label, the CAP name "thin ascending limb epithelial cell" and the
canonical markers. Coarse labelset: in 3564 the label is collapsed from the fine annotation; in 3565 likewise.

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
