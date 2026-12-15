# 094_human-reproductive-system-cell-atlas_cervical-smooth-muscle-cell: cervical smooth muscle cell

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
| Rationale | CL has uterine (CL:0002601) and fallopian tube (CL:4052022) smooth muscle but nothing cervical or vaginal. |
| Tracker evidence | Atlas labels (2): L4:Mesen_CervixVaginaSMCs_Fetal; L3:Cervix Smooth muscle cell \| Current mappings: - ; CL:0000192 smooth muscle cell (broad match; ungraded) \| Location evidence: Mesen_CervixVaginaSMCs_Fetal [Organ_part=cervix, vagina:0.55 uterus:0.17] \|\| Cervix Smooth muscle cell [Organ_part=cervix, vagina:0.55 uterus:0.17] |

## mapping-check — 2026-12-10

**Read as:** smooth muscle cells of the uterine cervix, from the L3 label
`Cervix Smooth muscle cell`. Its only L4 population is
`Mesen_CervixVaginaSMCs_Fetal`, "Fetal cervicovaginal smooth muscle" in the
atlas's Supplementary Table 2 (no markers), 55% from "cervix, vagina"
samples. The atlas's adult smooth muscle is one pooled population
(`Mesen_SMCs`, "Smooth muscles"), not split by organ. So the atlas evidence
for a cervical smooth muscle cell is a fetal population that may include
upper vaginal smooth muscle. Annotation taken at face value otherwise.

**Searches** (OLS4, CL 2026-11-13): `smooth muscle cell of cervix` → 0
hits; no cervical or vaginal smooth muscle term. Organ series present:
CL:0002601 uterine smooth muscle cell ("A smooth muscle cell of the
uterus."), CL:4052022 fallopian tube smooth muscle cell. Neither is
obsolete.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000192 | smooth muscle cell | is current | kept as parent and interim mapping |
| CL:0002601 | uterine smooth muscle cell | under current | rejected: part of the uterus; the cervix is separate in UBERON (UBERON:0000002) |

**Decision (Maria, 2026-12-10):** request the anatomical term "smooth
muscle cell of cervix" now and note that the atlas population is fetal and
cervicovaginal; decide its mapping when the data is on CAP.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed for the anatomy; no CL term places a smooth muscle
  cell in the cervix. The atlas population that motivates it is fetal and
  cervicovaginal, so it may not map exactly to a cervix-only term.
confidence: med
confidence_reason: the CL gap is clear, but the only atlas evidence is a
  fetal population spanning cervix and vagina, with no markers.
assumptions: annotation taken at face value
next: literature-check
next_reason: >-
  A new-term request needs every step; the annotation check waits for the
  atlas to reach CAP (CL 3903, round 1, user's decision).
term: none (proposed new term "smooth muscle cell of cervix"; interim
  CL:0000192 smooth muscle cell)
class: new-term-needed
data: none (ontology queries and atlas Supplementary Table 2 only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Backs `cl_term_requests/094_..._ntr.md`.

| Claim | Evidence | Reference |
|---|---|---|
| Smooth muscle is 10–15% (0–45%) of the cervical stroma, scattered through it | review of histological studies, human | Nott et al. 2016, doi:10.1016/j.tria.2016.02.001 |
| Most abundant around the internal os, circumferential around the endocervical canal | histology/IHC, non-pregnant and pregnant human cervix | Vink et al. 2016, PMID:27166013 (as summarised in Vink et al. 2021); Vink et al. 2021, PMID:32700284 |
| α-SMA, SM22, calponin, oxytocin receptor | IHC, pregnant human cervix | PMID:32700284 |

No marker sentence: the atlas gives no markers for this population and the
IHC markers are generic smooth muscle markers.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; the anatomy-based definition (scattered in the stroma,
  concentrated and circumferential at the internal os) rests on human
  histology and immunohistochemistry.
confidence: med
confidence_reason: the location claims are well supported in human tissue,
  but Vink et al. 2016 was read only through Vink et al. 2021's summary, and
  the atlas population (fetal, cervicovaginal) is not yet checked.
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check whether Mesen_CervixVaginaSMCs_Fetal is
  cervical or cervicovaginal, how it differs from the lower vaginal fetal
  population, and whether the pooled adult smooth muscle can be split by
  organ.
term: none (proposed new term "smooth muscle cell of cervix" under
  CL:0000192; interim CL:0000192 smooth muscle cell)
class: new-term-needed
data: none (literature and atlas Supplementary Table 2 only)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```
