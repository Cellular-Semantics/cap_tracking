# 079_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial: glandular epithelial cell of endometrial basalis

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
| Markers | PAX8, SLC6A2, CDH2, CYP24A1, WIF1 |
| Rationale | Counterpart of the functionalis term; the basalis is the regenerative compartment retained through menstruation. PAX8/SLC6A2/CDH2/CYP24A1 distinguish it. |
| Tracker evidence | Atlas labels (3): L4:Epi_EndoGlandBas; L4:Epi_EndoGlandBas_WIF1; L3:Endometrial basalis glandular epithelial \| Current mappings: CL:0009084 glandular epithelial cell of endometrium (broad match) \| Location evidence: Epi_EndoGlandBas [Organ_part=Endometrium:0.99 Whole_Uterus:0.00] \|\| Epi_EndoGlandBas_WIF1 [Organ_part=Endometrium:0.85 Whole_Uterus:0.15] \|\| Endometrial basalis glandular epithelial [Organ_part=Endometrium:0.89 Whole_Uterus:0.10] |

## mapping-check — 2026-12-10

**Read as:** glandular epithelial cells of the basal layer (basalis) of the
human endometrium. This comes from the L3 label `Endometrial basalis
glandular epithelial` and the L4 labels `Epi_EndoGlandBas` and
`Epi_EndoGlandBas_WIF1`; the WIF1 label is read as a subset of the same
type. Annotation taken at face value; the atlas is not on CAP, so no
expression data was looked at.

**Searches** (OLS4, CL 2026-11-13):
- `endometrial basalis` in CL → UBERON:0022355 basal layer of endometrium
  and UBERON:0002450 decidua (imported); no cell term.
- `endometrial gland epithelial cell` in CL → CL:0009084, CL:0002656,
  CL:4030042; none names a layer.
- `endometrial epithelial progenitor cell` in CL → no CL term (only
  UBERON:0022355). So there is no progenitor term to use as a parent or a
  rival.
- Children of CL:0009084 → CL:0002656 and CL:4030042 only.

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0009084 | glandular epithelial cell of endometrium | is current | kept as the parent and interim mapping |
| CL:0002656 | glandular endometrial unciliated epithelial cell | under current | rejected: defined by histotroph secretion after ovulation, a functionalis role; the basalis does not take part in the secretory response |
| CL:4030042 | glandular endometrial multiciliated epithelial cell | under current | rejected: ciliated cells |

**Why this and not the nearest rival:** no existing term carries the
basalis location or its progenitor role. A layer-based term under
CL:0009084, part_of UBERON:0022355, covers all three labels and pairs with
the functionalis term (row 078, CL issue 3921).

**Against the tracker:** agree with class `new-term-needed` and the
proposed term "glandular epithelial cell of endometrial basalis". The term
should cover all basalis glandular epithelium, not only progenitors.

```verdict
step: mapping-check
date: 2026-12-10
verdict: new-term-needed; no CL term places a glandular epithelial cell in
  the basal layer of the endometrium, and CL has no endometrial epithelial
  progenitor term. CL:0009084 is the best existing term and the parent.
confidence: high
confidence_reason: lexical searches and the full child list of CL:0009084
  show no layer-specific or progenitor term; the UBERON layer term exists.
assumptions: annotation taken at face value; the WIF1 label treated as a
  subset of the same type
next: literature-check
next_reason: >-
  A new-term request needs every step. The annotation check needs
  expression data, and this atlas is not on CAP yet; the user decided
  (CL 3903, round 1) to request anatomy-defined terms now and add markers
  later, so the literature check runs first and the annotation check waits.
term: none (proposed new term "glandular epithelial cell of endometrial
  basalis"; interim CL:0009084 glandular epithelial cell of endometrium)
class: new-term-needed
data: none (ontology queries only)
versions: OLS4 MCP, CL 2026-11-13
```

## literature-check — 2026-12-10

Run ahead of the annotation check, which waits for the atlas to reach CAP.
It backs the definition in `cl_term_requests/079_..._ntr.md` (not yet
filed).

