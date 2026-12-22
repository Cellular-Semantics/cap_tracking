# 009_optic-nerve_fibro-arachnoid: Fibro_arachnoid

Evidence dossier, started 2026-12-22 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Optic nerve |
| Dataset(s) | 3591 |
| CAP link(s) | https://celltype.info/project/1080/dataset/3591/label/990274 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:4023058 / CL:4023097` mesothelial fibroblast of leptomeninx / arachnoid barrier cell (candidates) |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | CEMIP, PKP2, BICC1 |
| Synonyms | arachnoid fibroblast cell |
| Rationale | A fibroblast sub cluster that expresses CEMIP and PKP2 |
| Tracker evidence | CEMIP, PKP2, BICC1 |

## mapping-check — 2026-12-22

**Read as:** a fibroblast of the arachnoid mater, from the label
`Fibro_arachnoid`, the author synonym "arachnoid fibroblast cell" and the
rationale ("a fibroblast sub cluster"). Tissue is the optic nerve, whose
sheath is covered by meninges continuous with the brain's. Markers CEMIP,
PKP2, BICC1 were read against definitions; none of them is named in any
candidate's definition or axioms.

**Searches:** `exact` and `stemmed` (OLS4) on "arachnoid fibroblast",
"fibroblast of arachnoid mater", "meningeal fibroblast", "leptomeningeal
fibroblast", "arachnoid cell", "fibroblast of optic nerve": only "arachnoid
cell" answered (CL:4023097 arachnoid barrier cell, CL:0002379 meningothelial
cell, plus mouse-only taxonomy terms). `alt-names` "leptomeninx" found
CL:4023058. Semantic search (OLS4, `harrier-oss-v1-27b_pca512`): "meningeal
fibroblast in the arachnoid layer, leptomeningeal fibroblast" returned
CL:4023058, CL:0000708, CL:4023051, CL:4023097, CL:0002379. The same query
worded about the optic nerve sheath on `llama-embed-nemotron-8b_pca512`
returned only unrelated organ fibroblasts. Confirmed with one `term` call
(Ubergraph, CL 2026-06-08); labels and parents match OLS4 (CL 2026-11-13).

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000057 | fibroblast | is current | rejected: correct but too general |
| CL:4023054 | mesothelial fibroblast | under current | rejected: no location; CL:4023058 is the same with the leptomeninx |
| CL:4023058 | mesothelial fibroblast of the leptomeninx | under current | **chosen**: "a mesothelial fibroblast found in the leptomeninx" (arachnoid + pia); asserts nothing the row doesn't show |
| CL:4023097 | arachnoid barrier cell | under current (and under CL:4023058) | rejected for now: defined as the tight-junctioned barrier layer between CSF and dura; the row shows no barrier or tight-junction evidence, and the arachnoid also holds non-barrier fibroblasts |
| CL:4023051 | vascular leptomeningeal cell | under current (and under CL:4023058) | rejected: defined as localised on blood vessels; the row says nothing about vessels |
| CL:0000708 | leptomeningeal cell | other branch (not under fibroblast) | rejected: defined as covering the brain and making ECM for the choroid plexus; off the fibroblast branch |
| CL:0002379 | meningothelial cell | other branch (neurecto-epithelial) | rejected: an epithelial cell of the arachnoid villi, not a fibroblast |

**Why this and not the nearest rival:** CL:4023097 arachnoid barrier cell is
more specific, but it claims a tight-junction barrier layer the row gives no
evidence for; CL:4023058 claims only fibroblast + leptomeninx, which is what
the label says.

**Against the tracker:** agree with class `under-specific`. The proposal
named two candidates; this check picks CL:4023058. CL:4023097 stays possible
if an annotation-check finds barrier-layer markers.

```verdict
step: mapping-check
date: 2026-12-22
verdict: under-specific; CL:4023058 mesothelial fibroblast of the leptomeninx sits under the current CL:0000057 fibroblast
confidence: med
confidence_reason: label, synonym and rationale all say arachnoid fibroblast and the term fits; but the markers recorded do not appear in any candidate's definition, so the choice between the leptomeninx term and arachnoid barrier cell rests on the label alone
assumptions: annotation taken at face value
next: stop
next_reason: under-specific and the definition fits the label and tissue as recorded; CAP edit to CL:4023058. Escalate to annotation-check only if someone wants the more specific arachnoid barrier cell
term: CL:4023058 mesothelial fibroblast of the leptomeninx
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0; onto-query 0.4.0 (OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08); OLS4 embedding harrier-oss-v1-27b_pca512 and llama-embed-nemotron-8b_pca512
```
