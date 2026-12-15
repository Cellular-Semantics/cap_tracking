# 203_ocular-surface_venule-postcapillary: Venule_postCapillary

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3580/label/985775 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0002144` capillary endothelial cell |
| Tracker's proposed mapping | `CL:1000414` endothelial cell of venule |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | MMP1, PGF, F2RL3, SLC7A11, SERPINE1, CDH13, THBS1, RAI14, HMOX1, EIF4EBP1 |
| Canonical markers | RGCC, STC1 |
| Rationale | 80.4% VEnC from Shi dataset; majorclass annotated by PECAM1,celltype annotated by RGCC |
| Tracker evidence | triage signals: label name; expression |
| Tracker notes | reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T001: Venous side, not capillary: ACKR1 27%, SELE 35%, NR2F2 36%, no arterial markers (GJA5 0%, SEMA3G 0.2%); 98% of its cells sit in 3578's venous cluster CC_VenEndo. Strongly activated (MMP1 72%, SERPINE1 81%). RGCC (the authors' marker) is as common in Artery, so does not argue for capillary; CA4 absent. Sibling Venule_Sclera is already CL:1000414. Expression read from 3578 per cell (CAP services fail for 3580). |

## triage — 2026-12-09

From the coverage report (2026-11-30, section 4.3, "Vascular endothelium"
row) and CAP. All of datasets 3580 and 3578 are the current published copies
(cap-current-dataset). CAP feedback: none on this label in any of them.
The report notes Venule_postCapillary is mapped to capillary.
```verdict
step: triage
date: 2026-12-09
verdict: >-
  label name says post-capillary venule but CAP maps it to capillary endothelial cell; link current; no feedback
confidence: high
confidence_reason: CAP's version check and feedback read both succeeded
assumptions: none
next: mapping-check
next_reason: find the best existing term
data: none (CAP version check and feedback read, not saved)
versions: cap-current-dataset skill; cap-client 0.4.0 (cap feedback)
```

## mapping-check — 2026-12-09

Taking the label at face value: a post-capillary venule is a venule.
OLS4: `CL:1000414` endothelial cell of venule (child of blood vessel
endothelial cell) exists and is current. Its children are the high
endothelial venule cell (cuboidal, lymphoid tissue; not this) and
`CL:0008040` squamous endothelial cell of venule. `CL:4047030` pre-venule
capillary cell (capillary-to-venule transition, under capillary) was
considered; the label names the venule side, so `CL:1000414` fits better.
The sibling label Venule_Sclera is already mapped to `CL:1000414`.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  mis-mapping; endothelial cell of venule (CL:1000414) fits the label; capillary endothelial cell does not
confidence: med
confidence_reason: >-
  clear at face value, but the authors' own marker (RGCC) is usually a capillary marker, so the label needs checking
assumptions: annotation taken at face value
next: annotation-check
next_reason: >-
  RGCC as the authors' marker argues for capillary; check venule vs capillary markers
term: CL:1000414 endothelial cell of venule
class: mis-mapping
data: none (ontology queries only)
versions: OLS4 MCP
```

## annotation-check — 2026-12-09

CAP's expression and DE services fail for 3580 (server error from its
"embeddings" service, retried several times on 2026-12-09), while 3578
and 3581 work. 3578 is the same scRNA data with fetal samples added, so
expression was read per cell from 3578 and grouped by 3580's labels,
matching cells by barcode (32,865 of 3580's 33,262 endothelial cells
found; CAP's per-cell row numbers matched 3578's obs order 100%).

% of cells expressing:

