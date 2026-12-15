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

## literature-check — 2026-12-10

Run ahead of the annotation check, which the mapping-check named next. That
needs expression data, and the atlas is not on CAP yet; the user decided
(CL 3903, round 1) to request anatomy-defined terms now and add markers
later. Backs the draft in `cl_term_requests/090_..._ntr.md`.

**Parent choice** (left open by the mapping-check): stromal cell
(CL:0000499), not fibroblast. CL's other organ stroma terms in the female
reproductive tract and prostate are direct children of CL:0000499
(CL:0002132 ovary, CL:0002255 endometrium, CL:0002622 prostate). The NTR
offers fibroblast as an alternative for CL editors. Label "stromal cell of
cervix" follows CL:0002535 epithelial cell of cervix. A re-check in OLS4
(2026-12-10) still finds no cervical stromal term; UBERON has no cervical
stroma term, so the logical definition uses UBERON:0000002 uterine cervix.

**Atlas Supplementary Table 2** (Cohen et al. 2026,
doi:10.64898/2026.06.10.731198): `Mesen_CervixFibs`, L3 "Cervix stroma",
positive PDGFRA, DCN, HOXA13, GATA2; negative RERGL, MCAM, MYH11, FOXF1.
`Mesen_CervixFib_Fetal` is under the same L3, with no markers. Vaginal
stroma in the same table is FOXF1+ and HOXA13−.

| Claim | Evidence | Reference |
|---|---|---|
| Part of the uterine cervix | atlas organ-part split only (rank 4); no spatial study found | atlas |
| Main cell of a collagen-rich stroma that remodels in pregnancy | reviews (human) | Shi et al. 2020, PMID:32549767; Tantengco and Menon 2020, PMID:33049595 |
| PDGFRA, DCN, HOXA13 | atlas annotation; left out of the definition (Maria, 2026-12-10) | doi:10.64898/2026.06.10.731198 |
| HOXA13 as the cervical positional marker | NOT supported: Taylor et al. 1997 (abstract only; full text unreachable) put adult Hoxa11 in uterus and cervix and Hoxa13 in the upper vagina, same pattern stated for human; later reviews say cervix and vagina | Taylor et al. 1997, PMID:9408238; Cunha et al. 2017, PMID:29053991 |

**Gaps:** no single-cell or spatial study of healthy human cervical stroma
was found in ASTA. GATA2 was not searched for in the literature and is left out. The
atlas's HOXA13+ cervix / HOXA13− vagina pattern is the reverse of Taylor
et al. 1997 (Hoxa13 in the upper vagina); the HOXA13 marker is provisional
and flagged for the vaginal request.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported for an anatomy-based term with no marker sentence; the
  location and function claims rest on human reviews. Markers are left out
  until the annotation check (HOXA13 conflicts with Taylor et al. 1997).
confidence: med
confidence_reason: no primary single-cell or spatial study of human cervical
  stroma was found; the HOXA13 marker rests on the atlas table alone, and
  Taylor et al. 1997 (abstract) places Hoxa13 in the upper vagina, not the
  cervix.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check PDGFRA, DCN and HOXA13 against the
  vaginal and uterine stroma labels, test FOXF1 as the cervix-vagina
  separator, and check that the fetal label belongs here.
term: none (proposed new term "stromal cell of cervix" under CL:0000499;
  interim CL:0000499 stromal cell)
class: new-term-needed
data: none (literature and atlas Supplementary Table 2 only)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```

## Note — 2026-12-10: Uberon request

Filed as CL #3925 on 2026-12-10. Uberon has no cervical stroma term, so the
logical definition uses part_of UBERON:0000002 uterine cervix. Maria filed
obophenotype/uberon#3833 "stroma of uterine cervix" the same day (precedent:
endometrial stroma UBERON:0002337, ovary stroma UBERON:0006960, prostate
gland stroma UBERON:0004184). When it gets an id, the CL term's logical
definition can move to part_of that term, as CL:0002255 does with endometrial
stroma. The cervical smooth muscle request (094) can use it too.
