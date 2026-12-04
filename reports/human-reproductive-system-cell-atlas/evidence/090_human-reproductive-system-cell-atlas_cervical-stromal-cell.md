# 090_human-reproductive-system-cell-atlas_cervical-stromal-cell: cervical stromal cell

Evidence dossier, started 2026-11-19 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000499` stromal cell |
| Tracker's proposed mapping | cervical stromal cell |
| Tracker class | new-term-requested-by-curators |
| Action route | github_issue |
| Markers | PDGFRA, DCN, HOXA13, GATA2 |
| Rationale | No CL term for cervical stroma; currently the bare stromal cell term. PDGFRA/DCN/HOXA13/GATA2. |
| Tracker evidence | Atlas labels (3): L4:Mesen_CervixFibs; L4:Mesen_CervixFib_Fetal; L3:Cervix stroma \| Current mappings: CL:0000499 stromal cell (broad match) \| Location evidence: Mesen_CervixFibs [Organ_part=cervix:0.94 Vagina:0.06] \|\| Mesen_CervixFib_Fetal [Organ_part=uterus, cervix:0.33 uterus, cervix, vagina:0.29] \|\| Cervix stroma [Organ_part=uterus, cervix:0.32 uterus, cervix, vagina:0.28] |
| Tracker notes | priority: high \| HOXA13 supports a positional identity distinct from uterine stroma. \| location_check: consistent — The adult set is 94% Cervix by Organ; the fetal sets sit in cervix-containing blocks. |

## mapping-check — 2026-11-19

**Read as:** stromal fibroblasts of the uterine cervix. This comes from the
three atlas labels in the tracker evidence: `L4:Mesen_CervixFibs`,
`L4:Mesen_CervixFib_Fetal` and `L3:Cervix stroma`. "Mesen" is read as
mesenchymal and "Fibs" as fibroblasts. Markers are PDGFRA, DCN, HOXA13 and
GATA2. The organ-part breakdown places them in the cervix. Taken at face
value, one term, a cervical stromal cell or cervical fibroblast, fits all
three labels. The two `Fib` labels are fibroblasts by name, and `Cervix
stroma` is the coarser parent.

**Searches:** OLS4 serves CL 2026-11-13 and Ubergraph serves 2026-06-08. The
backend is named below.
- `exact` + `stemmed` (OLS4): `cervical stromal cell`, `stromal cell of cervix`,
  `fibroblast of cervix`, `cervical fibroblast`, `uterine cervix fibroblast`,
  `uterine stromal cell` → 0 hits each. The broad probe `cervix` (and
  `endocervix`, `ectocervix`) returned only epithelial terms: CL:0002535,
  CL:1001575, CL:1001587, CL:0002152, CL:0002244.
- `region`-style cohort (Ubergraph): no descendant of CL:0000499 stromal cell
  or of CL:0000057 fibroblast has text containing `cervi`. Under CL:0000499,
  text `uter` gives only CL:0002255 stromal cell of endometrium (through its
  broad synonym "stromal cell of uterus") and one prostate term.
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL, two
  queries: "fibroblast of the stroma of the uterine cervix, PDGFRA and DCN
  positive, HOXA13 positional identity" and "cervical stromal cell; connective
  tissue cell of the cervix of the uterus"). Hits were stroma of the
  endometrium, ovary and gut, plus CL:0002535 epithelial cell of cervix. There
  was no cervical stromal term.
- Confirmed in one `term` call (Ubergraph): CL:0000499, CL:0000057,
  CL:0002255, CL:0002535. None is obsolete.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000499 | stromal cell | is current | kept for `Cervix stroma` until a new term exists |
| CL:0000057 | fibroblast | under current | interim option for the two `Fib` labels only: narrower and true to the label name, but carries no location |
| CL:0002255 | stromal cell of endometrium | under current | rejected: `part of` UBERON:0002337 endometrial stroma and `capable of` decidualization. The cervix is not endometrium, and the tracker notes HOXA13 as positional identity distinct from uterine stroma. Its broad synonym "stromal cell of uterus" shows it is narrower than the uterus as a whole, not that it covers the cervix. |
| CL:0002535 | epithelial cell of cervix | other branch | rejected: epithelial, not stromal |

**Why this and not the nearest rival:** CL:0002255 is the only
reproductive-tract stromal term near the cervix. Its definition ties it to the
endometrium and to decidualization, so it does not fit cervical stroma. No CL
term places a stromal cell or fibroblast in the cervix. The fix is a new term
under CL:0000499, or under CL:0000057 if the request is framed as a fibroblast,
that is part of the uterine cervix stroma.

**Against the tracker:** agree with class `new-term-requested-by-curators` (my
`new-term-needed`) and with the proposed new term "cervical stromal cell". Two
additions. First, while the request is pending, the two `Fib` labels could
move from CL:0000499 to CL:0000057 fibroblast as a small interim gain.
Second, the request should decide between "stromal cell" and "fibroblast" as
the parent, because two of the three labels say fibroblast.

```verdict
step: mapping-check
date: 2026-11-19
verdict: new-term-needed; no CL term places a stromal cell or fibroblast in
  the uterine cervix. The current CL:0000499 stromal cell is the best existing
  term for Cervix stroma, and CL:0000057 fibroblast is a possible interim term
  for the two Fib labels.
confidence: med
confidence_reason: lexical, cohort and two semantic searches all found no
  cervical stromal term. The nearest rival (endometrial stroma) is excluded by
  its own definition. The labels have not been checked.
assumptions: annotation taken at face value
next: annotation-check
next_reason: a new-term request needs every step (DE against
  endometrial and vaginal stroma, HOXA13 detection)
term: none (proposed new term "cervical stromal cell"; interim CL:0000499
  stromal cell, or CL:0000057 fibroblast for the Fib labels)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```
