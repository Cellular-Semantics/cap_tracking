# 113_retina_db4a: DB4a

Evidence dossier, started 2026-12-02 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Retina |
| Dataset(s) | 1154,1156 |
| CAP link(s) | https://celltype.info/project/544/dataset/1154/label/211302; https://celltype.info/project/544/dataset/1156/label/713435 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:4033031` diffuse bipolar 4 cell |
| Tracker's proposed mapping | diffuse bipolar 4a (new) |
| Tracker class | new-term-found-here |
| Action route | github_issue |
| Markers | DB4a: DIRC3, KCNJ3, LINC01915, PTPRK \| DB4a: DIRC3, KCNJ3, LINC01915, PTPRK |
| Canonical markers | DB4a: TTR \| DB4a: TTR |
| Synonyms | DB4a: DB4 cell \| DB4a: DB4 cell |
| Rationale | DB4a: Mapped to mouse BC5A, macaque DB4. Known markers are curated from macaque markers. \| DB4a: Mapped to mouse BC5A, macaque DB4. Known markers are curated from macaque markers. |
| Tracker evidence | genuine gap. Split from '046_retina_db4a-db4b', which incorrectly bundled two distinct CAP clusters into one finding; data/findings.tsv's original export (F016-F019) always had these as separate entries. |
| Tracker notes | §5b priority 4 (split from 046_retina_db4a-db4b) |

## mapping-check — 2026-12-02

**Read as:** DB4a = diffuse bipolar 4a cell, a human retinal ON diffuse bipolar subtype. Taken from the label, the CAP synonym ("DB4 cell"), the markers (DIRC3, KCNJ3, LINC01915, PTPRK; canonical TTR) and the rationale ("Mapped to mouse BC5A, macaque DB4"). Tissue: human retina, bipolar cell subset (datasets 1154, 1156).

**Searches:** `exact` + `stemmed` on "diffuse bipolar 4a cell" and "DB4a": one hit each, CL:4033095, on the label. `exact` on "diffuse bipolar 4 cell" returns the current term plus 4a and 4b by stemming. Semantic search (OLS4, llama-embed-nemotron-8b_pca512) on the biology (ON diffuse bipolar, the four markers, macaque DB4 / mouse BC5A) returned only mouse bipolar and ganglion cell terms; none better. `term` on the shortlist confirmed placement. CL release check: OLS4 serves 2026-11-13, Ubergraph 2026-06-08 (they disagree); the parent of CL:4033095 is ON-bipolar cell in both.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:4033095 | diffuse bipolar 4a cell | sibling: both directly under CL:0000749 ON-bipolar cell; not under the current term | chosen: label, synonym and all four markers match its definition ("high expression of DIRC3, KCNJ3, LINC01915, PTPRK"); in taxon human |
| CL:4033031 | diffuse bipolar 4 cell | is current | rejected: correct cell family but coarser than the label; it has no children in CL |
| CL:4033096 | diffuse bipolar 4b cell | sibling | rejected: the other DB4 subtype (NOS1AP); markers do not fit |
| CL:0000757 | type 5 cone bipolar cell (sensu Mus) | other branch (cone bipolar) | rejected: mouse-specific term; the rationale names mouse BC5A only as a cross-species match |
| CL:0000749 | ON-bipolar cell | parent of current and of the chosen term | rejected: too general |

**Why this and not the nearest rival:** CL:4033095 names exactly this subtype and its definition lists the same four markers as the CAP label; the current CL:4033031 is only the undivided DB4 type.

**Note on CL structure:** CL places diffuse bipolar 4a and 4b cells next to diffuse bipolar 4 cell, not under it. By the graph this is a move to a sibling, so it is classed below as a mis-mapping. In substance it is a granularity fix (DB4 to its subtype), not a wrong cell type. It may be worth asking CL whether CL:4033095 and CL:4033096 should be subclasses of CL:4033031.

**Against the tracker:** disagree. The tracker has class `new-term-found-here`, route `github_issue`, proposal "diffuse bipolar 4a (new)". The term already exists: CL:4033095, added to CL on 2025-01-14 (OLS4 `Date` annotation). No new-term request is needed; this is a CAP mapping change.

```verdict
step: mapping-check
date: 2026-12-02
verdict: mis-mapping; CL:4033095 diffuse bipolar 4a cell is a sibling of the current CL:4033031 diffuse bipolar 4 cell under ON-bipolar cell
confidence: high
confidence_reason: exact label match, CAP markers identical to the CL definition, semantic search found nothing better
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  the skill sends every mis-mapping to annotation-check; here it should be short,
  as the label, synonym and markers already match CL:4033095. A person may
  decide to stop and treat this as a CAP edit.
term: CL:4033095 diffuse bipolar 4a cell
class: mis-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 MCP llama-embed-nemotron-8b_pca512
```
