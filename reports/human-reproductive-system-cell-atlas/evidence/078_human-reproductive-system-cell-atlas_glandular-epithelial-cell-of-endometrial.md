# 078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial: glandular epithelial cell of endometrial functionalis

Evidence dossier, started 2026-12-10 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Human Reproductive System Cell Atlas |
| Current CL mapping | `CL:0009084` glandular epithelial cell of endometrium |
| Tracker's proposed mapping | — |
| Tracker class | new-term-needed |
| Action route | github_issue |
| Markers | SOX9, MMP7, TRH, IHH, MKI67, SPP1, S100P, SCGB2A2 |
| Rationale | CL has no basalis/functionalis distinction, which is why 14 annotations collapse onto CL:0009084. The functionalis/basalis split is the primary anatomical axis of endometrial epithelium and is shed and regenerated each cycle. |
| Tracker evidence | Atlas labels (8): L4:Epi_EndoGlandFun_Prof; L4:Epi_EndoGlandFun_Prof_Cyc; L4:Epi_EndoGlandFun_emSec; L4:Epi_EndoGlandFun_lProf; L4:Epi_EndoGlandFun_lSec; L4:Epi_EndoGlandFun_mSec; L4:Epi_EndoGlandFun_Menstr; L3:Endometrial functionalis glandular epithelia \| Current mappings: - ; CL:0009084 glandular epithelial cell of endometrium (broad match; ungraded) \| Location evidence: Epi_EndoGlandFun_Prof [Organ_part=Endometrium:0.97 Whole_Uterus:0.03] \|\| Epi_EndoGlandFun_Prof_Cyc [Organ_part=Endometrium:0.99 Whole_Uterus:0.01] \|\| Epi_EndoGlandFun_emSec [Organ_part=Endometrium:1.00 Whole_Uterus:0.00] \|\| Epi_EndoGlandFun_lProf [Tissue_ROI=Superficial_Endometrium:0.71 Endometrium:0.29] \|\| Epi_EndoGlandFun_lSec [Organ_part=Endometrium:1.00 Whole_Uterus:0.00] \|\| Epi_EndoGlandFun_mSec [Organ_part=Endometrium:0.97 Whole_Uterus:0.03] \|\| Epi_EndoGlandFun_Menstr [Organ_part=Mentrual fluid:0.97 Endometrium:0.03] \|\| Endometrial functionalis glandular epithelia [Organ_part=Endometrium:0.94 Mentrual fluid:0.04] |

## mapping-check — 2026-12-10

**Read as:** glandular epithelial cells of the functional layer
(functionalis) of the human endometrium, across the menstrual cycle. This
comes from the L3 label `Endometrial functionalis glandular epithelia` and
the seven L4 labels `Epi_EndoGlandFun_*`, whose suffixes are cycle phases
(Prof, Prof_Cyc, lProf, emSec, mSec, lSec, Menstr). The phases are read as
states of one cell type, not as separate types. Annotation taken at face
value; the atlas is not on CAP, so no expression data was looked at.

**Searches** (OLS4, CL 2026-11-13):
- `endometrial functionalis` in CL → only UBERON:0022356 functional layer
  of endometrium (imported into CL); no cell term.
- `endometrial gland epithelial cell` in CL → CL:0009084, CL:0002656,
  CL:4030042, plus UBERON:0022355. No term names a layer.
- Children of CL:0009084 glandular epithelial cell of endometrium →
  CL:0002656 glandular endometrial unciliated epithelial cell and CL:4030042
  glandular endometrial multiciliated epithelial cell. Neither is split by
  layer.
- `functional layer of endometrium` in UBERON → UBERON:0022356 (exists, not
  obsolete); its basalis counterpart is UBERON:0022355.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0009084 | glandular epithelial cell of endometrium | is current | kept as the parent and interim mapping |