**Claims and their support** (all human):

| Claim | Evidence | Reference |
|---|---|---|
| Cells are in the basalis glands | smFISH + Visium place SOX9 basalis (CDH2+) cells in the basalis glands (rank 1); immunostaining | Marečková et al. 2024, PMID:39198675; Valentijn et al. 2013, PMID:23847113; Nguyen et al. 2017, PMID:29040564 |
| Glands form a horizontal branching network next to the myometrium | 3D histological reconstruction (rank 1) | Tempest et al. 2020, PMID:32476144 |
| Retained at menstruation | review | Cousins et al. 2022, PMID:36304009 |
| Hold the progenitors the functionalis glands regrow from | mtDNA lineage tracing (rank 1); HECA | PMID:32476144; PMID:39198675 |
| Nuclear SOX9 and SSEA-1 | immunostaining of basal glands | PMID:23847113; PMID:36304009 |
| CDH2 at the gland bases | immunostaining, clonogenic assays | PMID:29040564 |

**Within-gland range:** N-cadherin+ SSEA-1− cells at the deep bases, and
N-cadherin− SSEA-1+ nuclear SOX9+ cells nearer the junction (Nguyen 2017;
Cousins 2022). The definition gives CDH2 only to cells at the gland bases.

**Caveats:** SOX9 is also in proliferative functionalis glands, and HECA's
"SOX9 functionalis I" state also expresses CDH2, so the layer rests on
location. The atlas markers PAX8, SLC6A2, CYP24A1 and WIF1 found no
published support as basalis markers in snippet searches of HECA,
Garcia-Alonso 2021 and Fitzgerald 2026 (PMID:42276064). Fitzgerald also
notes that biopsies rarely reach the deep basalis, so the CDH2+ cells are
under-sampled in most single-cell atlases.

```verdict
step: literature-check
date: 2026-12-10
verdict: supported; every claim in the 079 draft definition (location,
  gland architecture, retention, progenitor role, SOX9, SSEA-1 and CDH2) has
  published human evidence. The atlas's own markers are not supported and
  are left out.
confidence: high
confidence_reason: location and lineage rest on smFISH, Visium, 3D histology
  and lineage tracing in human tissue; each was checked in the paper text
  with ASTA snippet search. Retention at menstruation rests on a review.
assumptions: annotation taken at face value; atlas markers not checked
  against atlas expression
next: annotation-check
next_reason: >-
  When the atlas is on CAP, check SOX9 and CDH2 in the three labels, see
  whether WIF1 marks a deep-basalis (CDH2+) subset, and test PAX8, SLC6A2
  and CYP24A1 against the functionalis labels.
term: none (proposed new term "glandular epithelial cell of endometrial
  basalis"; interim CL:0009084)
class: new-term-needed
data: none (literature only; ASTA searches listed in the NTR draft)
versions: Asta Semantic Scholar MCP; OLS4 MCP, CL 2026-11-13
```


## Follow-up — 2026-12-17

CL issue #3970 (https://github.com/obophenotype/cell-ontology/issues/3970),
filed by Maria from
`cl_term_requests/078_079_endometrial-gland-layer-terms_followup.md`:
text-definition fix for both layer terms. Because CL:0020148 and CL:0020153
are defined by location only, they also cover ciliated gland cells
(CL:4030042 is under the same parent, CL:0009084). The marker sentences
describe the non-ciliated cells, so they now start "In humans, the
non-ciliated cells express ...". It also proposes an optional comment on
CL:0002656 pointing to the layer terms. Recorded with `add-cl-change`.
No new verdict: this changes wording only, not the term or the mapping.

CL #3970 closed (completed) on 2026-12-17 by CL PR #3971
(https://github.com/obophenotype/cell-ontology/pull/3971), merged the same
day. Checked in CL master cl-edit.owl: both layer terms now read "In
humans, the non-ciliated cells express ...", and CL:0002656 has the
optional comment pointing to CL:0020148 and CL:0020153. Ticket state
refreshed with `sync-tickets`.
