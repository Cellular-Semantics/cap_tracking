# 114_retina_db4b: DB4b

Evidence dossier, started 2026-12-02 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Retina |
| Dataset(s) | 1154,1156 |
| CAP link(s) | https://celltype.info/project/544/dataset/1154/label/211305; https://celltype.info/project/544/dataset/1156/label/713436 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:4033031` diffuse bipolar 4 cell |
| Tracker's proposed mapping | diffuse bipolar 4b (new) |
| Tracker class | new-term-found-here |
| Action route | github_issue |
| Markers | DB4b: NOS1AP \| DB4b: NOS1AP |
| Canonical markers | DB4b: PRSS12 \| DB4b: PRSS12 |
| Synonyms | DB4b: DB4b cell \| DB4b: DB4b cell |
| Rationale | DB4b: Mapped to mouse BC5D, macaque DB4. Known markers are curated from macaque markers. \| DB4b: Mapped to mouse BC5D, macaque DB4. Known markers are curated from macaque markers. |
| Tracker evidence | genuine gap. Split from '046_retina_db4a-db4b', which incorrectly bundled two distinct CAP clusters into one finding; data/findings.tsv's original export (F016-F019) always had these as separate entries. |
| Tracker notes | §5b priority 4 (split from 046_retina_db4a-db4b) |

## mapping-check — 2026-12-02

**Read as:** DB4b = diffuse bipolar 4b cell, a human retinal ON diffuse bipolar subtype. Taken from the label, the CAP synonym ("DB4b cell"), the markers (NOS1AP; canonical PRSS12) and the rationale ("Mapped to mouse BC5D, macaque DB4"). Tissue: human retina, bipolar cell subset (datasets 1154, 1156).

**Searches:** `exact` + `stemmed` on "diffuse bipolar 4b cell" and "DB4b": one hit each, CL:4033096, on the label. Semantic search (OLS4, llama-embed-nemotron-8b_pca512) on the biology (ON diffuse bipolar, NOS1AP and PRSS12, macaque DB4 / mouse BC5D) returned only mouse bipolar and ganglion cell terms; none better. `term` on the shortlist confirmed placement. CL release check: OLS4 2026-11-13, Ubergraph 2026-06-08 (they disagree); the parent of CL:4033096 is ON-bipolar cell in both.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:4033096 | diffuse bipolar 4b cell | sibling: both directly under CL:0000749 ON-bipolar cell; not under the current term | chosen: label and synonym match; its definition ("high expression of NOS1AP") matches the CAP marker; in taxon human |
| CL:4033031 | diffuse bipolar 4 cell | is current | rejected: correct cell family but coarser than the label; it has no children in CL |
| CL:4033095 | diffuse bipolar 4a cell | sibling | rejected: the other DB4 subtype (DIRC3, KCNJ3, LINC01915, PTPRK) |
| CL:0000757 | type 5 cone bipolar cell (sensu Mus) | other branch (cone bipolar) | rejected: mouse-specific term; the rationale names mouse BC5D only as a cross-species match |
| CL:0000749 | ON-bipolar cell | parent of current and of the chosen term | rejected: too general |

**Why this and not the nearest rival:** CL:4033096 names exactly this subtype and its one defining marker (NOS1AP) is the CAP marker; the current CL:4033031 is only the undivided DB4 type.

**Note on CL structure:** as for 113_retina_db4a, CL places diffuse bipolar 4b cell next to diffuse bipolar 4 cell rather than under it. Graph-wise a sibling move, in substance a granularity fix.

**Against the tracker:** disagree. The tracker has class `new-term-found-here`, route `github_issue`, proposal "diffuse bipolar 4b (new)". The term already exists: CL:4033096, added to CL on 2025-01-14 (OLS4 `Date` annotation). This is a CAP mapping change, not a new-term request.

```verdict
step: mapping-check
date: 2026-12-02
verdict: mis-mapping; CL:4033096 diffuse bipolar 4b cell is a sibling of the current CL:4033031 diffuse bipolar 4 cell under ON-bipolar cell
confidence: high
confidence_reason: exact label match, CAP marker NOS1AP is the one in the CL definition, semantic search found nothing better
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  the skill sends every mis-mapping to annotation-check; here it should be short,
  as the label, synonym and marker already match CL:4033096. A person may
  decide to stop and treat this as a CAP edit.
term: CL:4033096 diffuse bipolar 4b cell
class: mis-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 MCP llama-embed-nemotron-8b_pca512
```
