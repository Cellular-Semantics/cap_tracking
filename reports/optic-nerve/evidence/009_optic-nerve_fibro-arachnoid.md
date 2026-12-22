# 009_optic-nerve_fibro-arachnoid: Fibro_arachnoid

Evidence dossier, started 2026-12-22 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Optic nerve |
| Dataset(s) | 3591 |
| CAP link(s) | https://celltype.info/project/1080/dataset/3591/label/990274 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:4023058 / CL:4023097` mesothelial fibroblast of leptomeninx / arachnoid barrier cell (candidates) |
| Tracker class | under-specific |
| Action route | cap_comment |
| Markers | CEMIP, PKP2, BICC1 |
| Synonyms | arachnoid fibroblast cell |
| Rationale | A fibroblast sub cluster that expresses CEMIP and PKP2 |
| Tracker evidence | CEMIP, PKP2, BICC1 |

## mapping-check — 2026-12-22

**Read as:** a fibroblast of the arachnoid mater, from the label
`Fibro_arachnoid`, the author synonym "arachnoid fibroblast cell" and the
rationale ("a fibroblast sub cluster"). Tissue is the optic nerve, whose
sheath is covered by meninges continuous with the brain's. Markers CEMIP,
PKP2, BICC1 were read against definitions; none of them is named in any
candidate's definition or axioms.

**Searches:** `exact` and `stemmed` (OLS4) on "arachnoid fibroblast",
"fibroblast of arachnoid mater", "meningeal fibroblast", "leptomeningeal
fibroblast", "arachnoid cell", "fibroblast of optic nerve": only "arachnoid
cell" answered (CL:4023097 arachnoid barrier cell, CL:0002379 meningothelial
cell, plus mouse-only taxonomy terms). `alt-names` "leptomeninx" found
CL:4023058. Semantic search (OLS4, `harrier-oss-v1-27b_pca512`): "meningeal
fibroblast in the arachnoid layer, leptomeningeal fibroblast" returned
CL:4023058, CL:0000708, CL:4023051, CL:4023097, CL:0002379. The same query
worded about the optic nerve sheath on `llama-embed-nemotron-8b_pca512`
returned only unrelated organ fibroblasts. Confirmed with one `term` call
(Ubergraph, CL 2026-06-08); labels and parents match OLS4 (CL 2026-11-13).

| Candidate | Label | Relation to current | Outcome |
|---|---|---|---|
| CL:0000057 | fibroblast | is current | rejected: correct but too general |
| CL:4023054 | mesothelial fibroblast | under current | rejected: no location; CL:4023058 is the same with the leptomeninx |
| CL:4023058 | mesothelial fibroblast of the leptomeninx | under current | **chosen**: "a mesothelial fibroblast found in the leptomeninx" (arachnoid + pia); asserts nothing the row doesn't show |
| CL:4023097 | arachnoid barrier cell | under current (and under CL:4023058) | rejected for now: defined as the tight-junctioned barrier layer between CSF and dura; the row shows no barrier or tight-junction evidence, and the arachnoid also holds non-barrier fibroblasts |
| CL:4023051 | vascular leptomeningeal cell | under current (and under CL:4023058) | rejected: defined as localised on blood vessels; the row says nothing about vessels |
| CL:0000708 | leptomeningeal cell | other branch (not under fibroblast) | rejected: defined as covering the brain and making ECM for the choroid plexus; off the fibroblast branch |
| CL:0002379 | meningothelial cell | other branch (neurecto-epithelial) | rejected: an epithelial cell of the arachnoid villi, not a fibroblast |

**Why this and not the nearest rival:** CL:4023097 arachnoid barrier cell is
more specific, but it claims a tight-junction barrier layer the row gives no
evidence for; CL:4023058 claims only fibroblast + leptomeninx, which is what
the label says.

**Against the tracker:** agree with class `under-specific`. The proposal
named two candidates; this check picks CL:4023058. CL:4023097 stays possible
if an annotation-check finds barrier-layer markers.

