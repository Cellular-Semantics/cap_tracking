# 017_ocular-surface_limbus-sclera-fibroblasts-c1-c2: Limbus/Sclera Fibroblasts C1/C2

Evidence dossier, started 2026-12-07 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Current CL mapping | `CL:0000057` fibroblast |
| Tracker's proposed mapping | `CL:0000347` scleral cell / keratocyte |
| Tracker class | under-specific; needs-disambiguation |
| Action route | cap_comment |
| Tracker evidence | label pools limbus and sclera compartments |

## mapping-check — 2026-12-07

**Scope and version.** The tracker links this row to CAP project 565 with no
dataset or label ids. At Courtney's instruction (2026-12-07) this check uses
the current project **1077** (v3.0); `cap-current-dataset` confirmed datasets
3578, 3580 and 3581 are current. Labels were matched by labelset and name.
The stromal fibroblast family in 1077, `author_cell_type`:

| Dataset | Label | Label id | Cells | CAP mapping |
|---|---|---|---|---|
| 3580 (adult, all cells) | Limbus Fibroblasts | 985770 | 42,132 | CL:0002363 keratocyte |
| 3580 | Sclera Fibroblasts | 985795 | 9,288 | CL:0000057 fibroblast |
| 3580 | Limbus/Sclera Fibroblasts - C1 | 985784 | 33,033 | CL:0000057 fibroblast |
| 3580 | Limbus/Sclera Fibroblasts - C2 | 985796 | 42,047 | CL:0000057 fibroblast |
| 3578 (incl. fetal) | Limbus/Sclera Fibroblasts - C1 | 985653 | 108,407 | CL:0000057 fibroblast |
| 3578 | Limbus/Sclera Fibroblasts - C2 | 985636 | 63,313 | CL:0000057 fibroblast |
| 3581 (snRNA) | Limbus/Sclera Fibroblasts | 986067 | 1,179 | CL:0000057 fibroblast |

**Read as:** fibroblasts of the limbal stroma (corneo-scleral junction) and of
the sclera, from the label names; KERA, ALDH3A1 and MME (Limbus Fibroblasts)
and FBLN1, GSN and IGFBP5 (the rest) as CAP's canonical markers.

**Searches:** `exact` and `stemmed` (onto-query 0.4.0, OLS4 backend) on
scleral cell, scleral fibroblast, limbal fibroblast, limbal stromal cell,
limbal niche cell, limbal mesenchymal cell, stromal cell of limbus, corneal
stromal cell, corneal stromal stem cell (this session, plus the eye
fibroblast probes run for work item 201). Semantic search (OLS4 MCP,
`llama-embed-nemotron-8b_pca512`): "stromal fibroblast of the corneoscleral
limbus forming the limbal stem cell niche beneath limbal epithelial crypts",
and "fibroblast of the sclera of the eye" (work item 201). Uberon:
corneo-scleral junction UBERON:0006761 is part_of camera-type eye only — not
part of cornea or sclera; sclera UBERON:0001773; substantia propria of sclera
UBERON:0010295. `oq term` could not run (Ubergraph blocked); hierarchy read
from OLS4 ancestors.

