# Secretory Progenitors: marker evidence

**Status:** in progress

- **Dataset:** Human Gut Cell Atlas (HGCA) v1 - Epithelial, CAP project 1070, dataset 3546 (CAP project version 5.0)
- **Label:** `hgca_celltype_v1` "Secretory Progenitors", CAP label 951565, 4,875 cells
- **CAP term:** CL:1100001 *secretory epithelial cell*
- **Checked:** 2026-11-12
- **Steps:** literature search (ASTA), HGCA preprint text, authors' Supplemental Table 2, this dataset's DE and expression

## Curated markers on CAP

| field | value |
|---|---|
| canonical markers | ATOH1, TFF3, CLCA1 |
| marker genes | ATOH1, TFF3, CLCA1, HEPACAM2, ANXA13, PHLDA2, KLK1 |
| negative markers | none |
| synonyms | secretory TA, secretory progenitor |
| rationale | "Epithelial secretory lineage progenitors clearly separate from early absorptive lineages in the gut cell atlas. These appear to be on their way to goblet, paneth, or EEC fates, with treffoils (TFF3), KLK1, CLCA1, and clear proliferative markers. Overlaps with TA and goblet cells so could be clearer." |
| rationale DOIs | none |
| ontology assessment | "GCA supports an intermediate between TA/ISCs and mature, subtype differentiated secretory lineage cells like EEC progenitors or early goblet cells." |

## Authors' Supplemental Table 2

Source: HGCA preprint (DOI 10.64898/2026.10.09.753994, v2), Supplemental Table 2 "Theoretical cell types" (`753994_file04.xlsx`).

| field | value |
|---|---|
| hierarchy | Epithelial › Proliferative Epithelial › Transiently Amplifying Cells (TA) › Secretory Progenitors |
| `hgca_celltype_v0` | Secretory TA |
| Markers | ATOH1, TFF3, CLCA1, HEPACAM2, ANXA13, PHLDA2, KLK1 |
| Negative markers | none given |
| CL term | CL:1100001, named in the table as "secretory progenitor cell"; the `cell_ontology_fillins` column gives CL:4047019 |
| comment | "Synonym: secretory progenitor" |

On the parent "Transiently Amplifying Cells (TA)" row, RZ writes: "In some papers, TAs are further grouped to secretory TA (ATOH1, TFF3, CLCA1 + cycling markers), absorptive TA (NOTCH1 + cycling markers), cycling TA." AA adds: "I think TAs can be very hard to separate as there is a lot of overlap between cycling markers and most TAs captured tend to lean towards absorptive." The parent row's markers are cycling genes: MCM5, TOP2A, CCNA2, PCLAF, HELLS, PCNA, MKI67.

The CAP markers match this table exactly. The table cites no papers for them. Note that the CAP rationale mentions "clear proliferative markers", but none of the seven listed markers is a cycling gene.

## HGCA preprint text

The preprint's main text never mentions "secretory progenitors" or any of the seven markers (no matching sentences were found).

## Literature (ASTA)

### ATOH1: direct support (mouse); human single-cell support not found

1. **Tomić et al. 2018**, "Phospho-regulation of ATOH1 Is Required for Plasticity of Secretory Progenitors and Tissue Regeneration". ASTA lists the venue as *bioRxiv*; the DOI is 10.1016/j.stem.2018.07.002, PMC6138952, PMID 30100168. Mouse. Abstract:
   > "multisite phosphorylation of the transcription factor Atoh1 is required both for the contribution of secretory progenitors to the intestinal stem cell pool … In lineage tracing experiments Atoh1+ cells (Atoh1(WT)CreERT2 mice) show stem cell activity … Notably in the colonic epithelium a single generation of Atoh1+ progenitors sustains 1 in 15 stem cells."
2. **Sato et al. 2020**, "Characterization of radioresistant epithelial stem cell heterogeneity in the damaged mouse intestine", *Scientific Reports*. DOI 10.1038/s41598-020-64987-1, PMC7244543, PMID 32444673. Mouse. Section "Minor contribution of secretory progenitors to damage-induced epithelial regeneration":
   > "The tdTomato labeled Atoh1-expressing cells included CD24 hi Side scatter hi (SSC hi ) Paneth cells … and CD24 int SSC lo secretory progenitors … As expected, CD24 int secretory progenitors prominently expressed Mki67, a proliferation marker gene, compared with non-proliferating CD24 hi Paneth cells (Fig. S2C)."
