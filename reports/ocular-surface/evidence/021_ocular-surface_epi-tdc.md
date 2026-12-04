# 021_ocular-surface_epi-tdc: Epi-TDC

Evidence dossier, started 2026-11-19 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Current CL mapping | `CL:0000066` epithelial cell |
| Tracker's proposed mapping | `CL:0000575` corneal epithelial cell |
| Tracker class | under-specific |
| Action route | cap_comment |
| Tracker evidence | KRT12, rising KRT3 |

## mapping-check — 2026-11-19

**Read as:** a differentiated corneal epithelial cell. `Epi` is read as
epithelial. `TDC` is read as terminally differentiated cell, which is an
assumed expansion: the row does not spell it out. The cornea comes from the
tracker evidence (KRT12, rising KRT3), read as a corneal epithelial program.
The atlas, ocular surface, covers both cornea and conjunctiva, so the location
rests on that marker note. The TDC stage does not change the mapping, because
CL has no stage subtypes of corneal epithelial cell (see below).

**Searches:** OLS4 serves CL 2026-11-13 and Ubergraph serves 2026-06-08. The
backend is named below.
- `exact` + `stemmed` (OLS4, one query at a time after OLS4 returned HTTP 500
  errors on batches): `corneal epithelial cell` → CL:0000575 (exact, label);
  `conjunctival epithelial cell` → CL:1000432 (exact, label);
  `limbal epithelial cell` → CL:4033093 (stemmed);
  `superficial corneal epithelial cell` and `corneal wing cell` → 0 hits;
  `terminally differentiated cell` → T cell terms only, irrelevant;
  `transit amplifying cell` → CL:0009010 and gut subtypes only.
- Cohort (Ubergraph): CL:0000575 has no descendants. CL has no basal, wing or
  superficial corneal epithelial subtypes.
- Semantic search (OLS4 MCP, `llama-embed-nemotron-8b_pca512`, CL): "terminally
  differentiated suprabasal corneal epithelial cell of the ocular surface
  expressing keratin 12 and keratin 3". This returned CL:0000575 and CL:4033093,
  plus keratinised cells from other tissues.
- Confirmed in one `term` call (Ubergraph): CL:0000066, CL:0000575,
  CL:1000432, CL:4033093. None is obsolete.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000066 | epithelial cell | is current | rejected: correct but far too broad (713 descendants) |
| CL:0000575 | corneal epithelial cell | under current | chosen: `subsumed_by` CL:0000066; `part of` UBERON:0001772 corneal epithelium; no subtypes, so it is the finest grain CL offers |
| CL:1000432 | conjunctival epithelial cell | under current | rejected: conjunctiva, while the KRT12 note points to cornea |
| CL:4033093 | limbal epithelial stem cell of cornea | other branch (under epithelial fate stem cell) | rejected: a basal stem cell, the opposite end of the program from a terminally differentiated cell |

**Why this and not the nearest rival:** CL:0000575 and CL:1000432 are both
ocular surface epithelial cells under the current term. The KRT12 and KRT3
evidence on the row decides it for cornea.

**Against the tracker:** agree with class `under-specific` and proposal
`CL:0000575 corneal epithelial cell`.

```verdict
step: mapping-check
date: 2026-11-19
verdict: under-specific; CL:0000575 corneal epithelial cell sits under the
  current CL:0000066 epithelial cell
confidence: high
confidence_reason: the exact label match and the semantic search agree, and
  CL:0000575 has no subtypes, so no finer term exists. The cornea location
  rests on the tracker's KRT12/KRT3 note.
assumptions: annotation taken at face value; TDC read as terminally
  differentiated cell
next: stop
next_reason: the term fits the tissue and the markers as recorded; CAP edit
term: CL:0000575 corneal epithelial cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); CL OLS4 2026-11-13,
  Ubergraph 2026-06-08; OLS4 MCP llama-embed-nemotron-8b_pca512
```