| Candidate | Label | Relation to fibroblast | Outcome |
|---|---|---|---|
| CL:0000057 | fibroblast | is current (most labels) | kept for the mixed limbus/sclera labels |
| CL:0002363 | keratocyte | under neural crest derived fibroblast | rejected for Limbus Fibroblasts: defined as a cell of the corneal stroma; the limbus is not part of the cornea in Uberon |
| CL:0000347 | scleral cell | **not** under fibroblast (directly under cell; "A cell of the sclera of the eye") | rejected (tracker's proposal): a fibroblast mapped here loses its lineage, and it is wrong for the limbal cells |
| CL:0000005 | neural crest derived fibroblast | under fibroblast | possible genus, but asserts a lineage the labels don't test |
| CL:0002550 | fibroblast of the conjunctiva | under fibroblast | rejected: wrong tissue |
| CL:2000042 | embryonic fibroblast | under fibroblast | only for the fetal part of the 3578 labels (see work item 201) |

No CL term exists for a scleral fibroblast or a limbal (stromal)
fibroblast.

**Per label:**
- **Limbus Fibroblasts (3580):** mis-mapping on location — keratocyte is a
  corneal stroma cell; 88% of these cells come from corneo-scleral junction
  samples. Nearest correct existing term: fibroblast.
- **Sclera Fibroblasts (3580):** new-term-needed — "scleral fibroblast"
  (a fibroblast that is part of the sclera) is absent; fibroblast is the
  best existing term.
- **Limbus/Sclera Fibroblasts C1/C2 (all datasets) and 3581:** correct at
  fibroblast; the labels pool two compartments, so no location term fits.

**Against the tracker:** disagree with the proposal `CL:0000347 scleral cell
/ keratocyte`. Scleral cell is off the fibroblast branch and keratocyte is
the corneal term. Agree that the labels pool limbus and sclera.

```verdict
step: mapping-check
date: 2026-12-07
verdict: >-
  per label: Limbus Fibroblasts mis-mapped to keratocyte (limbus is not
  cornea); Sclera Fibroblasts needs a new term (scleral fibroblast, absent
  from CL); C1/C2 and the 3581 label correct at fibroblast. Tracker proposal
  CL:0000347 scleral cell is off the fibroblast branch
confidence: med
confidence_reason: >-
  lexical and semantic searches agree there is no scleral or limbal
  fibroblast term; Uberon limbus placement read from OLS4; oq term blocked
assumptions: annotation taken at face value; project 1077 used in place of 565
next: annotation-check
next_reason: >-
  a mis-mapping and a new-term candidate both need the annotation checked
term: none; proposed new term scleral fibroblast (fibroblast of sclera)
class: new-term-needed
data: none (ontology queries only)
versions: >-
  onto-mapping 0.5.0 (onto-query 0.4.0, OLS4 backend; Ubergraph blocked);
  OLS4 MCP llama-embed-nemotron-8b_pca512
```

## annotation-check — 2026-12-07

**Data:** obs of 3580 (577,857 cells) and 3578 via `remote-h5ad-obs`; 19-gene
detection in 3580 by label and tissue (`cap-gene-expression`); paired DE
between the five 3580 stromal labels, both directions (`cap-degs --vs`,
on-demand).

### Where the cells come from (3580 obs)

| Label | Cells | Tissue | Main studies |
|---|---|---|---|
| Limbus Fibroblasts | 42,132 | limbus 37,223; cornea 4,114; sclera 615 | chen_limbus 22,547; shi_GSE157474 14,689 |
| Sclera Fibroblasts | 9,288 | sclera 8,943 | chen_sclera 8,943 |
| C1 | 33,033 | limbus 19,631; sclera 9,185; cornea 3,488 | chen_limbus 20,081; chen_sclera 9,066 |
| C2 | 42,047 | sclera 27,552; limbus 9,485; cornea 4,894 | chen_sclera 27,537; chen_limbus 11,849 |
| Corneal Stromal Keratocytes | 103,738 | cornea 75,505; limbus 17,917 | chen_cornea 59,187 |

All five are adult (no fetal cells in 3580).

**The CAP rationales do not match the cells.** Tracing the original clusters
(`published_annotation`) in 3580:
- Limbus Fibroblasts' rationale says "97.7% corneal stromal stem cells
  (Lako adult)". That cluster went 1,305 of 1,313 to Corneal Stromal
  Keratocytes; 2 cells are here. This label actually holds 9,955 of the
  10,112 Shi "StC" cells.
- C1's rationale says "98.2% StC (Shi)". Only 57 StC cells are in C1.
- C2's rationale says "90.2% limbal fibroblasts (Lako adult)". That cluster
  went 322 to C1 and 60 to C2.
- The same label names mean different populations in 3578: there, C2 is the
  Shi StC label (98.8% StC) and C1 holds the fetal and Lako fibroblast
  clusters.

### Marker detection (3580, % of cells)

| Label | KERA | ALDH3A1 | ANGPTL7 | MME | FBLN1 | MYOC | CHI3L1 | MMP3 | CXCL8 | PTGS2 | CD44 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Corneal Stromal Keratocytes | 91.3 | 92.8 | 97.2 | 69.6 | 16.2 | 50.4 | 0.9 | 34.1 | 36.6 | 61.0 | 38.7 |
| Limbus Fibroblasts | 20.6 | 38.0 | 27.5 | 55.2 | 51.2 | 25.0 | 12.4 | 80.7 | 72.0 | 85.9 | 81.3 |
| C1 | 7.8 | 13.1 | 42.0 | 9.0 | 78.2 | 19.9 | 9.8 | 17.7 | 22.3 | 55.4 | 59.3 |
| C2 | 46.8 | 13.1 | 95.2 | 3.7 | 83.5 | 67.2 | 44.4 | 25.3 | 22.2 | 56.1 | 20.7 |
| Sclera Fibroblasts | 2.5 | 2.1 | 65.2 | 2.9 | 61.0 | 58.2 | 85.5 | 79.9 | 98.2 | 82.0 | 74.0 |

Within Limbus Fibroblasts, the 4,114 cornea-sampled cells are
keratocyte-like (KERA 70.0%, ALDH3A1 85.1%); the 37,223 limbus-sampled cells
are not (KERA 15.2%, ALDH3A1 33.2%).

### DE (score ranking unless noted)

- **Limbus Fibroblasts vs Corneal Stromal Keratocytes:** MMP3, CYP1B1, ISG20,
  MMP1, MEDAG, INHBA, MMP12, STC1; by logFC also IL11, IL33, CSF3. Keratocyte
  side: DCN, ANGPTL7, KERA, ALDH3A1, CHST6.
- **Limbus Fibroblasts vs Sclera Fibroblasts:** MME, ALDH3A1, KERA, and
  epithelial genes KRT17, KRT5, KRT14, KRT12, SFN (by logFC also CDH1, DSG1).
- **Sclera Fibroblasts vs Limbus Fibroblasts:** HSPA1A/B, CHI3L1, GADD45B,
  PENK, SCX, ARC. **vs C2:** CXCL8, IL6, CD55, S100A9, CSF3, LCN2.
- **C1 vs Limbus Fibroblasts:** FOS, COL1A1, LAMA2, ABCA8, CXCL12, OGN,
  OSR2; by logFC PI16, WIF1, ELN, MFAP5. **C1 vs C2:** IGFBP7, LEPR, CFD,
  VCAN, APOE, OSR2, SEMA3A; by logFC WIF1, TBX18, C7.
- **C2 vs C1:** ANGPTL7, ECRG4, PLA2G2A, MYOC, SAA1, CHI3L1, KERA, COL11A1.

### Reading

1. **The family splits by state as much as by place.** C1 and C2 each draw
   on both limbus and sclera samples. C1 is a quiescent FBLN1+ fibroblast
   (CXCL12, OSR2, PI16, LEPR). C2 is ANGPTL7+ MYOC+ and mostly scleral.
2. **Limbus Fibroblasts is an activated state, not keratocytes.** Its
   limbus-sampled cells lack the keratocyte genes (KERA 15%, ALDH3A1 33%,
   against ≥91% in keratocytes) and carry an inflammatory/matrix-remodelling
   programme (MMP3, MMP1, CXCL8, PTGS2, IL11, LIF, CSF3, CD44). It is mostly
   the Shi "StC" cells plus Chen limbus cells. It also carries some
   epithelial transcripts (KRT5/14/17) — possible doublets or ambient RNA.
   The 4,114 cornea-sampled cells look like keratocytes.
3. **Sclera Fibroblasts is scleral by sampling and also activated.** 96% of
   cells are from sclera samples; KERA 2.5%; CHI3L1 85.5% (a CAP marker for
   this label) and a strong stress/inflammatory signal (CXCL8 98%, MMP3 80%,
   HSPA1A/B, IL6).
4. **Activation may be partly technical.** Heat-shock and immediate-early
   genes (HSPA1A/B, FOS, GADD45B, ARC) can come from dissociation. That
   needs the literature or the source papers, not more DE.

**Consequence for the mapping-check verdicts:**
- Limbus Fibroblasts: the annotation itself is reasonable (limbal stromal
  fibroblasts, largely activated), but keratocyte is the wrong term — both
  location and markers say so. Map to fibroblast; corneal cells are a
  minority.
- Sclera Fibroblasts: a sound scleral fibroblast label by sampling; a
  scleral fibroblast term would fit it.
- C1/C2: fibroblast stays; they are states across two compartments.

```verdict
step: annotation-check
date: 2026-12-07
verdict: >-
  Limbus Fibroblasts are activated limbal stromal fibroblasts, not
  keratocytes (KERA 15%, ALDH3A1 33% in limbus-sampled cells; MMP3, CXCL8,
  IL11 high); Sclera Fibroblasts are scleral by sampling (96%); C1/C2 are
  fibroblast states spanning limbus and sclera. CAP rationales in 3580 do
  not match the cells, and C1/C2 mean different populations in 3578 and 3580
confidence: med
confidence_reason: >-
  obs, detection by tissue and paired DE agree; activation may be partly a
  dissociation effect; source papers for Shi and Chen not checked
assumptions: tissue of origin taken from obs sample metadata
next: literature-check
next_reason: >-
  a scleral fibroblast new-term request needs literature; check whether
  limbal fibroblasts are a recognised separate type
term: none; proposed new term scleral fibroblast (fibroblast of sclera)
class: new-term-needed
data: >-
  reports/ocular-surface/raw/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2/obs_3580.parquet,
  reports/ocular-surface/raw/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2/expression_3580.csv,
  reports/ocular-surface/raw/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2/degs3580_Limbus_Fibroblasts_vs_Corneal_Stromal_Keratocytes_.csv,
  reports/ocular-surface/raw/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2/degs3580_Limbus_Fibroblasts_vs_Sclera_Fibroblasts_.csv,
  reports/ocular-surface/raw/017_ocular-surface_limbus-sclera-fibroblasts-c1-c2/degs3580_Limbus_Sclera_Fibroblasts___C1_vs_Limbus_Sclera_Fibroblasts___C2_.csv,
  reports/ocular-surface/raw/200_ocular-surface_fetal-keratocytes/obs_3578.parquet
versions: >-
  cap-client 0.4.0 (cap-tools 0.4.1); h5ad-obs 0.3.1 (remote-h5ad-obs 0.3.3);
  CAP project 1077 v3.0, datasets 3578 and 3580
```

## literature-check — 2026-12-07

**Searches:** Europe PMC (Asta unavailable this session): limbal
stromal/niche/fibroblast with single-cell; "scleral fibroblast(s)" in human;
single-cell sclera fibroblast with limbus or cornea; the van Zyl anterior
segment atlases by title. Full text of van Zyl et al. 2022 (PMC9303934) and
Collin et al. 2021 (PMC8343164). CL tracker and OLS4: no scleral or limbal
fibroblast term (mapping-check).

### Findings

1. **"Scleral fibroblast" is an established cell type name.** A human
   single-nucleus atlas of the anterior segment identifies "scleral
   fibroblasts (TNXB, FBLN1)" [printed "TXNB"], "derived exclusively from
   the scleral and/or limbal component" of the corneoscleral wedge, distinct
   from "corneal stromal fibroblasts (KERA and MME)" (van Zyl et al. 2022,
   PNAS, doi:10.1073/pnas.2200914119, PMID 35858321, PMC9303934). The
   sister FibroX cluster is "transcriptomically similar to scleral
   fibroblasts". Human scleral fibroblasts are also the standard cell model
   in myopia research; recent examples include Tang et al. 2026 (Front
   Neurosci, doi:10.3389/fnins.2026.1896819, PMID 42639088) and Hua et al.
   (Cell Signal, doi:10.1016/j.cellsig.2026.112941, PMID 42854879).
2. **Limbal fibroblasts are described, but not as clearly separate from
   scleral ones.** Collin et al. 2021 define a "limbal fibroblasts" cluster
   with high FBLN1 under the limbal crypts by immunofluorescence, distinct
   from CD34+ keratocytes, and "limbal stromal keratocytes" marked by OGN
   (doi:10.1016/j.jtos.2021.03.010, PMID 33865984). "Limbal niche cells"
   are a cultured cell population in the stem-cell literature (e.g. Wang et
   al. 2026, Aging Cell, doi:10.1111/acel.70705, PMID 42712045). van Zyl et
   al. pool scleral and limbal stroma in one scleral fibroblast cluster.
3. **FBLN1 marks the scleral/limbal fibroblast, not the keratocyte,** in
   both atlases above — matching CAP's canonical FBLN1 for Sclera
   Fibroblasts and C1/C2, and its low detection in keratocytes (16.2%).

### Reading

- **A new-term request for "scleral fibroblast" is justified.** It is a
  named, location-defined fibroblast; CL already has the same pattern
  (fibroblast of the conjunctiva, optic choroid fibroblast); a human atlas
  defines it with markers; and CL's scleral cell (CL:0000347) is not under
  fibroblast, so nothing in CL currently says "fibroblast of the sclera".
  Proposed: is_a fibroblast (CL:0000057), part_of sclera (UBERON:0001773),
  probably also a subclass of scleral cell (CL:0000347).
- **A separate "limbal fibroblast" term is not yet justified.** One atlas
  names it; another pools it with scleral fibroblasts; in this CAP atlas the
  limbus and sclera cells do not separate cleanly (C1 and C2 each span both).
  Record as a possible later request.
- **CAP fixes needed:**
  1. Limbus Fibroblasts (3580): keratocyte → fibroblast (CL:0000057) now;
     revisit if a limbal fibroblast term is added.
  2. Sclera Fibroblasts (3580): fibroblast → scleral fibroblast once CL adds
     it; until then fibroblast stands.
  3. C1/C2 and the 3581 label: keep fibroblast (or scleral fibroblast for a
     clearly scleral label, which these are not).
  4. Data-quality note to CAP: the 3580 rationales are attached to the wrong
     labels, and C1/C2 mean different populations in 3578 and 3580.
- **The tracker's proposal (CL:0000347 scleral cell / keratocyte) should be
  dropped** in favour of the above.

```verdict
step: literature-check
date: 2026-12-07
verdict: >-
  file a new-term request for scleral fibroblast (fibroblast part_of sclera;
  van Zyl 2022 defines it, TNXB/FBLN1); no limbal fibroblast term yet. CAP
  edits: Limbus Fibroblasts keratocyte to fibroblast; Sclera Fibroblasts to
  the new term once it exists; C1/C2 stay fibroblast; report the mismatched
  3580 rationales
confidence: med
confidence_reason: >-
  scleral fibroblast is well attested in human tissue and culture; limbal
  vs scleral separation rests on two atlases that disagree; Asta was
  unavailable, so only Europe PMC was searched
assumptions: tissue of origin taken from obs; project 1077 in place of 565
next: stop
next_reason: >-
  curator decides on the scleral fibroblast request and the per-label CAP
  edits; the tracker row (one population on project 565) cannot hold these
  labels yet and needs new or relinked work items
term: none; proposed new term scleral fibroblast (fibroblast of sclera)
class: new-term-needed
data: none (literature only)
versions: Europe PMC REST search and full text; OLS4 MCP
```