3. **Lo et al. 2016**, "Transcriptional Regulation by ATOH1 and its Target SPDEF in the Intestine", *Cell Mol Gastroenterol Hepatol*. DOI 10.1016/j.jcmgh.2016.10.001, PMC5247424, PMID 28174757. Mouse, ileum and colon. Section "ATOH1 Transcriptional Profile in the Adult Distal Small Intestinal and Colon Crypts":
   > "Conditional deletion of Atoh1 in the adult intestine confirmed that ATOH1 is expressed in and essential for the formation of all secretory cells."
4. **Ishibashi et al. 2017**, "Contribution of ATOH1+ Cells to the Homeostasis, Repair, and Tumorigenesis of the Colonic Epithelium", *Stem Cell Reports*. DOI 10.1016/j.stemcr.2017.11.006, PMC5768891, PMID 29233556. Mouse. Abstract: "ATOH1 is a master transcription factor for the secretory lineage differentiation of intestinal epithelial cells (IECs)."

ATOH1 marks the secretory progenitor in mouse, but it is also kept on in mature goblet and Paneth cells (Lo et al. 2016). That fits this dataset, where ATOH1 is higher in goblet cells than in this label. A search for a human single-cell paper naming ATOH1 as a secretory progenitor marker found none in the indexed text.

### TFF3: indirect support; a goblet cell marker that is also seen in progenitors

1. **Janečková et al. 2025**, "Tcf4 regulates secretory cell fate decisions in the small intestine and colon tumors: insights from transcriptomic, histological, and microbiome analyses", *Stem cell research & therapeutics* (venue as ASTA lists it). DOI 10.1186/s13287-025-04280-y, PMC11993999, PMID 40221753. Mouse, intestinal tumour cells, not normal gut. Section "The gene expression program regulating antimicrobial peptide production is activated in early intestinal adenomas":
   > "Cell cluster 3, which we labeled \"secretory progenitor cells\" based on the expression of Atoh1 [66] … In addition to Atoh1, cells in this cluster also expressed Lgr5, Sox9 and a number of goblet cell markers, such as the aforementioned Tff3, Muc2 and Agr2, as well as Spdef [108] and Spink4 [109]."

   Their ref 66 for using Atoh1 is Lo et al. 2016 (above).
2. **Miller et al. 2020**, "LSD1 promotes secretory cell specification to drive BRAF mutant colorectal cancer", bioRxiv preprint, DOI 10.1101/2020.09.25.313536 (no PMID in ASTA). Human colorectal cancer cell lines compared with normal colon scRNA-seq. Section "Secretory cells and their progenitors secrete tumor-associated proteins in CRC":
   > "TFF3 is canonically considered a goblet cellsecreted factor … Uniquely, TFF3 is highly expressed in all three secretory cell types. Our trajectory analysis indicates that TFF3 gains velocity in stable EEC progenitors, where it is highly expressed"
3. **Burman et al.** ("Myosin VB is critical for progenitor cell identity and function in the intestine", PMC12985367; mouse jejunum) uses TFF3 as a goblet marker and describes secretory progenitor clusters "primarily distinguished by goblet, Paneth, and low proliferative gene signatures". Full citation details were not looked up.

4. **Asada et al. 2012**, "The Endoplasmic Reticulum Stress Transducer OASIS Is involved in the Terminal Differentiation of Goblet Cells in the Large Intestine", *J Biol Chem*. DOI 10.1074/jbc.M111.332593, PMID 22262831. Mouse colon. Section "OASIS Functions in the Terminal Differentiation of Goblet Cells":
   > "Interestingly, the expression of Trefoil factor 3 (Tff3), an early goblet cell marker, was significantly increased in Oasis −/− mice (Fig. 4A). Conversely, the mature goblet cell markers Muchin 2 (Muc2), Anterior gradient 2 (Agr2), and Resistin-like β (Retnlb) were markedly decreased"

