# 202_ocular-surface_limbus-fibroblasts: Limbus Fibroblasts

Evidence dossier, started 2026-12-08 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3580/label/985770 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0002363` keratocyte |
| Tracker's proposed mapping | `CL:0000057` fibroblast |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | CYTOR, CCK, NQO1, TNFRSF12A, MRPS24, MTHFD2L, FAM107B, FOSL1, IFI27, ALDH3A1 |
| Canonical markers | KERA, ALDH3A1, MME |
| Synonyms | corneal fibroblast, corneal keratocyte |
| Rationale | 97.7% corneal stromal stem cells from Lako adult dataset; majorclass annotated by DCN,high expression of KERA |
| Tracker notes | reports/triage/2026-12-08_ocular-surface-stromal-fibroblasts.candidates.tsv T003: Dossier 017: keratocyte is a corneal stroma cell; these are mostly limbus-sampled, activated limbal stromal fibroblasts (KERA 15%, ALDH3A1 33%). Not accepted here. |

This label was first worked up inside work item 017 (Limbus/Sclera
Fibroblasts), whose dossier holds the full mapping, annotation and
literature checks of 2026-12-07:
`reports/ocular-surface/evidence/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2.md`.
The sections below re-check the cheap evidence on 2026-12-08 and carry the
017 conclusions over for this label. They do not repeat steps 3 and 4.

## triage — 2026-12-08

- **Current version:** `cap-current-dataset` on
  https://celltype.info/project/1077/dataset/3580/label/985770 says CURRENT:
  dataset 3580 (project 1077, v3.0) is the latest published copy. Label
  985770 "Limbus Fibroblasts" (author_cell_type), CL:0002363 keratocyte,
  42,132 cells.
- **Other datasets in the project:** no label called "Limbus Fibroblasts" in
  3578, 3579 or 3581. The nearest are the pooled "Limbus/Sclera Fibroblasts"
  labels (work items 139 and 140, and the 3581 label), already judged
  correct at fibroblast.
- **CAP feedback:** none on any of the 62 labels in 3580 (n_labels 62, so the
  fetch worked). The only feedback in the project is on Fetal Fibroblasts
  (our own refine, work item 201) and Schlemm Endothelium (3578, 3581).
  Nobody has filed this correction.
- **Coverage sweep (2026-12-08):** judged need_new_term (type), "no limbal
  fibroblast term". The 017 literature check found a limbal fibroblast term
  not yet justified, so the better reading is a mis-mapping with fibroblast
  as the best existing term.

```verdict
step: triage
date: 2026-12-08
verdict: >-
  link current; no feedback filed on this label; label only in dataset
  3580; mapped to keratocyte, flagged in coverage report 2026-11-30
  section 4.3 as probably wrong
confidence: high
confidence_reason: CAP's own version check and feedback read both succeeded
assumptions: none
next: mapping-check
next_reason: confirm no better existing term than fibroblast before a CAP edit
class: mis-mapping
data: >-
  reports/ocular-surface/raw/202_ocular-surface_limbus-fibroblasts/feedback_3580.json,
  reports/ocular-surface/raw/202_ocular-surface_limbus-fibroblasts/labelsets_3578.json
versions: cap-current-dataset skill; cap-client 0.4.0 (cap feedback, cap labelsets)
```

## mapping-check — 2026-12-08

Taking the annotation at face value as "fibroblasts of the limbal stroma".

- **CL:0002363 keratocyte** (OLS4, not obsolete): "a specialized fibroblast
  residing in the cornea stroma". In Uberon the limbus (corneo-scleral
  junction, UBERON:0006761) is part of the camera-type eye, not of the
  cornea, so the term's location does not fit a limbal cell.
- **Searches for a limbal term:** "limbal fibroblast", "limbal stromal
  cell", "corneal stromal stem cell", "corneal limbus" and "eye fibroblast"
  in CL return no limbal stromal or limbal fibroblast term. The only limbal
  term is CL:4033093 limbal epithelial stem cell of cornea, an epithelial
  cell.
- **Children of CL:0000005 neural crest derived fibroblast:** only
  keratocyte and CL:2000070 optic choroid fibroblast. Neither fits.
- **Other fibroblast terms:** CL:0002550 fibroblast of the conjunctiva is the
  wrong tissue. CL:0000005 neural crest derived fibroblast would assert a
  lineage these data do not test (as in dossier 017).
- **Best existing term:** CL:0000057 fibroblast, the parent of keratocyte's
  branch. Agrees with the tracker's proposal.

The annotation check in dossier 017 supports the edit: 88% of cells come
from limbus samples; in those cells KERA is detected in 15% and ALDH3A1 in
33%, against at least 91% in Corneal Stromal Keratocytes; they carry an
activated programme (MMP3, MMP1, CXCL8, IL11). About 4,100 cornea-sampled
cells do look like keratocytes, a minority.

```verdict
step: mapping-check
date: 2026-12-08
verdict: >-
  mis-mapping; keratocyte is defined as a corneal stroma cell and these
  are mostly limbal stromal fibroblasts; CL has no limbal fibroblast term,
  so CL:0000057 fibroblast is the best existing term. Revisit if CL adds a
  limbal fibroblast term
confidence: med
confidence_reason: >-
  OLS4 searches agree there is no limbal fibroblast term; the cell-identity
  evidence comes from dossier 017 (sampling and gene detection), and two
  atlases disagree on whether limbal and scleral fibroblasts separate
assumptions: >-
  annotation taken at face value here; dossier 017's annotation and
  literature checks (2026-12-07) relied on for cell identity
next: stop
next_reason: CAP edit keratocyte to fibroblast (draft-cap-comment)
term: CL:0000057 fibroblast
class: mis-mapping
data: none (ontology queries only)
versions: OLS4 MCP
```
