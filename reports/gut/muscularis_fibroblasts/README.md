# Muscularis Propria Fibroblasts in the HGCA v1 Stroma data: DE tables

Prepared 2026-12-22 for Josh De Sousa Casal, in answer to: "Do we have any
marker gene lists or something similar that I can take a look at?"

The tables are in `HGCA_stroma_MPF_DEGs.xlsx`. The first sheet lists every
comparison with its cell and donor counts.

## Data

- HGCA v1 – Stroma, CAP dataset 3545 (project 1070, CAP version 5.0):
  52,016 cells, 23 `hgca_celltype_v1` labels. We checked it was the current
  version on 2026-12-22.
  <https://celltype.info/project/1070/dataset/3545>
- "Muscularis Propria Fibroblasts" (MPF): 2,419 cells from 19 donors.

## Method

- Wilcoxon rank-sum test (scanpy 1.13) on the author-provided log-normalised
  expression. Genes detected in fewer than 5% of cells in both groups were
  dropped.
- Each sheet holds the top 100 genes by Wilcoxon score with adjusted p < 0.01.
  Positive log2FC means higher in group A. The full tables are available on
  request.
- `donor_frac_same_dir`: for the top 300 genes each way, this is the fraction
  of donors (those with at least 10 cells in both groups) where the gene
  changes in the same direction as in the pooled test. It shows whether a
  gene holds up across donors, not just in the pooled cells. Few donors have
  both MPF and a given sibling (6 to 19), so read it as a guide.
- This is a cell-level test, not a pseudobulk one. P-values are inflated, so
  rank by score and look at the detection percentages.

## Comparisons

| # | Comparison | Question it answers |
|---|---|---|
| 1 | Each fibroblast-family label vs the other fibroblast-family labels (S1, S2A, S2B, S3, MPF, myofibroblasts, MRC, FRC, mLTo) | All-vs-all: what marks each subtype within the fibroblasts |
| 1b | MPF vs every other stromal cell | MPF markers in the wider stroma (endothelium, pericytes, glia, SMC) |
| 2 | MPF vs S3, S1, S2A, S2B, myofibroblasts and SMC, pairwise, both directions | How MPF differ from each neighbour |
| 3a | Contractile (SMC + myofibroblasts + contractile pericytes) vs non-contractile fibroblasts (S1, S2A, S2B, S3, MPF) | Contractile vs non-contractile |
| 3b | MPF vs S1 + S2A + S2B + S3 | MPF vs the rest of the S1/S2/S3 scheme |
| 4a | MPF from samples that include muscularis vs MPF from samples that do not | Are biopsy-derived MPF the same cells? |
| 4b, 4c | MPF vs S3, within samples with muscularis (4b) and without (4c) | Does the MPF–S3 split hold in both kinds of sample? |
| 5 | Cell counts by study, collection method, radial layer, tissue | Where MPF come from |
| 6 | Gene panel: % of cells expressing (mean log expression) per label | Author markers, published muscularis/SIP, serosal, S3 and ICC markers, and the top DE genes |

## What the tables show

These are observations from this one dataset. They have not been reviewed by
an expert.

1. **Where MPF come from** (sheet 5). Only 823 of the 2,419 MPF come from
   samples recorded as including muscularis ("EPI_LP_MUSC"). Of these, 654
   are from one donor in one study (He2020, rectum). The other 1,596 come from
   samples recorded as epithelium and lamina propria only. Most of those are
   from Kong2023_v2 (844 cells, ileal biopsies, 3 donors) and Lee2020 (642
   cells, colorectal-cancer resections). 954 MPF come from biopsies in total.
   The radial layer may be recorded per study rather than per sample.
2. **MPF markers vs the other fibroblasts** (1, 3b). KCNN3, THBS4, SNCA, RAMP1,
   DPT, SCN7A, PLCB4, MGP, CA8, GUCY1A1, C7, C1QTNF3, PDGFRL, TAC1 and OGN.
3. **MPF vs S3** (2, 4b, 4c). MPF share a deep, S3-like programme with S3
   (MGP, OGN, C1QTNF3, CCDC80 and DCN are all high in both). They differ by
   KCNN3, SCN7A, GUCY1A1, RAMP1, C7 and THBS4, which are higher in MPF. S3
   has more CFD, SFRP1, MFAP5, SCARA5, FBLN2, CD34 and PI16. The split holds
   within samples with muscularis (4b) and within samples without it (4c).
   In samples without muscularis, the MPF side also has more immediate-early
   genes (FOS, JUNB, EGR1).
4. **Published muscularis PDGFRA+ ("SIP") genes** (sheet 6). KCNN3 (61% of
   MPF vs 11% or less elsewhere) and P2RY1 (29% vs 11% or less) are highest
   in MPF. Both are used to mark PDGFRA+ fibroblast-like cells in gut muscle
   (Kurahashi et al. 2012; Ha et al. 2017). MPF are also PDGFRA+ (73%) and
   KIT-/ANO1- (0%), so they are not interstitial cells of Cajal. Other mouse
   genes for these cells (ADORA1, ART4, KCNJ8, ABCC9) are barely detected.
5. **Not serosal.** The serosal mesothelium genes WT1, UPK3B and MSLN are
   absent from MPF (0%). So is CACNA1G, which marks serosal PDGFRA+ cells in
   mouse (Ha et al. 2017).
6. **Not contractile** (2, 3a). Compared with SMC and myofibroblasts, MPF lack
   MYH11, DES, ACTG2, CNN1 and MYOCD. MPF look like a non-contractile
   fibroblast that sits beside the smooth muscle, not a contractile cell.
7. **Biopsy vs muscularis samples** (4a). The MPF signature genes are found in
   MPF from both kinds of sample. They are higher in the muscularis samples:
   KCNN3 73% vs 55%, THBS4 68% vs 33%, P2RY1 42% vs 22%, CA8 35% vs 15%. The
   rest of the 4a list is mostly technical (heat-shock, ribosomal and
   mitochondrial genes). No donor has both kinds of sample, so this comparison
   cannot separate sample type from study.

## Caveats

- SCN7A and SNCA are also high in Glia (91% and 51%). The glial genes PLP1,
  S100B, SOX10 and CDH19 are below 5% in MPF, so glial doublets seem unlikely,
  but ambient RNA can't be ruled out. TAC1 (substance P, 15% of MPF) may be
  ambient RNA from enteric neurons.
- The HGCA v1.0 preprint (Kimler et al. 2026) found that full-thickness
  samples mainly add S3 and other deep-mucosa or submucosa cells, and recover
  "muscular propria-associated fibroblasts" only to a limited extent. So the
  outer gut wall is thinly sampled in this atlas.
- The full-thickness MPF are dominated by one He2020 donor (654 cells).
- The CAP label's own rationale already flags the spatial assignment as
  uncertain, and asks whether a "deep S3" sub-label is needed.

## References

- Kurahashi M et al. (2012) Platelet-derived growth factor receptor
  α-positive cells in the tunica muscularis of human colon. J Cell Mol Med.
  doi:10.1111/j.1582-4934.2011.01510.x
- Ha SE et al. (2017) Transcriptome analysis of PDGFRα+ cells identifies
  T-type Ca2+ channel CACNA1G as a new pathological marker for PDGFRα+ cell
  hyperplasia. PLoS One. doi:10.1371/journal.pone.0182265
- Kimler KJ et al. (2026) The Human Gut Cell Atlas v1.0. bioRxiv.
  doi:10.64898/2026.10.09.753994
