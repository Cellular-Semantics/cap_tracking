# 075_optic-nerve_db4a-db4b: DB4a / DB4b

Evidence dossier, started 2026-12-02 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Optic nerve |
| Dataset(s) | 1489 |
| Current CL mapping | `CL:4033031` diffuse bipolar 4 cell |
| Tracker's proposed mapping | diffuse bipolar 4a / 4b (new) |
| Tracker class | new-term-found-here |
| Action route | github_issue |
| Tracker evidence | same gap as 046_retina_db4a-db4b; CL has no a/b split under diffuse bipolar 4 cell despite the distinction existing in the primate literature |
| Tracker notes | mirrors 046_retina_db4a-db4b, independently present in this separate atlas/project (findings.tsv F031) |

## mapping-check — 2026-12-02

**Read as:** two CAP labels in one row. DB4a = diffuse bipolar 4a cell and DB4b = diffuse bipolar 4b cell, human retinal ON diffuse bipolar subtypes. Taken from the label names only: the tracker records no markers, synonyms or rationale for this row. Atlas: optic nerve, project 1080, dataset 3591 (per data/findings/075_optic-nerve_db4a-db4b.yaml; the header above says dataset 1489, which looks out of date). Both labels are mapped to CL:4033031 diffuse bipolar 4 cell on CAP.

**Searches:** the same as for 113_retina_db4a and 114_retina_db4b in this session: `exact` + `stemmed` on "DB4a", "DB4b", "diffuse bipolar 4a cell" and "diffuse bipolar 4b cell" each return one label match (CL:4033095, CL:4033096). Semantic search (OLS4, llama-embed-nemotron-8b_pca512) found nothing better. `term` confirmed both sit directly under CL:0000749 ON-bipolar cell, next to the current CL:4033031, which has no children.

| Label | Candidate | Label of term | Relation to current | Outcome |
|---|---|---|---|---|
| DB4a | CL:4033095 | diffuse bipolar 4a cell | sibling under ON-bipolar cell | chosen: exact label match |
| DB4b | CL:4033096 | diffuse bipolar 4b cell | sibling under ON-bipolar cell | chosen: exact label match |
| both | CL:4033031 | diffuse bipolar 4 cell | is current | rejected: coarser than either label |
| both | CL:0000757 | type 5 cone bipolar cell (sensu Mus) | other branch | rejected: mouse-specific |

One term does not fit both labels: each label needs its own term.

**Why this and not the nearest rival:** each label names a CL subtype exactly; the current term is the undivided DB4 type. With no markers recorded here, the choice rests on the label names alone.

**Against the tracker:** disagree. The tracker has class `new-term-found-here`, route `github_issue`, proposal "diffuse bipolar 4a / 4b (new)". Both terms exist (added to CL 2025-01-14). These are CAP mapping changes. The row also bundles two CAP labels; the retina equivalent was split into 113 and 114 on 2026-12-01.

**Worth checking:** retinal bipolar cells in an optic nerve atlas are unexpected. The cells may come from attached retina, but that is a question for annotation-check.

```verdict
step: mapping-check
date: 2026-12-02
verdict: >-
  mis-mapping; DB4a fits CL:4033095 diffuse bipolar 4a cell and DB4b fits
  CL:4033096 diffuse bipolar 4b cell, both siblings of the current CL:4033031
  diffuse bipolar 4 cell under ON-bipolar cell
confidence: med
confidence_reason: exact label matches, but no markers are recorded for this row to check against the CL definitions
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  mis-mapping, no markers on record, and retinal bipolar cells in an optic
  nerve atlas need explaining before a CAP edit
term: CL:4033095 diffuse bipolar 4a cell (DB4a); CL:4033096 diffuse bipolar 4b cell (DB4b)
class: mis-mapping
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 MCP llama-embed-nemotron-8b_pca512
```

## mapping-check — 2026-12-02 (markers from CAP)

Adds the label metadata recorded on CAP, which the tracker row lacked. This replaces the earlier section's verdict for this row. Source: CAP `DatasetInitialStateQuery` for dataset 3591 (current, v3.0), labelset `author_cell_type`, read 2026-12-02. This is the annotation's own metadata, not expression data. Raw copy: `reports/optic-nerve/raw/075_optic-nerve_db4a-db4b/dataset_3591_initial_state.json`.

| Label | Cells | Markers | Canonical | Synonym | Rationale |
|---|---|---|---|---|---|
| DB4a (990209) | 2,117 | TTR, LINC01915 | TTR | DB4 cell | Predicted as DB4a based on human retina cell atlas reference using scArches (doi 10.1101/2023.11.07.566105) |
| DB4b (990211) | 357 | PRSS12 | PRSS12 | DB4b cell | Predicted as DB4b based on human retina cell atlas reference using scArches (same DOI) |

Both are mapped on CAP to CL:4033031 diffuse bipolar 4 cell, with category CL:0000749 ON-bipolar cell ("cone ON").

**Against the CL definitions (OLS4, read earlier this session):**
- DB4a: LINC01915 is one of the four genes in the CL:4033095 definition, and the NS-Forest marker set for this type in the human retina. TTR is not in the definition, but it is also the canonical marker on the retina atlas's own DB4a label (row 113). Fits.
- DB4b: PRSS12 is not in the CL:4033096 definition (which names NOS1AP; NS-Forest set PAM, LAMA2). It is the canonical marker on the retina atlas's own DB4b label (row 114). Consistent with that atlas, but not with the CL text.

**What the rationale adds:** both labels were transferred by reference mapping from the human retina cell atlas, the same atlas that the retina rows 113 and 114 come from, and whose markers match the CL definitions. So the optic nerve labels inherit that atlas's DB4a/DB4b split.

The choice of terms is unchanged: DB4a → CL:4033095, DB4b → CL:4033096.

```verdict
step: mapping-check
date: 2026-12-02
verdict: >-
  mis-mapping; DB4a fits CL:4033095 diffuse bipolar 4a cell and DB4b fits
  CL:4033096 diffuse bipolar 4b cell, both siblings of the current CL:4033031
  diffuse bipolar 4 cell under ON-bipolar cell
confidence: med
confidence_reason: >-
  DB4a marker LINC01915 is in the CL definition; DB4b marker PRSS12 is not,
  though it matches the reference atlas the label was transferred from
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  labels come from reference mapping, and retinal bipolar cells in an optic
  nerve atlas still need explaining; DB4b has only 357 cells and a marker
  outside the CL definition
term: CL:4033095 diffuse bipolar 4a cell (DB4a); CL:4033096 diffuse bipolar 4b cell (DB4b)
class: mis-mapping
data: reports/optic-nerve/raw/075_optic-nerve_db4a-db4b/dataset_3591_initial_state.json
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 MCP llama-embed-nemotron-8b_pca512
```
