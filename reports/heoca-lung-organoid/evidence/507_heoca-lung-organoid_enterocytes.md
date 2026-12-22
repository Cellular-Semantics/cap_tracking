# 507_heoca-lung-organoid_enterocytes: enterocytes

Evidence dossier, started 2026-12-22 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | HEOCA lung organoid |
| Dataset(s) | 1373,1374,1375 |
| CAP link(s) | https://celltype.info/project/604/dataset/1373/label/296526; https://celltype.info/project/604/dataset/1374/label/297345; https://celltype.info/project/604/dataset/1375/label/297927 |
| Labelset | level_2 |
| Current CL mapping | `CL:0000584` enterocyte |
| Tracker's proposed mapping | `CL:0019033` enterocyte |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | enterocytes: SI, RBP2, FABP2 \| enterocytes: SI, RBP2, FABP2 \| enterocytes: SI, RBP2, FABP2 |
| Canonical markers | enterocytes: SI \| enterocytes: SI \| enterocytes: SI |
| Synonyms | enterocytes: differentiated enterocyte, mature enterocyte \| enterocytes: differentiated enterocyte, mature enterocyte \| enterocytes: differentiated enterocyte, mature enterocyte |
| Rationale | enterocytes: N/A \| enterocytes: N/A \| enterocytes: DCN |
| Tracker evidence | triage signals: term-relabelled-in-cl name-matches-other-term:above-current |
| Tracker notes | reports/triage/2026-12-22_heoca-cl-scan-110.candidates.tsv T002: Found by the CL scan (#110, review of CL:0000584 recorded follow_up). CL relabelled CL:0000584 to mature enterocyte; CL:0019033 is the new general term. CAP lists synonyms 'differentiated enterocyte \| mature enterocyte', possibly copied from CL's old synonyms: mapping-check should decide whether the authors meant mature cells. 116 cells in the lung organoid atlas (1375) are odd. Tracker name hints (gut 070) are other cells. CAP note: reports/heoca-lung-organoid/cap_edit_notes/enterocytes_cap_note.md. |

## mapping-check — 2026-12-22

**Read as:** absorptive enterocytes of intestinal organoids, from the label
"enterocytes" (level_2) and markers SI, RBP2, FABP2. CAP's synonyms
"differentiated enterocyte | mature enterocyte" are both CL synonyms of
CL:0000584 ("differentiated enterocyte" is an exact synonym of it in OLS4),
so they were probably copied from CL when the term was picked, and are not
read as the authors' claim.

**Context from the same datasets (labels only, read from the label tables
already pulled for triage, no new data):** level_2 splits the intestinal
epithelium into stem cells, enterocytes, colonocytes, goblet, tuft,
enteroendocrine, Paneth and M cells; it has no precursor or immature
enterocyte label. In 1373 the finer level_3 has "mature enterocytes"
(37,683) and "enterocyte precursors" (10,916). level_2 "enterocytes"
(42,374) is larger than the mature group alone, so it most likely includes
some precursors. Cell-level overlap between the labelsets was not checked.

**Searches:** `exact` and `stemmed` probes ("enterocyte", "mature
enterocyte", "differentiated enterocyte"); OLS4 children of CL:0019033,
CL:0000584 and CL:0019035; OLS4 semantic search
(llama-embed-nemotron-8b_pca512; "absorptive intestinal epithelial cell in
an intestinal organoid, expressing SI, RBP2 and FABP2, including both
maturing and mature cells"), which added nothing closer. Names, parents and
definitions read from OLS4 (CL 2026-11-13); Ubergraph lacks the new terms.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0019033 | enterocyte | parent of current | chosen: "A gut absorptive cell that is part of the intestinal epithelium"; asserts no maturity or segment |
| CL:0000584 | mature enterocyte | is current | rejected: the label likely includes enterocyte precursors (level_3 splits them out) |
| CL:0019034 | immature enterocyte | sibling of current, under CL:0019033 | rejected: the label is mainly mature cells |
| CL:0019040 | intermediate enterocyte | sibling of current | rejected: same reason |
| CL:0019035 | small intestine enterocyte | sibling of current | rejected for now: SI, RBP2 and FABP2 suggest small-intestinal identity, but the label spans organoids of several origins (1373 includes colon organoids; 1374 endoderm, 1375 lung) and organoid cells are not part of a small intestine epithelium |

**Why this and not the nearest rival:** CL:0000584 claims mature cells;
the finer labelset shows the group mixes mature cells and precursors, so
the general CL:0019033 fits and claims nothing the label doesn't.

**Against the tracker:** agree with proposal CL:0019033. Class: the current
term is more specific than the evidence (over-specific, not a wrong
branch); `mis-mapping` is the nearest class in the vocabulary, as recorded.

```verdict
step: mapping-check
date: 2026-12-22
verdict: >-
  mis-mapping (over-specific); CL:0019033 enterocyte, the parent of the
  current CL:0000584 mature enterocyte. The level_2 label most likely
  includes enterocyte precursors, which the finer level_3 labelset splits
  out
confidence: med
confidence_reason: >-
  based on label counts across labelsets, not a cell-level join; CAP's
  "mature enterocyte" synonym is most likely copied from CL
assumptions: annotation taken at face value
next: stop
next_reason: >-
  the move is to the parent term, which claims less than the current one,
  so no annotation check is needed before the CAP edit
term: CL:0019033 enterocyte
class: mis-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0, onto-query 0.4.0; OLS4 llama-embed-nemotron-8b_pca512
```