| CL:0002656 | glandular endometrial unciliated epithelial cell | under current | rejected as the target: defined by histotroph secretion after ovulation, so it fits only the secretory-phase labels, and it carries no layer |
| CL:4030042 | glandular endometrial multiciliated epithelial cell | under current | rejected: ciliated cells, not this population |
| CL:0020142 | stromal cell of endometrial functionalis | other branch | rejected (stroma), but it sets the naming pattern; merged in CL (#3833), not yet released |

**Why this and not the nearest rival:** CL:0002656 is the closest
existing child, but it is defined by a secretory function, not by layer,
and would leave the proliferative and menstrual labels out. A layer-based
term under CL:0009084, part_of UBERON:0022356, covers all eight labels.

**Against the tracker:** agree with class `new-term-needed` and the
proposed term "glandular epithelial cell of endometrial functionalis".
Filed as CL #3921 on 2026-12-10.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed; no CL term places a glandular epithelial cell in
  the functional layer of the endometrium. CL:0009084 is the best existing
  term and the parent for the new one.
confidence: high
confidence_reason: lexical searches and the full child list of CL:0009084
  show no layer-specific term; the UBERON layer term exists for the logical
  definition.
assumptions: annotation taken at face value; cycle-phase L4 labels treated
  as states of one type
next: literature-check
next_reason: >-
  A new-term request needs every step. The annotation check needs
  expression data, and this atlas is not on CAP yet; the user decided
  (CL #3903, round 1) to request anatomy-defined terms now and add markers
  later, so the literature check runs first and the annotation check waits.
term: none (proposed new term "glandular epithelial cell of endometrial
  functionalis"; interim CL:0009084 glandular epithelial cell of endometrium)
class: new-term-needed
data: none (ontology queries only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Run ahead of the annotation check, which waits for the atlas to reach CAP
(see the mapping-check `next_reason`). It backs the definition in
`cl_term_requests/078_..._ntr.md`, which is the body of CL #3921.

**Claims and their support** (all human):

| Claim | Evidence | Reference |
|---|---|---|
| Cells are in the functionalis glands | Visium + smFISH map SOX9 functionalis and preGlandular states to the functionalis glands (rank 1) | Marečková et al. 2024, PMID:39198675; Garcia-Alonso et al. 2021, PMID:34857954 |
| Functionalis glands extend from the basalis glands towards the cavity | 3D histological reconstruction (rank 1) | Tempest et al. 2020, PMID:32476144; HECA |
| They are shed at menstruation | histology (rank 1) | PMID:32476144 |
| They regrow from the basalis glands | mtDNA lineage tracing (rank 1) | PMID:32476144 |
| SOX9 in the proliferative phase | scRNA-seq + Visium | PMID:34857954; PMID:39198675 |
| SCGB2A2 in secretory glandular epithelium | scRNA-seq, validated by IHC | PMID:34857954 |

**Atlas markers not used:** MKI67 (cycling only), SPP1 and S100P (not
checked in the literature), TRH and IHH (reported in basalis progenitors
too, Fitzgerald et al. 2026, PMID:42276064, and Garcia-Alonso 2021), MMP7.
SOX9 is also in the basalis, so the layer rests on location, not markers.

**Atlas location data** cannot separate functionalis from basalis: its ROIs
do not split the layers. The location rests on the published spatial work.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; every claim in the CL 3921 definition (location, shedding,
  regrowth from the basalis, SOX9 and SCGB2A2) has direct published human
  evidence.
confidence: high
confidence_reason: location and lineage rest on spatial transcriptomics,
  smFISH, 3D histology and lineage tracing, all human; each was checked in
  the paper text with ASTA snippet search.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check that the eight labels express SOX9 and
  SCGB2A2 by phase, and test the atlas markers for a better layer-specific
  set to add to the term.
term: none (requested as CL issue 3921 "glandular epithelial cell of endometrial
  functionalis"; interim CL:0009084)
class: new-term-needed
data: none (literature only; ASTA searches listed in the NTR draft)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```