| Gene | Venule_postCapillary | Venule_Sclera | Capillary | Artery | Lymphatic_Endo |
|---|---|---|---|---|---|
| ACKR1 (venule) | 27.0 | 75.2 | 11.5 | 1.6 | 0.8 |
| SELE (venule) | 34.6 | 63.9 | 8.8 | 9.7 | 1.2 |
| SELP (venule) | 10.7 | 29.3 | 2.0 | 1.7 | 0.2 |
| NR2F2 (vein) | 35.5 | 35.3 | 9.8 | 6.6 | 51.3 |
| GJA5 (artery) | 0.0 | 0.1 | 7.9 | 4.1 | 0.0 |
| SEMA3G (artery) | 0.2 | 0.4 | 22.6 | 25.6 | 0.1 |
| HEY1 (artery) | 9.9 | 5.0 | 27.3 | 61.6 | 20.5 |
| RGCC (authors') | 60.0 | 24.8 | 35.0 | 59.3 | 2.2 |
| CA4 (capillary) | 0.2 | 0.8 | 3.2 | 0.2 | 0.1 |
| MMP1 (activation) | 71.6 | 9.3 | 2.2 | 17.4 | 6.6 |
| SERPINE1 (activation) | 80.5 | 36.5 | 21.1 | 37.0 | 36.7 |

- Venous: venule and vein markers present, artery markers absent.
- 5,315 of its 5,379 cells sit in 3578's venous cluster CC_VenEndo
  (62 in Vascular Endothelium).
- RGCC is as common in Artery (59%), so it does not argue for capillary
  here; CA4 is absent.
- Strongly activated (MMP1, SERPINE1, STC1), with less ACKR1 than
  Venule_Sclera: an activated venular population.
- Not done: direct DE against Venule_Sclera (3580 DE down).
- Added later the same day, from 3580's full cell metadata: 1,625 of its
  5,407 cells (30%) come from the Shi study, whose tissue was dissociated
  for 16 hours (the other studies 2 hours or less). Long dissociation
  induces stress genes (van den Brink et al. 2017, Nature Methods,
  doi:10.1038/nmeth.4437), so the activation signature is at least partly
  technical: a state, not a separate type. Data:
  `reports/ocular-surface/raw/205_ocular-surface_capillary/obs_3580_full.parquet`.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  mis-mapping confirmed; venous markers (ACKR1, SELE, NR2F2) and no arterial ones, and 98% of its cells cluster with venous endothelium in 3578; endothelial cell of venule stands
confidence: med
confidence_reason: >-
  consistent marker and clustering evidence, but read via 3578 because 3580's services were down, and ACKR1 is lower than in Venule_Sclera
assumptions: >-
  cells match across 3578 and 3580 by barcode; detection percentages comparable across labels
next: literature-check
next_reason: cite ACKR1 as a venule marker before the CAP comment
term: CL:1000414 endothelial cell of venule
class: mis-mapping
data: >-
  reports/ocular-surface/raw/203_ocular-surface_venule-postcapillary/pct_3580labels_from_3578.csv, reports/ocular-surface/raw/203_ocular-surface_venule-postcapillary/expr_3578_percell.csv, reports/ocular-surface/raw/203_ocular-surface_venule-postcapillary/obs_3580.parquet
versions: cap-client 0.4.0 (cap expression --per-cell on 3578); h5ad-obs 0.3.1
```

## literature-check — 2026-12-09

- ACKR1 (DARC) marks venular endothelium: "DARC is truly a pan-venular
  marker" (Thiriot et al. 2017, BMC Biology, doi:10.1186/s12915-017-0381-7).
- Single-cell endothelial annotation commonly places ACKR1, SELE and SELP
  on post-capillary venules and RGCC, CA4 and PLVAP on capillaries
  (e.g. the adult human heart atlas, Litviňuková et al. 2020,
  doi:10.1038/s41586-020-2797-4: capillary EC enriched for RGCC and CA4;
  venous EC expressing NR2F2 and ACKR1).

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  mis-mapping; the markers that place these cells on the venous side are established venule markers in the literature
confidence: med
confidence_reason: >-
  marker meanings are well cited; the population is activated, which blurs zonation
assumptions: marker meanings from other tissues carry over to the ocular surface
next: stop
next_reason: CAP edit capillary to venule (draft-cap-comment)
term: CL:1000414 endothelial cell of venule
class: mis-mapping
data: >-
  none (literature search: Semantic Scholar via Asta)
versions: Asta Semantic Scholar MCP
```

## mapping-check — 2026-12-15

- CL has no term for postcapillary venule endothelium yet (OLS4, 2026-12-15:
  children of CL:1000414 endothelial cell of venule are the high endothelial
  venule, squamous venule and lymph node venule terms only).
- New-term request CL #3937, "endothelial cell of postcapillary venule"
  (https://github.com/obophenotype/cell-ontology/issues/3937), filed from the
  reproductive atlas, is not tissue-specific: it is defined by location
  (part_of postcapillary venule, UBERON:0035428) with ACKR1 and SELP as
  markers. It fits this label: the author's label names postcapillary
  venules, and the cells carry ACKR1 and SELE with no arterial markers
  (annotation-check above).
- As in the reproductive atlas, only the author's label places the cells in
  postcapillary venules; no spatial data. SELP not checked here.
- Comment posted on #3937 (2026-12-15) naming this label as a second atlas use.

```verdict
step: mapping-check
date: 2026-12-15
verdict: >-
  CAP edit to CL:1000414 stands for now; once CL #3937 is in a CL release, remap this label to the new postcapillary venule endothelial term
confidence: med
confidence_reason: >-
  the new term's definition fits the label and markers, but the postcapillary location rests on the author's label only
assumptions: annotation taken at face value for the postcapillary location
next: stop
next_reason: >-
  wait for #3937 to be added to CL, then a second CAP edit from CL:1000414 to the new term
term: CL:1000414 endothelial cell of venule
class: under-specific
data: none (ontology queries only)
versions: OLS4 MCP
```
