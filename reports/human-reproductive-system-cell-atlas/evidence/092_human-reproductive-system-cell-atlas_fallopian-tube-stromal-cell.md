# 092_human-reproductive-system-cell-atlas_fallopian-tube-stromal-cell: fallopian tube stromal cell

Evidence dossier, started 2026-12-14 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000499` stromal cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | PDGFRA, DCN, HOXA7, GATA2, ITGBL1, CD36 |
| Rationale | No CL term for fallopian tube stroma; currently the bare stromal cell term. PDGFRA/DCN/HOXA7/GATA2. |
| Tracker evidence | Atlas labels (3): L4:Mesen_FallopianFibs; L4:Mesen_FallopianFib_Fetal; L3:Fallopian tube stroma \| Current mappings: CL:0000499 stromal cell (broad match) \| Location evidence: Mesen_FallopianFibs [Organ_part=Fallopian Tube Fimbria:0.55 Fallopian Tube Ampulla:0.30] \|\| Mesen_FallopianFib_Fetal [Organ_part=Fallopian Tube:0.61 Gonad_and_extragonadal:0.25] \|\| Fallopian tube stroma [Organ_part=Fallopian Tube Fimbria:0.34 Fallopian Tube:0.26] |

## mapping-check — 2026-12-14

**Read as:** stromal fibroblasts of the fallopian tube, adult and fetal. From
the L3 label `Fallopian tube stroma` and the L4 labels `Mesen_FallopianFibs`
(adult; 55% fimbria, 30% ampulla by organ part) and
`Mesen_FallopianFib_Fetal` (61% fallopian tube). Annotation taken at face
value; the atlas is not on CAP.

**Searches** (OLS4, 2026-12-14):
- `fallopian tube stromal cell`, `oviduct fibroblast` in CL → 0 hits.
- `fallopian tube` in CL → only epithelial terms (CL:4052018 and children,
  CL:4030006, CL:4030007, CL:4033014, CL:1001591), CL:4052070 dual-feature
  fallopian tube progenitor cell and CL:4052022 fallopian tube smooth muscle
  cell.
- Children of CL:0000499 stromal cell (20) include organ stroma terms for
  ovary, endometrium, prostate, pancreas, thymus and bone marrow, none for
  the fallopian tube.
- UBERON: UBERON:0003889 fallopian tube; lamina propria terms exist per
  segment (UBERON:8930051 ampulla, UBERON:8930052 fimbria, UBERON:8930053
  infundibulum, UBERON:8930055 isthmus) but none for the whole tube.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000499 | stromal cell | is current | kept as parent and interim mapping |
| CL:0000057 | fibroblast | under current | possible parent (labels say Fib); stromal cell chosen to match #3925 and #3927 |
| CL:4052022 | fallopian tube smooth muscle cell | other branch | rejected: smooth muscle |

```verdict
step: mapping-check
date: 2026-12-14
verdict: new-term-needed; no CL term places a stromal cell or fibroblast in
  the fallopian tube. CL:0000499 stromal cell is the best existing term and
  the parent, as for the cervical (CL 3925) and vaginal (CL 3927) requests.
confidence: high
confidence_reason: lexical searches, the CL fallopian tube terms and the
  stromal-cell children show no fallopian tube stromal term.
assumptions: annotation taken at face value; adult and fetal labels read as
  one type
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1).
term: none (proposed new term "stromal cell of fallopian tube"; interim
  CL:0000499 stromal cell)
class: new-term-needed
versions: OLS4 MCP
```

## literature-check — 2026-12-14

Backs `cl_term_requests/092_..._ntr.md`. Follows the decisions made for the
cervical and vaginal requests (Maria, 2026-12-10): no marker sentence in the
definition; location part_of the whole organ, not lamina propria, because
the atlas does not say its stroma excludes non-mucosal fibroblasts (it has a
separate fallopian tube ligament fibroblast population, row 097).

| Claim | Evidence | Reference |
|---|---|---|
| Part of the fallopian tube | atlas organ-part split only (rank 4) | atlas |
| Fibroblast-like mesenchymal network in the lamina propria, beneath the epithelium | description, human | Wang et al. 2015, doi:10.1186/s13287-015-0094-1; Dinh et al. 2021, PMID:33852846 |
| Stromal cells are the dominant cell type of the postmenopausal tube | scRNA-seq, human | Lengyel et al. 2022, PMID:36543131 |
| PDGFRA in all tubal stromal clusters | scRNA-seq, human | Weigert et al. 2025, PMID:39753552 |
| HOXA7 in fallopian tube mesenchyme | direct (rank 1) but rostral only and fetal: scRNA-seq, Visium, ISS and smFISH; HOXA9 caudal | Lorenzi et al. 2025, PMID:41407855 |
| Hoxa9 in the oviduct | mouse | Taylor et al. 1997, PMID:9408238 |

**Gaps:** HOXA7 is shown only for the rostral fetal tube, so it is left out
of the definition until it can be checked along the adult tube. GATA2,
ITGBL1 and CD36 were not searched. Negative markers for this population are
not in the tracker. Wang et al. 2015 has no PMID in Semantic Scholar; cited
by DOI.

```verdict
step: literature-check
date: 2026-12-14
verdict: supported for an anatomy-based term with no marker sentence; the
  lamina propria location and the abundance claim rest on human studies.
  HOXA7 has direct fetal support (rostral tube only) and is in the notes.
confidence: med
confidence_reason: the location of tubal stromal cells is described rather
  than mapped for this atlas's population; the markers rest on the atlas
  table, with only PDGFRA and fetal HOXA7 independently supported.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check HOXA7 and HOXA9 along the adult tube
  (fimbria, ampulla, isthmus), and check that the fetal label belongs here.
term: none (proposed new term "stromal cell of fallopian tube" under
  CL:0000499; interim CL:0000499 stromal cell)
class: new-term-needed
data: none (literature only)
versions: Asta Semantic Scholar MCP; OLS4 MCP
```
