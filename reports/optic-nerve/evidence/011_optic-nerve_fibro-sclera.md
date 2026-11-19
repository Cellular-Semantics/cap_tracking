# 011_optic-nerve_fibro-sclera: Fibro_sclera

Evidence dossier, started 2026-11-19 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Optic nerve |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:0000347` scleral cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Tracker evidence | NOX4, BICC1 |

## mapping-check — 2026-11-19

**Read as:** a fibroblast of the sclera. This comes from the label
`Fibro_sclera` ("Fibro" read as fibroblast) and the atlas (optic nerve, which
joins the sclera at the back of the eye). Markers NOX4 and BICC1 come from the
tracker evidence. Neither marker is named in any candidate's definition, so they
did not separate the candidates. One annotation: the cell type plus where it is.

**Searches:** OLS4 (CL 2026-11-13) and Ubergraph (CL 2026-06-08) serve
different CL releases, so the backend is named for each claim.
- `exact` + `stemmed` (OLS4) on `scleral fibroblast`, `fibroblast of sclera`:
  0 hits. On `scleral cell`: one exact label hit, CL:0000347. On `sclera`: the
  same term, stemmed only.
- `alt-names` (OLS4) on `eye fibroblast`, `ocular fibroblast`,
  `optic nerve fibroblast`, `meningeal fibroblast`, `fibroblast of eye`: 0 hits.
- `region`-style cohort (Ubergraph): no descendant of CL:0000057 fibroblast has
  text containing `scler` or `eye`.
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL, two
  queries: "fibroblast of the sclera, the dense collagenous connective tissue
  forming the outer coat of the eye…" and "scleral fibroblast producing
  collagen in the sclera of the eye"). The only eye-related hit was
  CL:0002550 fibroblast of the conjunctiva. The rest were prostate and dermis
  fibroblasts. CL:0000347 did not appear.
- Confirmed in one `term` call (Ubergraph): CL:0000057, CL:0000347,
  CL:0002550, CL:0000499. OLS4 `getAncestors` on CL:0000347 gives the same
  placement in the 2026-11-13 release.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000057 | fibroblast | is current | kept for now: correct, but not as specific as the label |
| CL:0000347 | scleral cell | other branch | rejected: `subClassOf` only CL:0000255 eukaryotic cell, plus `part of` UBERON:0001773 sclera, in both releases. It is not a fibroblast. Its definition, "A cell of the sclera of the eye", covers any cell in the sclera. Moving to it would trade the cell type for the location. |
| CL:0002550 | fibroblast of the conjunctiva | under current | rejected: wrong tissue (conjunctiva, not sclera) |
| CL:0000499 | stromal cell | above current | rejected: coarser than the current term |

**Why this and not the nearest rival:** CL has no term that is both a
fibroblast and part of the sclera. `fibroblast` keeps the cell type and
`scleral cell` keeps the place, but neither keeps both. The right fix is a new
term, "fibroblast of sclera": a fibroblast that is part of UBERON:0001773
sclera. CL:0002550 fibroblast of the conjunctiva is the model for it.

**Against the tracker:** disagree with class `under-specific` and proposal
`CL:0000347 scleral cell`. CL:0000347 does not sit under CL:0000057 in either
release, so it is not a narrower form of the current mapping. Moving to it
would drop "fibroblast". This row is `new-term-needed`, and it should keep
`fibroblast` until the new term exists.

```verdict
step: mapping-check
date: 2026-11-19
verdict: new-term-needed; no CL term is both a fibroblast and part of the
  sclera. CL:0000347 scleral cell is on another branch (under eukaryotic
  cell), not under the current CL:0000057 fibroblast. Keep fibroblast and
  request "fibroblast of sclera".
confidence: med
confidence_reason: lexical, cohort and semantic searches all found no scleral
  fibroblast, and both CL releases agree on where CL:0000347 sits. Semantic
  search on CL was noisy, and the label has not been checked.
assumptions: annotation taken at face value
next: annotation-check
next_reason: a new-term request needs every step. Also check that
  the cells are scleral and not optic nerve sheath (meningeal) fibroblasts.
term: none (proposed new term "fibroblast of sclera"; interim CL:0000057 fibroblast)
class: new-term-needed
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```
