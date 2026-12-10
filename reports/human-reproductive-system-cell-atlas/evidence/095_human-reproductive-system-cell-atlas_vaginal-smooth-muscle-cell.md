# 095_human-reproductive-system-cell-atlas_vaginal-smooth-muscle-cell: vaginal smooth muscle cell

Evidence dossier, started 2026-12-10 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000192` smooth muscle cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Rationale | the organ-specific series exists for uterus and tube but stops there. |
| Tracker evidence | Atlas labels (2): L4:Mesen_VaginaSMCs_Lower_Fetal; L3:Vagina Smooth muscle cell \| Current mappings: - ; CL:0000192 smooth muscle cell (broad match; ungraded) \| Location evidence: Mesen_VaginaSMCs_Lower_Fetal [Organ_part=Vagina:0.91 Extragonadal:0.06] \|\| Vagina Smooth muscle cell [Organ_part=Vagina:0.91 Extragonadal:0.06] |

## mapping-check — 2026-12-10

**Read as:** smooth muscle cells of the vagina, from the L3 label `Vagina
Smooth muscle cell`. Its only L4 population is
`Mesen_VaginaSMCs_Lower_Fetal`, "Fetal lower vaginal smooth muscle" (91%
vagina by organ part; no markers in Supplementary Table 2). Adult smooth
muscle is one pooled population (`Mesen_SMCs`). The fetal "cervicovaginal"
population (row 094) may hold the upper vaginal smooth muscle. Same
situation as 094; same decision (Maria, 2026-12-10): request the anatomical
term and note the caveat.

**Searches** (OLS4, CL 2026-11-13): no vaginal smooth muscle term; CL's
vaginal terms are epithelial (CL:1001578, CL:0000436). Organ series:
CL:0002601 uterine, CL:4052022 fallopian tube; cervix requested as CL 3929.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed for the anatomy; no CL term places a smooth muscle
  cell in the vagina. The atlas population is fetal and lower-vaginal only.
confidence: med
confidence_reason: the CL gap is clear, but the only atlas evidence is a
  fetal population from the lower vagina, with no markers.
assumptions: annotation taken at face value
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1, user's decision).
term: none (proposed new term "smooth muscle cell of vagina"; interim
  CL:0000192 smooth muscle cell)
class: new-term-needed
data: none (ontology queries and atlas Supplementary Table 2 only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

| Claim | Evidence | Reference |
|---|---|---|
| Smooth muscle forms the muscular layer between lamina propria and adventitia (some also in the lamina propria) | histology, human | Hu et al. 2013, PMID:23915857 |
| Inner circular and outer longitudinal layers | review, human | Del Sorbo et al. 2025, PMID:41440976 |

No marker sentence: the atlas gives no markers for this population.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; the anatomy-based definition rests on human vaginal
  wall histology and a review.
confidence: med
confidence_reason: the layer structure is standard and supported, but the
  circular/longitudinal arrangement rests on a review, and the atlas
  population is fetal and lower-vaginal only.
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, compare Mesen_VaginaSMCs_Lower_Fetal with the
  fetal cervicovaginal population (094), and check whether the pooled adult
  smooth muscle includes vaginal cells.
term: none (proposed new term "smooth muscle cell of vagina" under
  CL:0000192; interim CL:0000192 smooth muscle cell)
class: new-term-needed
data: none (literature and atlas Supplementary Table 2 only)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```
