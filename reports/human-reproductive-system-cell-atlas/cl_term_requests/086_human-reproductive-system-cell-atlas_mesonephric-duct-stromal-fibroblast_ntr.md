# CL new term request: mesonephric duct mesenchymal cell

*Drafted from work item `086_human-reproductive-system-cell-atlas_mesonephric-duct-stromal-fibroblast` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. The mesenchymal counterpart of CL:0020121 (epithelial cell of mesonephric duct), and the Wolffian partner of the Mullerian duct request from work item 084 (CL issue #3935).*

**Preferred term label**
mesonephric duct mesenchymal cell

**Synonyms** (add reference(s), please)
- Wolffian duct mesenchymal cell — EXACT; "Wolffian duct mesenchyme" (PMID:36204418; PMID:28818950)
- mesonephric duct mesenchyme cell — EXACT

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A mesenchymal cell that surrounds the epithelium of the mesonephric (Wolffian) duct in the embryo and fetus. In males, androgen signalling through this cell supports the persistence of the duct and its differentiation into the epididymis, vas deferens and seminal vesicle. In females, NR2F2 (COUP-TFII) expressed by this cell promotes regression of the duct epithelium, while the cell itself persists; in mouse, it gives rise to mesenchymal cells on the mesometrial side of the uterus and to a smaller share of oviduct mesenchyme. In human, this cell type is characterised by expression of PLAC1 and HTR2B.

Definition xrefs: PMID:41407855; PMID:35846302; PMID:28818950; PMID:36204418

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Mesonephric duct stroma' (L3) and 'Mesen_MesonephricFibs_Fetal' (L4) in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026). In the developing human reproductive tract, PLAC1+ HTR2B+ Wolffian duct mesenchyme is found up to about 9-10 weeks post-conception. In male fetuses, epididymal mesenchyme with the same markers is found from 9 to 21 PCW. In female fetuses, PLAC1+ Wolffian-like mesenchyme persists near the fallopian tube (epoophoron) until 21 PCW (PMID:41407855). In mouse, the uterine mesenchyme on the anti-mesometrial side comes instead from the Amhr2+ Mullerian duct mesenchyme, so the two duct mesenchymes are separate sources of uterine mesenchyme (PMID:36204418).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
mesenchymal cell (CL:0008019)

Suggested logical definition: 'mesenchymal cell' (CL:0008019) and 'adjacent to' (RO:0002220) some 'mesonephric duct' (UBERON:0003074).

This differs from the Mullerian request (#3935), which uses part_of. UBERON classes the mesonephric duct as an epithelium (is_a epithelial tube, meso-epithelium, mesonephric epithelium; OLS4, 2026-12-11), so a mesenchymal cell cannot be part_of it. The Mullerian duct in UBERON is not an epithelium, so part_of works there. A broader alternative is part_of some 'mesonephros' (UBERON:0000080), but that would also take in the mesonephric tubule mesenchyme. UBERON has no term for the mesonephric duct mesenchyme itself (OLS4 search "mesonephric duct mesenchyme", 2026-12-11). If CL editors prefer part_of, a new UBERON term for the mesenchyme would be needed first.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
mesonephric duct (UBERON:0003074), around the duct, not in it (see above). In female fetuses it also persists in the epoophoron (UBERON:0011283) (PMID:41407855).

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903). Companion to the Mullerian duct mesenchymal cell request (#3935). The two should be reviewed together so their labels, parents and axioms match.

Why the term is needed: CL has the epithelial cell of the mesonephric duct (CL:0020121) but no cell type for the mesenchyme around it (OLS4 searches for "mesonephric duct", "Wolffian duct mesenchymal cell" and "mesonephric duct mesenchyme", 2026-12-11). The atlas maps this population to the bare fibroblast (CL:0000057). Labels covered: L3:Mesonephric duct stroma; L4:Mesen_MesonephricFibs_Fetal.

Label and parent differ from the atlas labels, which call this population stroma ('Mesonephric duct stroma') or fibroblasts ('Mesen_MesonephricFibs_Fetal'). The literature calls it Wolffian duct mesenchyme (PMID:36204418; PMID:28818950; PMID:41407855). It is an embryonic and fetal precursor, not a mature fibroblast, so this request uses mesenchymal cell (CL:0008019), matching #3935. The label follows UBERON's "mesonephric duct" (UBERON:0003074) and CL:0020121. If CL editors prefer fibroblast (CL:0000057) as the parent, "mesonephric duct fibroblast" would fit. "Mesonephric duct stromal fibroblast" is our team's working name from a curator list, not an atlas label, so it is not offered as a synonym.

Which part of the lineage the atlas cells are: the atlas is female-only, and the label is fetal. Its organ-part breakdown is Gonad_and_extragonadal 0.33 and upper tract 0.21. So these cells are likely early Wolffian duct mesenchyme (before about 10 PCW), the PLAC1+ remnant near the fallopian tube (epoophoron), or both (PMID:41407855). We did not split them by age. The term is defined to cover both stages, in both sexes.

Male fate: the definition says only that androgen signalling through the mesenchyme supports duct persistence and differentiation. It does not claim the cell is the direct source of epididymal or vas deferens smooth muscle or stroma. That is likely but we found no human lineage tracing for it. In mouse, the Wolffian duct mesenchyme differentiates into smooth muscle under androgen (cited in PMID:36204418).

Markers: PLAC1 and HTR2B come from the atlas authors' rationale on CAP ("No CL term for mesonephric duct mesenchyme. PLAC1/HTR2B.") and match Lorenzi et al. (2025), who report "PLAC1 + HTR2B + mesenchyme" for the human Wolffian duct (PMID:41407855). In mouse, Gli1 and Nr2f2 (COUP-TFII) mark this mesenchyme, and Gli1 tells it apart from the Amhr2+ Mullerian duct mesenchyme (PMID:36204418; PMID:28818950). Mouse markers are not put in the definition, as human expression was not checked. The atlas's full marker list was not checked for this draft. Cell count not checked.

Evidence basis for location/lineage claims:
- "surrounds the epithelium of the mesonephric duct": direct (rank 1). Gli1-CreER lineage labelling and histology, mouse (PMID:36204418); COUP-TFII/WT1 immunostaining, mouse (PMID:28818950). Human: scRNA-seq mapped onto in situ sequencing and Visium (PMID:41407855; the figure panel for this population was not checked).
- "in males, androgen signalling through this cell supports duct persistence and differentiation": classic tissue recombination studies, reviewed (rank 2), mouse and rat (PMID:35846302). The review says a mesenchyme-specific AR knockout has not been done, so the evidence is indirect.
- "in females, NR2F2 expressed by this cell promotes regression of the duct epithelium": direct (rank 1). Wt1-CreERT2 conditional knockout of Coup-tfII, mouse (PMID:28818950); follow-up transcriptomics (PMID:33684916).
- "in mouse, persists in females and gives rise to mesometrial uterine mesenchyme and fewer oviduct cells": direct (rank 1). Gli1-CreER tamoxifen-inducible lineage tracing at E13.5-E14.5, followed to PND56, mouse (PMID:36204418).
- "persists in the epoophoron in human female fetuses" (comment only): scRNA-seq with spatial mapping, human (PMID:41407855).

ASTA (Semantic Scholar) searches run (2026-12-11):
- Snippet search: `"human fetal mesonephric Wolffian duct mesenchyme single-cell PLAC1 HTR2B"`: found Zhao et al. 2022 and Joseph et al. 2009 (mouse). Did not find Lorenzi et al. directly.
- Snippet search restricted to Lorenzi et al. 2025 (PMID:41407855): `"mesonephric mesenchyme Wolffian duct fibroblasts markers"`: found the PLAC1+ HTR2B+ Wolffian duct mesenchyme and epoophoron passages.
- Snippet search: `"PLAC1 HTR2B mesenchyme fetal reproductive tract"`: no other paper links these markers to this population.
- Snippet search: `"Wolffian duct mesenchyme lineage tracing epididymis vas deferens seminal vesicle smooth muscle stroma"`: found Amato et al. 2022 (review).
- Snippet search: `"COUP-TFII NR2F2 Wolffian duct mesenchyme regression female"`: found Zhao et al. 2017 and Zhao et al. 2021.
- No study of this population in human adults was found. Its presence in adult tissue is not claimed.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium (human fetal) — supports: PLAC1+ HTR2B+ Wolffian duct mesenchyme up to about 9-10 PCW; PLAC1+ HTR2B+ epididymal mesenchyme in males; PLAC1+ Wolffian-like mesenchyme in the female epoophoron until 21 PCW.
- Zhao F et al., "Elimination of the male reproductive tract in the female embryo is actively promoted by COUP-TFII", Science 2017 — PMID:28818950 (doi:10.1126/science.aai9136) — evidence: Wt1-CreERT2 conditional knockout, immunostaining (mouse) — supports: COUP-TFII is expressed in Wolffian duct mesenchyme and drives regression of the duct in female embryos.
- Zhao F, Grimm SA, Jia S, Yao HH, "Contribution of the Wolffian duct mesenchyme to the formation of the female reproductive tract", bioRxiv 2022 (indexed in PubMed; a journal version was not checked) — PMID:36204418 (doi:10.1101/2022.02.16.480738) — evidence: Gli1-CreER genetic lineage tracing, FACS and RNA-seq (mouse) — supports: Wolffian duct mesenchyme persists in females and forms mesometrial uterine mesenchyme and some oviduct mesenchyme; Gli1 vs Amhr2 separates it from Mullerian duct mesenchyme.
- Amato CM, Yao HH, Zhao F, "One Tool for Many Jobs: Divergent and Conserved Actions of Androgen Signaling in Male Internal Reproductive Tract and External Genitalia", Front Endocrinol 2022 — PMID:35846302 (doi:10.3389/fendo.2022.910964) — evidence: review of tissue recombination and knockout studies (mouse, rat) — supports: mesenchymal androgen receptor action governs Wolffian duct persistence and differentiation into epididymis, vas deferens and seminal vesicle.
- Zhao F, Grimm SA, Yao HH, "Molecular actions underlying Wolffian duct regression in sexual differentiation of murine reproductive tracts", Sex Dev 2021 — PMID:33684916 (doi:10.1159/000513878) — evidence: transcriptomics and ChIP-seq of COUP-TFII in XX mesonephroi (mouse) — supports: COUP-TFII acts in the Wolffian duct mesenchyme (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Mesonephric duct stroma' and 'Mesen_MesonephricFibs_Fetal' labels (comment only).

---
*Drafted by cap_tracking from work item `086_human-reproductive-system-cell-atlas_mesonephric-duct-stromal-fibroblast`. Review before posting.*
