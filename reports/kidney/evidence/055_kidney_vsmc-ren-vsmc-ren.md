# 055_kidney_vsmc-ren-vsmc-ren: VSMC_REN / VSMC_REN+

Evidence dossier, started 2026-11-19 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Kidney |
| CAP link(s) | https://celltype.info/project/1006/dataset/3329/label/881842; https://celltype.info/project/1006/dataset/3329/label/881988 |
| Labelset | coarse_annotation, fine_annotation |
| Current CL mapping | `CL:0000359` vascular associated smooth muscle cell |
| Tracker's proposed mapping | `CL:0000648` kidney granular cell |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | VSMC_REN: REN \| VSMC_REN+: REN |
| Canonical markers | VSMC_REN: ACTA2, MYH11, TAGLN, CNN1, PDGFRB \| VSMC_REN+: ACTA2, MYH11, TAGLN, CNN1, PDGFRB |
| Synonyms | VSMC_REN: granular cell \| VSMC_REN+: granular cell |
| Rationale | VSMC_REN: Cell annotations based on collapsing sc-fine-annotation to broader cell categories. \| VSMC_REN+: Annotation with ACTA2, MYH11, TAGLN, CNN1, PDGFRB. Differential expression showed REN. |
| CAP ontologyAssessment | VSMC_REN: Parent term - CL:0000359, Synonym term: CL:1001066, DOIs: https://doi.org/10.1152/ajpregu.00428.2014, https://doi.org/10.1016/j.kint.2017.04.014, https://doi.org/10.1016/S1534-5807(04)00134-0 \| VSMC_REN+: Parent term - CL:0000359, Synonym term: CL:1001066, DOIs: https://doi.org/10.1152/ajpregu.00428.2014, https://doi.org/10.1016/j.kint.2017.04.014, https://doi.org/10.1016/S1534-5807(04)00134-0 |
| Tracker evidence | CAP's own ontologyAssessment proposed CL:1001066 kidney arteriole SMC, also wrong; CAP's own synonyms field says 'granular cell'; CL:0000648 synonyms are JG cell/juxtaglomerular cell/renin secreting cell, matching the renin-secretion definition |
| Tracker notes | CAP's own proposed term is wrong too |

## mapping-check — 2026-11-19

**Read as:** kidney vascular smooth muscle cells that express renin. This
comes from the labels `VSMC_REN` (coarse) and `VSMC_REN+` (fine): VSMC =
vascular smooth muscle cell, REN = renin. It also comes from the canonical
markers (ACTA2, MYH11, TAGLN, CNN1, PDGFRB), the DE marker REN, and the
rationale. The CAP synonym field says "granular cell". CAP's
ontologyAssessment names CL:0000359 as parent and CL:1001066 as synonym. Both
labels describe the same cells at two grains, so one term fits both.

**Searches:** the release split matters for this row. OLS4 serves CL
2026-11-13 and Ubergraph serves 2026-06-08, and they place CL:0000648
differently (see below).
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL):
  "renin-producing smooth muscle-like cell in the wall of the afferent
  arteriole of the kidney at the juxtaglomerular apparatus, expressing REN,
  ACTA2, MYH11". Hits included CL:0019004, CL:1001097, CL:0000648, CL:1001066
  and CL:1001100.
- `exact` + `stemmed` (OLS4): `renin secreting cell` → CL:0000648 (exact
  synonym) and CL:0019004 (stemmed). `juxtaglomerular cell` → CL:0000648
  (broad synonym) and CL:1000618. `granular cell` → CL:0000648 among
  unrelated granular cells. `renin-expressing vascular smooth muscle cell` → 0
  hits.
- `term` (Ubergraph, 2026-06-08) on CL:0000359, CL:0000648, CL:0019004,
  CL:1001066, CL:1000618, CL:1001097. In that release CL:0000648 is labelled
  "kidney granular cell". It is `subClassOf` smooth muscle cell, protein
  secreting cell and juxtaglomerular complex cell, so it is **not** under
  CL:0000359. CL:0019004 is not found at all.
- OLS4 (2026-11-13) `getAncestors` CL:0000648 and `fetch` CL:0000648 and
  CL:0019004. CL:0000648 is now labelled "juxtaglomerular granular cell". Its
  parents are CL:0019004 and CL:1000618. CL:0019004 renin secreting kidney
  vascular associated smooth muscle cell has CL:0000359 as a direct parent.
  None of these terms is obsolete.

| Candidate | Label (OLS4 2026-11-13) | Relation to current | Outcome |
|---|---|---|---|
| CL:0000359 | vascular associated smooth muscle cell | is current | rejected: correct but drops renin, the defining feature of the label |
| CL:0019004 | renin secreting kidney vascular associated smooth muscle cell | under current (OLS4) | chosen: "a vascular associated smooth muscle cell that is part of the kidney and is capable of secreting renin". This is exactly what the label, canonical markers and REN show, and it asserts nothing more. |
| CL:0000648 | juxtaglomerular granular cell | under current via CL:0019004 (OLS4 only) | runner-up: more specific. It adds a place, the wall of the afferent arteriole at the entrance to the glomerulus. The row supports that only through the "granular cell" synonym, not through location evidence. CL:0019004's own definition says other renal VSMCs can be recruited to secrete renin, which is the case this grain leaves open. |
| CL:1001066 | kidney arteriole smooth muscle cell | under current | rejected: CAP's own proposal. It is under VSMC but says nothing about renin, and its definition is only a sourcing note. |
| CL:1001097 | kidney afferent arteriole smooth muscle cell | under current | rejected: defined by a myogenic contractile role, not by renin |
| CL:1000618 | juxtaglomerular complex cell | other branch (kidney cortical cell) | rejected: a grouping by place that also covers macula densa and mesangial cells |

**Why this and not the nearest rival:** CL:0019004 states what the row shows:
kidney VSMC plus renin. CL:0000648 also asserts JG location, which the row
supports only by a synonym. If an annotation-check confirms JG location,
CL:0000648 is the better term, and it sits directly under CL:0019004.

**Against the tracker:** disagree with class `mis-mapping`. Under the CL
release the tracker likely used (2026-06-08 or earlier, where CL:0000648 is
"kidney granular cell" outside the VSMC branch), mis-mapping was right. In
the current release (2026-11-13), CL:0000648 sits under CL:0000359, so the
current mapping is under-specific, not wrong. Partly agree with the proposal
`CL:0000648`: it is valid and close, but it is one step more specific than the
row's evidence shows. Agree with the tracker that CAP's own CL:1001066 misses
the renin identity.

**Watch:** CL:0019004 appears to be missing from the 2026-06-08 release. Before
the CAP edit, check that CAP's CL version offers CL:0019004. If it does not,
the edit has to wait, or use CL:0000648, accepting the extra location claim.

```verdict
step: mapping-check
date: 2026-11-19
verdict: under-specific; CL:0019004 renin secreting kidney vascular associated
  smooth muscle cell sits under the current CL:0000359 vascular associated
  smooth muscle cell (CL 2026-11-13). One term fits both VSMC_REN and
  VSMC_REN+.
confidence: med
confidence_reason: the semantic and lexical searches agree, and the definition
  matches the labels and markers. The placement holds only in the 2026-11-13
  release; in 2026-06-08 CL:0000648 was outside the VSMC branch and CL:0019004
  appears absent.
assumptions: annotation taken at face value
next: stop
next_reason: CAP edit to CL:0019004, once it is confirmed that CAP's CL
  version has it. CL:0000648 instead would need an annotation-check for the
  JG location.
term: CL:0019004 renin secreting kidney vascular associated smooth muscle cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```
