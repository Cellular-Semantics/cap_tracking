# 091_human-reproductive-system-cell-atlas_vaginal-stromal-cell: vaginal stromal cell

Evidence dossier, started 2026-12-10 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0000499` stromal cell |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | PDGFRA, DCN, FOXF1, SRD5A2, FENDRR, GAP43 |
| Rationale | No CL term for vaginal stroma; currently the bare stromal cell term. PDGFRA/DCN/FOXF1. |
| Tracker evidence | Atlas labels (4): L4:Mesen_VaginaFibs; L4:Mesen_VaginaFibs_Upper_Fetal; L4:Mesen_VaginaFib_Lower_Fetal; L3:Vagina stroma \| Current mappings: CL:0000499 stromal cell (broad match) \| Location evidence: Mesen_VaginaFibs [Organ_part=Vagina:1.00 cervix:0.00] \|\| Mesen_VaginaFibs_Upper_Fetal [Organ_part=Vagina:0.55 uterus, cervix, vagina:0.27] \|\| Mesen_VaginaFib_Lower_Fetal [Organ_part=Gonad_and_extragonadal:0.96 Whole_tract:0.03] \|\| Vagina stroma [Organ_part=Vagina:0.58 uterus, cervix, vagina:0.21] |

## mapping-check — 2026-12-10

**Read as:** stromal fibroblasts of the vagina, adult and fetal. From the L3
label `Vagina stroma` and the L4 labels `Mesen_VaginaFibs` (adult, 100%
vagina by organ part), `Mesen_VaginaFib_Upper_Fetal` and
`Mesen_VaginaFib_Lower_Fetal` (spelling as in the atlas's Supplementary
Table 2). Upper and lower fetal vagina differ in origin (Müllerian and
urogenital sinus), but both are read as vaginal stroma. Annotation taken at
face value; the atlas is not on CAP.

**Searches** (OLS4, CL 2026-11-13):
- `vaginal stromal cell`, `vagina fibroblast` → 0 hits.
- Every CL term matching `vagina` / `vaginal` → only epithelial terms
  (CL:1001578 vagina squamous cell, CL:0000436 vaginal lubricant secreting
  cell) plus their generic parents.
- Children of CL:0000499 stromal cell (20) include organ stroma terms for
  ovary, endometrium, prostate, pancreas, thymus and bone marrow, none for
  the vagina.
- UBERON: UBERON:0000996 vagina; UBERON:0005205 lamina propria of vagina
  exists.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000499 | stromal cell | is current | kept as parent and interim mapping |
| CL:0000057 | fibroblast | under current | possible parent (labels say Fib); stromal cell chosen to match #3925 |
| CL:1001578 | vagina squamous cell | other branch | rejected: epithelial |

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed; no CL term places a stromal cell or fibroblast in
  the vagina. CL:0000499 stromal cell is the best existing term and the
  parent, as for stromal cell of cervix (CL 3925).
confidence: high
confidence_reason: lexical searches and the full list of CL vaginal terms
  and stromal-cell children show no vaginal stromal term.
assumptions: annotation taken at face value; upper and lower fetal labels
  read as states of one type
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1, user's decision).
term: none (proposed new term "stromal cell of vagina"; interim CL:0000499
  stromal cell)
class: new-term-needed
data: none (ontology queries only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Backs `cl_term_requests/091_..._ntr.md`. Maria's decisions (2026-12-10): no
marker sentence in the definition, as for cervical stroma; location
part_of UBERON:0000996 vagina, not lamina propria, because the atlas does
not state that its "Vagina stroma" excludes the adventitia (it does have a
separate "Vaginal Adventitial fibroblasts" population).

**Atlas Supplementary Table 2:** `Mesen_VaginaFibs` positive PDGFRA, DCN,
FOXF1; negative RERGL, MCAM, RGS5, HOXA13, EMX2. Fetal upper SRD5A2,
FENDRR; fetal lower SRD5A2, GAP43.

| Claim | Evidence | Reference |
|---|---|---|
| Part of the vagina | atlas organ-part split (rank 4) | atlas |
| Vaginal connective tissue is the lamina propria under the squamous epithelium and the adventitia outside the muscularis | histology, human | Hu et al. 2013, PMID:23915857 |
| FOXF1 in vaginal stroma | in situ hybridisation, fetal mouse only | Abler et al. 2011, PMID:21905163 |
| HOXA13 negative | contradicted: Taylor et al. 1997 (abstract) put Hoxa13 in the upper vagina, same pattern in human | PMID:9408238 |

**Gaps:** no study localising vaginal fibroblast subtypes in healthy human
tissue was found (one prolapse single-cell study, PMID:42939442, does not
localise them). The lower fetal label's location (96%
"Gonad_and_extragonadal" samples) needs checking.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported for an anatomy-based term with no marker sentence; the
  one location claim rests on human histology. Markers left out until the
  annotation check.
confidence: med
confidence_reason: the vaginal wall anatomy is well supported, but the
  atlas markers have weak or conflicting support (FOXF1 fetal mouse only;
  HOXA13 negative contradicts Taylor et al. 1997), and the cells' layer
  within the wall is not known.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, test FOXF1 and HOXA13 between the vaginal and
  cervical stroma labels, check whether the stroma is lamina propria (and
  so could use UBERON:0005205), and check the lower fetal label's samples.
term: none (proposed new term "stromal cell of vagina" under CL:0000499;
  interim CL:0000499 stromal cell)
class: new-term-needed
data: none (literature and atlas Supplementary Table 2 only)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```