No paper found names TFF3 as a specific marker of the secretory progenitor in normal human gut. The literature treats it as a goblet cell gene that is switched on early in the secretory lineage. Two searches were run.

### CLCA1: contradicts, as a progenitor marker (mouse)

The papers found describe CLCA1 as a marker of mature, upper-crypt goblet cells, not of progenitors.

1. **Vornewald et al. 2023**, "Mmp17-deficient mice exhibit heightened goblet cell effector expression in the colon and increased resistance to chronic Trichuris muris infection". ASTA lists the venue as *bioRxiv*; the DOI is 10.3389/fimmu.2023.1243528, PMC10587605, PMID 37869014. Mouse colon and cecum. Discussion:
   > "CLCA1 is a marker for upper crypt goblet cells that are among the main mucus producers in the colon. The presence of CLCA1 towards the bottom of the crypt may indicate a more mature goblet cell state."

   Results section "Mmp17 KO mice show increased goblet cell maturation in cecum crypts": "CLCA1 signal was mainly present in the upper crypt in WT animals, suggesting that CLCA1 is produced by mature goblet cells (7)". Their ref 7 is **"Calcium-activated chloride channel regulator 1 (CLCA1) forms non-covalent oligomers in colonic mucus and has mucin 2–processing properties"**, *J Biol Chem* 2019, DOI 10.1074/jbc.RA119.009940, PMC6851300, PMID 31570526. Not checked at source.
2. **Lennicke et al. 2017**, "Loss of epithelium-specific GPx2 results in aberrant cell fate decisions during intestinal differentiation", *Oncotarget*. DOI 10.18632/oncotarget.22640, PMC5787487, PMID 29416634. Mouse colon. Discussion:
   > "CLCA1 expression was rather restricted to goblet cells located in the upper part of the crypts, whereas the high number of goblet cells located at the crypt base observed in the GPx2 KO group maintained on -Se conditions fully lack CLCA1 expression."

No paper found names CLCA1 as a secretory progenitor marker. The RZ comment in the authors' table says "some papers" group secretory TA by ATOH1, TFF3 and CLCA1, but names no paper. This dataset agrees with the literature: CLCA1 is higher in Mature Goblet Cells (97%) than in this label (80%).

### HEPACAM2: none found

One search ("HEPACAM2 intestinal goblet cell or secretory progenitor single-cell") returned no snippet that mentions HEPACAM2. A second, broader search ("HEPACAM2 colon epithelium expression") timed out twice on the ASTA server. A marker like this is most likely shown only in single-cell figures or supplementary tables, which ASTA does not index.

## This dataset: DE and expression

- DE is vs-rest, computed on demand for this label (ranked by logFC and by score).
- Detection is the % of the label's cells with any expression.
- Ranks are out of 27 labels; Neutrophils are excluded.

| marker | rank by logFC | rank by score | % detected | rank by % | highest other label |
|---|---|---|---|---|---|
| ATOH1 | not ranked | not ranked | 39.7 | 3/27 | Mature Goblet Cells 58%; Goblet Cells 56% |
| TFF3 | 3 | 4 | 99.4 | 2/27 | Mature Goblet Cells 100%; broad: ≥50% in 25 of 27 labels |
| CLCA1 | 48 | 28 | 79.7 | 3/27 | Mature Goblet Cells 97%; Goblet Cells 93% |
| HEPACAM2 | not ranked | 62 | 72.7 | 8/27 | Goblet Cells 89%; Tuft Cells 86%; Mature Goblet Cells 84% (+4 more); ≥50% in 13 of 27 labels |
| ANXA13 | not ranked | 56 | 77.7 | 2/27 | Tuft Cells 90% |
| PHLDA2 | not ranked | not ranked | 42.3 | 12/27 | Brunners Gland Cells 91%; Foveolar Cells 87%; Colonocyte Progenitors 76% (+8 more) |
| KLK1 | not ranked | 76 | 74.7 | 2/27 | Goblet Cells 83% |

## Summary

_To be written after the literature search._

## Gaps

_To be written._