```verdict
step: mapping-check
date: 2026-12-22
verdict: under-specific; CL:4023058 mesothelial fibroblast of the leptomeninx sits under the current CL:0000057 fibroblast
confidence: med
confidence_reason: label, synonym and rationale all say arachnoid fibroblast and the term fits; but the markers recorded do not appear in any candidate's definition, so the choice between the leptomeninx term and arachnoid barrier cell rests on the label alone
assumptions: annotation taken at face value
next: stop
next_reason: under-specific and the definition fits the label and tissue as recorded; CAP edit to CL:4023058. Escalate to annotation-check only if someone wants the more specific arachnoid barrier cell
term: CL:4023058 mesothelial fibroblast of the leptomeninx
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0; onto-query 0.4.0 (OLS4 CL 2026-11-13, Ubergraph CL 2026-06-08); OLS4 embedding harrier-oss-v1-27b_pca512 and llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-22

Run at the user's request, to test the mapping-check's open question:
are these cells arachnoid barrier cells (CL:4023097) or only "fibroblasts
of the leptomeninx" (CL:4023058)? Link checked current with
`cap-current-dataset` first (dataset 3591, project 1080, v2.0).

**obs context.** The author split the optic nerve fibroblasts by layer:
Fibro_arachnoid (32,368 cells), Fibro_dura (26,885), Fibro_pia (25,789),
plus Fibro_sclera, Fibro_perivascular, Fibro_lamina_cribrosa,
Fibro_RPEchoroid and Fibro_x. So "arachnoid" is a deliberate layer call,
made against dura and pia siblings in the same data.

**DE (CAP, `author_cell_type`).**
- vs all other cells (precomputed, by logFC): CEMIP, SLC16A12, SLC6A20,
  WNT16, KCNK2, SLC5A5, PKP2, SLC22A2, KCNT1, EYA2, SLC22A3, DSC3, ...,
  SLC22A8, SLC6A13, SLC22A6, TP63, GJB6, KLF5. Transporters and
  junction genes dominate.
- vs Fibro_pia (on-demand): arachnoid side has desmosome and gap-junction
  genes (DSC3, DSG2, DSP, GJB6, GJB2, PATJ) and transporters; pia side has
  the ECM-rich fibroblast set (PDGFRA, LUM, FBLN1, CXCL12, APOD, LAMA2).
- vs Fibro_dura (on-demand): arachnoid side has SLC22A6, SLC22A2,
  SLC6A13, TRPM3, CLDN11 (by score); dura side has SLC47A1, SLC4A4,
  KCNMA1, HSD17B2.

**Per-cell detection (% of cells, `cap-gene-expression`).**

| Gene | arachnoid | dura | pia | sclera | perivascular | Published as |
|---|---|---|---|---|---|---|
| SLC22A6 | 13.4 | 0.7 | 0.3 | 0.4 | 0.3 | arachnoid (Vinsland) |
| SLC22A2 | 15.7 | 0.7 | 0.2 | 0.3 | 0.1 | absent from inner dura (Vinsland) |
| SLC47A1 | 4.3 | 59.4 | 4.7 | 6.6 | 3.2 | dural border / inner dura (Betsholtz; Vinsland) |
| TRPM3 | 68.5 | 18.1 | 16.8 | 13.1 | 18.8 | human barrier-like Fibro_1b (Kearns) |
| CLDN11 | 70.3 | 29.6 | 44.8 | 15.6 | 41.0 | ABC and dural border (Betsholtz; Kearns) |
| PTGDS | 89.5 | 66.7 | 61.3 | 48.6 | 56.0 | arachnoid, but whole meninges (Kearns; Vinsland) |
| SLC7A2 | 66.3 | 75.1 | 22.3 | 38.4 | 16.8 | human barrier-like Fibro_1b (Kearns) |
| SLC6A13 | 50.0 | 7.2 | 6.2 | 1.6 | 2.1 | (top DE gene here; not checked in literature) |
| DSP | 31.7 | 24.6 | 1.7 | 1.6 | 6.4 | arachnoid cells (Abubaker review) |
| KLF5 | 21.6 | 44.5 | 1.8 | 5.2 | 3.2 | ABC (Betsholtz) |
| CDH1 | 5.8 | 8.6 | 0.5 | 0.6 | 0.3 | ABC (Betsholtz); also inner dura (Vinsland) |
| DPP4 | 3.1 | 1.0 | 0.1 | 2.9 | 0.1 | ABC (Betsholtz; Pietilä) |
| PROX1 | 2.0 | 2.1 | 2.2 | 2.2 | 2.1 | inner arachnoid (Betsholtz) |
| PPP1R1A | 0.2 | 0.3 | 0.1 | 0.1 | 0.3 | inner arachnoid (Betsholtz) |
| SIDT1 | 3.5 | 3.3 | 1.8 | 0.6 | 1.3 | inner arachnoid (Betsholtz) |
| LAMA1 | 1.4 | 4.9 | 14.8 | 4.9 | 12.9 | pia (Pietilä) |
| PDGFRA | 19.6 | 13.5 | 62.1 | 35.4 | 63.8 | ECM-rich fibroblast |
| COL1A1 | 18.6 | 25.2 | 23.2 | 25.2 | 43.4 | ECM |

**Reading.**
- It is arachnoid, not dura or pia: SLC22A6 and SLC22A2 are found only
  here; SLC47A1 (dura side of the barrier) is near background; the pia
  marker LAMA1 is lowest here.
- It is the outer (barrier) arachnoid, not the inner arachnoid: it matches
  the human barrier-like signature (TRPM3, CLDN11, PTGDS, SLC7A2), has
  desmosome and gap-junction genes and the lowest ECM genes (PDGFRA,
  COL1A1), and the inner arachnoid markers (PROX1, PPP1R1A, SIDT1) are at
  background in every group.
- Against: the two classic mouse ABC markers are low, CDH1 5.8% and DPP4
  3.1%, no higher than in the dura group. This may be single-nucleus
  3' detection or a human/mouse difference; it is not settled here.

**Overturns the mapping-check pick.** The mapping-check chose CL:4023058
because the row showed no barrier evidence. This check finds it: the
cells look like arachnoid barrier cells, the more specific CL:4023097
(which sits under CL:4023058, so CL:4023058 stays correct, only less
specific).

**Sources** (read as snippets via ASTA; claims to verify in a full
literature-check before anything leaves this repo):
- Betsholtz et al. 2024, *Nat Neurosci*, "Advances and controversies in
  meningeal biology", doi:10.1038/s41593-024-01701-8.
- Pietilä et al. 2023, *Neuron*, "Molecular anatomy of adult mouse
  leptomeninges", doi:10.1016/j.neuron.2023.09.002.
- Kearns et al. 2023, "Dissecting the human leptomeninges at single-cell
  resolution", PMC10624900.
- Vinsland et al., "Cell atlas of the developing human meninges reveals a
  dura-like nature of meningiomas", PMC13661240.
- Abubaker et al. 2024, "Characterization of primary human
  leptomeningeal cells in 2D culture", PMC10906397 (review section on DSP).

```verdict
step: annotation-check
date: 2026-12-22
verdict: >-
  The label is sound and more specific than the mapping-check assumed.
  Fibro_arachnoid matches outer-arachnoid barrier cells (arachnoid-only
  SLC22A6/SLC22A2, barrier-like TRPM3/CLDN11/PTGDS, junction genes, low ECM,
  no dura or inner-arachnoid markers), so CL:4023097 arachnoid barrier cell
  fits better than CL:4023058; CDH1 and DPP4 are low
