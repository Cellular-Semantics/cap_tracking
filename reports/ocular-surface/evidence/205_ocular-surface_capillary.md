# 205_ocular-surface_capillary: Capillary

Evidence dossier, started 2026-12-09 from the tracker row. One
section per investigation step, each ending in a `verdict` block.

## The row as recorded in the tracker

| Field | Value |
|---|---|
| Atlas | Ocular surface |
| Dataset(s) | 3580 |
| CAP link(s) | https://celltype.info/project/1077/dataset/3580/label/985787 |
| Labelset | author_cell_type |
| Current CL mapping | `CL:1000413` endothelial cell of artery |
| Tracker's proposed mapping | `CL:0002144` capillary endothelial cell |
| Tracker class | mis-mapping |
| Action route | cap_comment |
| Markers | ARL15, SRGN, PTPRG, SOS1, ADGRF5, RAMP2, EFNB2, PLPP1, RASGRF2, PODXL |
| Canonical markers | HEY1, IGFBP3 |
| Synonyms | arterial endothelial cell |
| Rationale | 14.9% VEnC from Shi dataset; 14.5% blood vessels from Lako adult dataset; majorclass annotated by PECAM1,celltype annotated by HEY1 |
| Tracker evidence | triage signals: label name; same term and markers as sibling Artery |
| Tracker notes | reports/triage/2026-12-09_ocular-surface-vascular-endothelium.candidates.tsv T003: Mapped to the same term and canonical markers (HEY1, IGFBP3) as its sibling Artery, which looks like a copy. Expression is between artery and venule: arterial markers lower than Artery (HEY1 27% vs 62%, IGFBP3 38% vs 65%), ACKR1 low (12%); its cells split between 3578's arterial-capillary cluster (2,449) and venous cluster (2,873). Face value: capillary endothelial cell. |

## triage — 2026-12-09

From the coverage report (2026-11-30, section 4.3, "Vascular endothelium"
row) and CAP. All of datasets 3580 and 3578 are the current published copies
(cap-current-dataset). CAP feedback: none on this label in any of them.
Found while checking the vascular endothelium row: Capillary is mapped to endothelial cell of artery, with the same canonical markers (HEY1, IGFBP3) as its sibling Artery.
```verdict
step: triage
date: 2026-12-09
verdict: >-
  label named Capillary is mapped to endothelial cell of artery, identical to its sibling Artery in term and canonical markers; link current; no feedback
confidence: high
confidence_reason: CAP's version check and feedback read both succeeded
assumptions: none
next: mapping-check
next_reason: check the face-value term
data: none (CAP version check and feedback read, not saved)
versions: cap-current-dataset skill; cap-client 0.4.0 (cap feedback)
```

## mapping-check — 2026-12-09

At face value a capillary endothelial cell: `CL:0002144` exists and is
current (under microvascular endothelial cell). Artery is wrong for a
label named Capillary.

```verdict
step: mapping-check
date: 2026-12-09
verdict: >-
  mis-mapping; capillary endothelial cell (CL:0002144) at face value, not endothelial cell of artery
confidence: med
confidence_reason: >-
  identical term and markers to Artery suggest a copy error, but the authors may have meant arterial capillaries
assumptions: annotation taken at face value
next: annotation-check
next_reason: check whether the cells look arterial or capillary
term: CL:0002144 capillary endothelial cell
class: mis-mapping
data: none (ontology queries only)
versions: OLS4 MCP
```

## annotation-check — 2026-12-09

Expression first read per cell from 3578 (CAP's services failed for 3580
in the morning); CAP's DE for 3580 worked again in the afternoon and was
run directly. An earlier version of this section said "not arterial"
from HEY1 and IGFBP3 alone; the fuller panel below corrects that.

**Copied annotation.** In 3580's metadata, Capillary and Artery carry
identical annotation: CL term, synonym ("arterial endothelial cell"), all
10 marker genes in the same order, canonical markers (HEY1, IGFBP3) and
rationale text, word for word. Two clusters cannot give the same computed
markers, so Capillary's block was copied from Artery's. In the earlier
annotation (`celltype_legency` in obs), most Artery cells (1,057 of 1,211)
and 2,449 Capillary cells were one cluster, Vascular Endothelium; the rest
of Capillary (2,873) came from CC_VenEndo. The new labels were probably
annotated by copying Artery's row.

% of cells expressing (via 3578):

| Gene | Artery | Capillary | Venule_postCapillary | Venule_Sclera |
|---|---|---|---|---|
| HEY1 | 61.6 | 27.3 | 9.9 | 5.0 |
| IGFBP3 | 65.2 | 38.4 | 12.3 | 4.5 |
| EFNB2 | 67.1 | 49.6 | 18.3 | 36.6 |
| SEMA3G | 25.6 | 22.6 | 0.2 | 0.4 |
| GJA5 | 4.1 | 7.9 | 0.0 | 0.1 |
| CA4 | 0.2 | 3.2 | 0.2 | 0.8 |
| CD36 | 0.8 | 6.4 | 1.1 | 3.8 |
| ACKR1 | 1.6 | 11.5 | 27.0 | 75.2 |

