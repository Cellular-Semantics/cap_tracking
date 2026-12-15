# CL new term request: stromal cell of fallopian tube

**Preferred term label**
stromal cell of fallopian tube

**Synonyms** (add reference(s), please)
- fallopian tube stromal cell — EXACT; used by Weigert et al. 2025 ("Fallopian tube stromal cells (FTSCs)", PMID:39753552)
- fallopian tube fibroblast — RELATED; atlas L4 labels "Mesen_FallopianFibs" and "Mesen_FallopianFib_Fetal" (Human Female Reproductive System Cell Atlas v1; doi:10.64898/2026.06.10.731198)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A stromal cell that is part of the fallopian tube. Cells of this type form a dispersed network of fibroblast-like mesenchymal cells in the lamina propria, the layer of loose connective tissue beneath the epithelium of the tubal mucosa (Wang et al., 2015). Stromal cells are the most abundant cell type of the human postmenopausal fallopian tube (Lengyel et al., 2022).

Definition xrefs: doi:10.1186/s13287-015-0094-1; PMID:36543131

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Fallopian tube stroma' in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
stromal cell (CL:0000499)

Suggested logical definition: 'stromal cell' (CL:0000499) and part_of some 'fallopian tube' (UBERON:0003889). This matches "stromal cell of cervix" (#3925) and "stromal cell of vagina" (#3927), and the existing organ stroma terms that are direct children of CL:0000499 (CL:0002132 stromal cell of ovary, CL:0002255 stromal cell of endometrium, CL:0002622 prostate stromal cell). CL has no fallopian tube stromal or fibroblast term (OLS4, 2026-12-14); its fallopian tube terms are epithelial (e.g. CL:4052018 fallopian tube epithelial cell), one progenitor (CL:4052070) and CL:4052022 fallopian tube smooth muscle cell.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
fallopian tube (UBERON:0003889)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903): terms defined by anatomy, requested now, with markers to be revisited once more atlas data is available. Sibling of "stromal cell of cervix" (#3925) and "stromal cell of vagina" (#3927); the same choice of parent (stromal cell or fibroblast) should apply to all three.

Why the term is needed: CL has no stromal cell or fibroblast term located in the fallopian tube, so the atlas maps its fallopian tube stroma to the bare CL:0000499 stromal cell. Labels covered: L3:Fallopian tube stroma; L4:Mesen_FallopianFibs (adult); L4:Mesen_FallopianFib_Fetal (fetal).

Anatomical location: the term is placed in the fallopian tube as a whole. The published descriptions put tubal stromal fibroblasts in the lamina propria (Wang et al., 2015; Dinh et al., 2021), and UBERON has lamina propria terms for each segment (e.g. UBERON:8930052 lamina propria of fallopian tube fimbria, UBERON:8930051 lamina propria of fallopian tube ampulla) but none for the tube as a whole. The atlas does not say whether its "Fallopian tube stroma" excludes subserosal or other non-mucosal fibroblasts, and it annotates fallopian tube ligament fibroblasts as a separate population (requested separately), so the broader location is used.

The term does not cover the smooth muscle cells of the tubal wall, which have their own term (CL:4052022 fallopian tube smooth muscle cell).

Markers (atlas annotation, as recorded in our tracker): PDGFRA, DCN, HOXA7, GATA2, ITGBL1 and CD36. The definition has no marker sentence, as for the cervical and vaginal requests:
- PDGFRA and DCN mark fibroblasts generally. In an independent human fallopian tube atlas, all stromal clusters expressed PDGFRA (Weigert et al., 2025, PMID:39753552).
- HOXA7 has direct support, but only for part of the tube and only in the fetus. In the developing human reproductive tract, HOXA7 (with other thoracic HOX genes) is enriched in the rostral fallopian tube mesenchyme and decreases caudally, while HOXA9 is expressed in the caudal fallopian tube; this was shown by single-cell and spatial transcriptomics and confirmed by smFISH (Lorenzi et al., 2025, PMID:41407855). In mouse, Hoxa9 marks the whole oviduct (Taylor et al., 1997, PMID:9408238). HOXA7 may therefore not mark stroma along the whole adult tube. Worth adding once the atlas data is on CAP and HOXA7 can be checked along the tube in adults.
- GATA2, ITGBL1 and CD36 were not checked in the literature.

Location data: the adult set is 55% fimbria and 30% ampulla by organ part; the fetal set is 61% fallopian tube and 25% "Gonad_and_extragonadal" (a mixed block).

Evidence basis for location claims:
- "part of the fallopian tube" — annotation only (rank 4) for the atlas cells: organ-part split above. No spatial data from this atlas.
- "fibroblast-like mesenchymal cells in the lamina propria, beneath the epithelium" — description in the introduction of a primary study, human (Wang et al., 2015, doi:10.1186/s13287-015-0094-1); repeated in Dinh et al., 2021 (PMID:33852846).
- "most abundant cell type of the postmenopausal fallopian tube" — scRNA-seq, human (Lengyel et al., 2022, PMID:36543131).
- HOXA7 in rostral fallopian tube mesenchyme (notes only) — direct (rank 1): spatial transcriptomics and smFISH, human fetal (PMID:41407855).

ASTA (Semantic Scholar) searches run:
- `"single-cell RNA sequencing human fallopian tube stromal fibroblasts"` (2019 onwards) — found the two human fallopian tube atlases cited (Lengyel et al., 2022; Weigert et al., 2025).
- Snippet search: `"fallopian tube stroma lamina propria fibroblasts plicae histology mucosa"` — found Wang et al., 2015 and Dinh et al., 2021.
- Snippet search: `"HOXA9 HOXA10 HOXA11 HOXA13 expression fallopian tube oviduct uterus Mullerian duct positional"` — mouse Hox axis (Taylor et al., 1997, as cited by several reviews).
- Snippet search: `"HOXA7 expression fallopian tube oviduct mesenchyme stroma"` — found Lorenzi et al., 2025.
- The atlas markers come from our tracker, taken from the atlas preprint's Supplementary Table 2; negative markers for this population were not recorded.

**Key references**
- Wang J et al., "The utility of human fallopian tube mucosa as a novel source of multipotent stem cells for the treatment of autologous reproductive tract injury", Stem Cell Research & Therapy 2015 — doi:10.1186/s13287-015-0094-1 — evidence: description of tubal histology in a primary study's introduction (human) — supports: the lamina propria is loose connective tissue beneath the epithelium, with a dispersed network of fibroblast-mesenchymal cells.
- Lengyel E et al., "A molecular atlas of the human postmenopausal fallopian tube and ovary from single-cell RNA and ATAC sequencing", Cell Reports 2022 — PMID:36543131 — evidence: scRNA-seq (human) — supports: stromal cells are the dominant cell type in the postmenopausal fallopian tube.
- Weigert M et al., "A cell atlas of the human fallopian tube throughout the menstrual cycle and menopause", Nature Communications 2025 — PMID:39753552 — evidence: scRNA-seq (human) — supports: the synonym "fallopian tube stromal cell"; all fallopian tube stromal clusters express PDGFRA (notes only).
- Dinh HQ et al., "Single-cell transcriptomics identifies gene expression networks driving differentiation and tumorigenesis in the human fallopian tube", Cell Reports 2021 — PMID:33852846 — evidence: review in introduction (human) — supports: a network of fibroblast-mesenchymal cells resides in the lamina propria (notes only).
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 — evidence: scRNA-seq, spatial transcriptomics and smFISH (human fetal) — supports: HOXA7 enriched in rostral fallopian tube mesenchyme, HOXA9 caudal (notes only).
- Taylor HS, Vanden Heuvel GB, Igarashi P, "A conserved Hox axis in the mouse and human female reproductive system: late establishment and persistent adult expression of the Hoxa cluster genes", Biology of Reproduction 1997 — PMID:9408238 — evidence: expression study (mouse) — supports: Hoxa9 in the oviduct (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Fallopian tube stroma' labels and the marker list (comment and notes only).