confidence: med
confidence_reason: >-
  several independent marker sets agree against same-dataset siblings,
  but the two classic mouse ABC markers (CDH1, DPP4) are barely detected
  and the marker sources were read as snippets only
assumptions: marker meanings from the cited papers, read as snippets
next: stop
next_reason: >-
  curator decision on switching the proposal from CL:4023058 to CL:4023097
  (record with accept-proposal); a CAP edit only, no new term, so a full
  literature-check is needed only if the switch goes in feedback to the authors
term: CL:4023097 arachnoid barrier cell
class: under-specific
data: >-
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/degs_vs_rest_lfc.json,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/degs_Fibro_arachnoid_vs_Fibro_dura.json,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/degs_Fibro_dura_vs_Fibro_arachnoid.json,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/degs_Fibro_arachnoid_vs_Fibro_pia.json,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/degs_Fibro_pia_vs_Fibro_arachnoid.json,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/expr_panel.json,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/expr_panel2.json
versions: cap-client 0.4.0 (cap-tools 0.4.1); CAP DE seed 42
```

## annotation-check — 2026-12-22 (per-cell follow-up)

Run after Courtney's comment on #110: transporter genes are detected in
only 9–50% of cells, so the group might be arachnoid barrier cells mixed
with other arachnoid fibroblasts, which would favour CL:4023058. The test
here is per cell rather than per gene: does Fibro_arachnoid contain a
subgroup with none of the arachnoid genes that looks like an ECM-rich
fibroblast? Fibro_pia is the comparison.

Genes: arachnoid set TRPM3, SLC22A6, SLC22A2, SLC6A13, DSP (the genes
that separate arachnoid from the dura and pia groups above); ECM set
PDGFRA, COL1A1, LAMA2; plus CLDN11. Detected = value > 0.

| | Fibro_arachnoid (32,368) | Fibro_pia (25,789) |
|---|---|---|
| ≥1 arachnoid gene | 83.8% | 23.1% |
| ≥2 arachnoid genes | 55.5% | 2.0% |
| ≥3 arachnoid genes | 27.6% | 0.1% |
| No arachnoid gene | 16.2% | 76.9% |
| No arachnoid gene **and** ≥2 ECM genes | 3.7% | 50.6% |

The 16.2% of arachnoid cells with no arachnoid gene are not a hidden
ECM-rich fibroblast group. On the genes they were *not* selected on, they
show less, not more: ≥2 ECM genes in 23.0% (vs 29.4% of the
arachnoid-positive cells, and 65.8% of arachnoid-negative pia cells);
CLDN11 in 58.0% (vs 72.7%). They look like nuclei where fewer transcripts
were captured, which fits partial detection in single-nucleus 3' data.
The pia-like profile (no arachnoid gene, ≥2 ECM genes) is 3.7% of the
arachnoid group against 50.6% of pia.

**Reading.** The per-cell data do not support a mixed group. Most cells
carry the arachnoid signature, and the cells that don't are low-detection
rather than a second cell type. This answers the specific concern raised,
not every possible one: a second cell type with low transcript capture
could still hide in the negative 16%, and nine genes are not a
subclustering. The earlier caveat stands: CDH1 and DPP4 are barely
detected.

```verdict
step: annotation-check
date: 2026-12-22
verdict: >-
  No evidence that Fibro_arachnoid mixes barrier cells with another
  fibroblast type. 83.8% of cells express at least one arachnoid gene (pia
  23.1%), and the rest detect fewer genes overall rather than showing an
  ECM-rich profile (pia-like cells 3.7% vs 50.6% in pia). CL:4023097
  arachnoid barrier cell stands