CAP DE in 3580 (`--vs`, logFC with score > 3, or by score):

- Capillary vs Venule_Sclera: FBLN5, SEMA3G, IGFBP3, PRDM16, GJA4, HEY1;
  by score ARL15, CXCL12, IGFBP3, BTNL9, HEY1, GJA4, SEMA3G. Arterial side
  of the microvasculature.
- Capillary vs Artery: ACKR1, NOSTRIN, CXCL12, RAMP3, COL15A1, VWF, BTNL9;
  by score SPARCL1, TIMP3, KLF2, TXNIP, LDB2, FOS, VWF, CXCL12, BTNL9.
- Artery vs Capillary: HMOX1, KCNK1, IL13RA2, SLC7A11, MMP1, CXCL8,
  CYP1A1, STC1, ESM1; by score FTH1, FTL, HMOX1, TXNRD1, ANGPT2. Stress and
  activation genes, not artery identity genes.

**Metadata (3580 obs).** The Shi study (16-hour dissociation; the others
2 hours or less) gives 18% of Artery (219 cells) but 2% of Capillary
(115). Artery also has about three times Capillary's reads (median UMIs
7,450 vs 2,302). Capillary comes from 41 of 42 donors (no donor over 17%);
Artery from 32 (one donor 23%).

**Reading.** Artery and Capillary are both arterial-side small-vessel
endothelium; the split between them is mostly activation (stress genes in
Artery), not artery versus capillary. Capillary is the resting form, with
CXCL12 and BTNL9. That fits capillary endothelial cell, the authors' own
name; endothelial cell of arteriole (`CL:1000412`) would fit as well, and
nothing here separates the two. Endothelial cell of artery (`CL:1000413`)
fits worst: in CL, arteriole endothelium is not under it, and the term
came with the copy.

```verdict
step: annotation-check
date: 2026-12-09
verdict: >-
  mis-mapping; resting arterial-side small-vessel endothelium (SEMA3G, GJA4,
  CXCL12, BTNL9 against venules; no stress genes against Artery), whose
  artery term was copied with the rest of Artery's annotation; capillary
  endothelial cell fits better
confidence: med
confidence_reason: >-
  copy evidence and DE agree; nothing separates capillary from arteriole,
  and no classic capillary marker is strong in this tissue
assumptions: >-
  cells match across 3578 and 3580 by barcode; detection percentages
  comparable across labels
next: literature-check
next_reason: cite the marker and dissociation claims made in the CAP comment
term: CL:0002144 capillary endothelial cell
class: mis-mapping
data: >-
  reports/ocular-surface/raw/205_ocular-surface_capillary/de_3580_Capillary_vs_Venule_Sclera.csv,
  reports/ocular-surface/raw/205_ocular-surface_capillary/de_3580_Capillary_vs_Artery.csv,
  reports/ocular-surface/raw/205_ocular-surface_capillary/de_3580_Artery_vs_Capillary.csv,
  reports/ocular-surface/raw/205_ocular-surface_capillary/obs_3580_full.parquet,
  reports/ocular-surface/raw/205_ocular-surface_capillary/pct_3580labels_from_3578.csv
versions: >-
  cap-client 0.4.0 (cap degs --vs on 3580, cap expression --per-cell on
  3578); h5ad-obs 0.3.1
```

## literature-check — 2026-12-09

- Long tissue dissociation induces stress-gene expression in single-cell
  data (van den Brink et al. 2017, Nature Methods,
  doi:10.1038/nmeth.4437), consistent with Artery's HMOX1/MMP1/STC1
  programme coming partly from the 16-hour Shi dissociation.
- In the adult human heart, capillary endothelium expresses RGCC and CA4,
  arterial endothelium SEMA3G, EFNB2 and DLL4, and venous endothelium
  NR2F2 and ACKR1; the paper notes gradual change along the
  arterio-venous axis (Litviňuková et al. 2020, Nature,
  doi:10.1038/s41586-020-2797-4).
  Here classic capillary markers are weak in every label, so the case
  rests on zonation (arterial side, not venous) and the copy, not on a
  positive capillary marker.

```verdict
step: literature-check
date: 2026-12-09
verdict: >-
  mis-mapping; the marker meanings and the dissociation effect used in the
  CAP comment are cited; capillary endothelial cell stands
confidence: med
confidence_reason: >-
  the cited claims hold; the cell-identity case still has no strong
  positive capillary marker
assumptions: marker meanings from other tissues carry over to the ocular surface
next: stop
next_reason: CAP refine filed 2026-12-09 (Courtney), recorded with mark-cap-done
term: CL:0002144 capillary endothelial cell
class: mis-mapping
data: reports/ocular-surface/raw/205_ocular-surface_capillary/feedback_3580_2026-12-09.json
versions: Asta Semantic Scholar MCP; cap-client 0.4.0 (cap feedback)
```