confidence: med
confidence_reason: >-
  clear separation from pia on a per-cell test, but nine genes only, no
  subclustering, and CDH1 and DPP4 still barely detected
assumptions: marker meanings from the cited papers, read as snippets
next: stop
next_reason: >-
  keep the CL:4023097 proposal; a full literature-check is needed before
  this goes to the atlas authors or CL
term: CL:4023097 arachnoid barrier cell
class: under-specific
data: >-
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/percell_arachnoid_pia.csv,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/expr_panel3.json
versions: cap-client 0.4.0 (cap-tools 0.4.1)
```

## annotation-check — 2026-12-22 (review of the barrier-cell call)

**Why this section.** Courtney (ct31-sanger) reviewed the
literature on issue #110 (comment 7951501633). She argued that the evidence
shows Fibro_arachnoid is barrier-like, but not that the whole group is
arachnoid barrier cells. This section weighs that against the checks above.

**Points that stand after the per-cell check:**

- CDH1 and DPP4, the genes that set barrier cells apart from other
  arachnoid cells in mouse, are barely detected (5.8% and 3.1%).
- The only human study we rely on calls its matching cells
  "barrier-like", not barrier cells.
- CL:4023097 is defined (OLS4) as "a mesothelial fibroblast of the
  arachnoid barrier layer", the tight-junctioned layer between the
  cerebrospinal fluid and the dura. A group labelled only "arachnoid", in
  an atlas that splits dura, arachnoid and pia, may also hold arachnoid
  cells outside that layer. Nothing in our data separates them, and a
  gene panel cannot settle where in the tissue the cells sit.
- The per-cell check answers the "minority of cells" point only in part:
  84% of cells carry at least one of five arachnoid genes, but 55% carry
  two or more. Reading the negative 16% as low-capture nuclei is an
  interpretation, not a proof.

**Not weighed here:** the suggestion that dural border cells sit in
Fibro_dura. It does not change what Fibro_arachnoid is, and it needs the
literature to check.

**Decision.** Go back to CL:4023058 mesothelial fibroblast of the
leptomeninx. It is correct whether the group is all barrier cells, partly
barrier cells, or another arachnoid fibroblast. CL:4023097 sits under it,
so the cost is one level of detail. Ask the atlas authors whether tissue
images place Fibro_arachnoid at the barrier layer; if they do, revisit
CL:4023097.

```verdict
step: annotation-check
date: 2026-12-22
verdict: >-
  Fibro_arachnoid is barrier-like but not shown to be wholly arachnoid
  barrier cells: CDH1 and DPP4 are barely detected, the human evidence says
  "barrier-like", and the data cannot place the cells in the barrier layer.
  Go back to CL:4023058 mesothelial fibroblast of the leptomeninx, under the
  current mapping
confidence: med
confidence_reason: >-
  CL:4023058 is safe whatever the mix; CL:4023097 remains likely but needs
  tissue location or barrier-specific markers to support it
assumptions: marker meanings from the cited papers and the #110 review, read as snippets
next: stop
next_reason: >-
  file the CAP edit to CL:4023058; ask the atlas authors about tissue
  location before any move to CL:4023097
term: CL:4023058 mesothelial fibroblast of the leptomeninx
class: under-specific
data: >-
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/percell_arachnoid_pia.csv,
  reports/optic-nerve/raw/009_optic-nerve_fibro-arachnoid/expr_panel3.json
versions: cap-client 0.4.0 (cap-tools 0.4.1)
```
