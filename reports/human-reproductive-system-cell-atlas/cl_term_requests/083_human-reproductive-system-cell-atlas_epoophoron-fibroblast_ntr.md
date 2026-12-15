# CL new term request: epoophoron mesenchymal cell

*Drafted from work item `083_human-reproductive-system-cell-atlas_epoophoron-fibroblast` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. A narrower child of the mesonephric duct mesenchymal cell requested in #3939 (PR #3940).*

**Preferred term label**
epoophoron mesenchymal cell

**Synonyms** (add reference(s), please)
- epoophoron fibroblast — RELATED

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A mesenchymal cell that is part of the epoophoron, a remnant of the cranial mesonephric tubules and the cranial end of the mesonephric duct that lies in the mesovarium between the ovary and the fallopian tube. In human female fetuses, this cell is found near the developing fallopian tube up to at least 21 weeks post-conception, together with FXYD2+ epithelial cells of the same remnant. It resembles the mesonephric (Wolffian) duct mesenchyme in its gene expression and is characterised by expression of PLAC1.

Definition xrefs: PMID:41407855; PMID:27974934; PMID:35733501

**Comment** (suggested rdfs:comment, with hasDbXref PMID:41407855)
The mesonephric duct regresses in females, but its mesenchyme persists. In human female fetuses, PLAC1+ Wolffian-like mesenchyme is still found in the epoophoron at 21 weeks post-conception. This term is for those cells. The broader mesonephric duct mesenchymal cell covers the mesenchyme around the duct before it regresses, in both sexes.

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
mesonephric duct mesenchymal cell (requested in #3939; PR #3940 is open and the term has only a temporary ID).
If #3939 is not merged first: mesenchymal cell (CL:0008019).

Suggested logical definition: 'mesenchymal cell' (CL:0008019) and part_of some 'epoophoron' (UBERON:0011283). UBERON classes the epoophoron as a remnant of an embryonic structure, not as an epithelium (OLS4, 2026-12-15), so part_of works here. This is not the case for the mesonephric duct itself, which is why #3939 uses adjacent_to. The is_a link to mesonephric duct mesenchymal cell would then be asserted directly.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
epoophoron (UBERON:0011283)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903). Related requests: mesonephric duct mesenchymal cell (#3939, PR #3940), Mullerian duct mesenchymal cell (#3935), epithelial cell of rete ovarii (filed separately).

Please check whether a separate term is needed. PR #3940 says its mesonephric duct mesenchymal cell term covers the cells that persist in the epoophoron as well as the cells around the duct. If CL editors think that is enough, this population can be mapped to that term, and this request can be closed. We ask for the narrower term because:
- the atlas keeps the two populations apart: 'Mesen_MesonephricFibs_Fetal' (#3939) and 'Mesen_EpoophronFib_Fetal' (this request);
- the epoophoron persists after birth, while the mesonephric duct does not, so a term for the remnant is useful for adult tissue too;
- CL already has a term for the duct epithelium (CL:0020121) but nothing for the remnant.

Why the term is needed: CL has no term containing "epoophoron" (OLS4 search in CL, 2026-12-15: no results). The atlas maps this population to the bare fibroblast (CL:0000057).

Label and parent: the atlas calls these cells fibroblasts. Lorenzi et al. (2025) call them "Wolffian-like mesenchymal" cells (PMID:41407855), and the parent request #3939 uses mesenchymal cell. So this request uses "mesenchymal cell" to match. "Epoophoron fibroblast" is offered as a RELATED synonym. If CL editors prefer fibroblast (CL:0000057) for both terms, "epoophoron fibroblast" would be the label.

Fetal or not: the atlas label says "Fetal", and the evidence for these cells is from fetuses up to 21 weeks. But the epoophoron is present in adult women (PMID:35733501; PMID:27974934), so the term is not limited to the fetal stage. We found no study of the mesenchyme of the adult epoophoron.

The atlas population (please note):
- L4 'Mesen_EpoophronFib_Fetal' and L3 'Epoophoron fibroblast'. Organ-part breakdown: "gonad and extragonadal" samples 0.50, fallopian tube 0.41. This fits a structure between the ovary and the tube.
- The atlas authors' rationale on CAP: "No CL term contains epoophoron. Mesonephric remnant adjacent to the ovary. PLAC1."
- PLAC1 is also a marker of the mesonephric duct mesenchyme (with HTR2B) (PMID:41407855). So PLAC1 alone does not tell the two populations apart. The atlas's full marker list was not checked. Cell count not checked.

Evidence basis for location/lineage claims:
- "part of the epoophoron, in the mesovarium between the ovary and the fallopian tube": anatomy, reviewed in case reports (rank 4 for the cell; the anatomy itself is textbook). Human (PMID:27974934; PMID:35733501).
- "the epoophoron is a remnant of the cranial mesonephric tubules and the cranial end of the mesonephric duct": anatomy, reviewed in a case report, human (PMID:27974934). UBERON's definition says only "a remnant of the Mesonephric duct".
- "found near the developing fallopian tube in female fetuses up to at least 21 weeks; with FXYD2+ epithelial cells": direct (rank 1). scRNA-seq mapped onto in situ sequencing and Visium, human fetal (PMID:41407855). The figure panels for this population were not checked.
- "resembles the mesonephric duct mesenchyme": inferred (rank 3). Transcriptional similarity ("Wolffian-like"), human (PMID:41407855). That these cells descend from the mesonephric duct mesenchyme is likely but not shown. So the definition says "resembles", not "derives from". In mouse, Wolffian duct mesenchyme persists in females (PMID:36204418), but that study followed it into the uterus and oviduct, not the epoophoron.

ASTA (Semantic Scholar) searches run (2026-12-15):
- Snippet search in Lorenzi et al. 2025: `"epoophoron Wolffian-like mesenchymal PLAC1 fallopian tube female fetuses"`: found the PLAC1+ mesenchymal and FXYD2+ epithelial epoophoron passage.
- Snippet search: `"epoophoron development mesonephric tubules remnant mesosalpinx human fetus histology"`: found reviews in case reports (Devarashetty et al. 2022; Stefanopol et al. 2022). No histology study of the human fetal epoophoron.
- Snippet search: `"epoophoron mesonephric tubules cranial remnant ovary fallopian tube embryology"`: found Bohîlțea et al. 2016 (case report with embryology).
- No paper describing the stroma or mesenchyme of the epoophoron, in any species, was found.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium (human fetal) — supports: PLAC1+ Wolffian-like mesenchymal and FXYD2+ epithelial cells near the fallopian tube (epoophoron) in female fetuses until 21 PCW; PLAC1+ HTR2B+ mesonephric duct mesenchyme.
- Bohîlțea R et al., "Ultrasound diagnostic of mesonephric paraovarian cyst - case report", J Med Life 2016 — PMID:27974934 — evidence: case report with embryology review (human) — supports: the epoophoron forms from the cranial excretory (mesonephric) tubules and a cranial segment of the mesonephric duct, in the mesovarium.
- Devarashetty S et al., "Not Your Typical Adenocarcinoma: A Case of Mesonephric Adenocarcinoma of the Cervix With Fibroblast Growth Factor Receptor 2 (FGFR2) Mutation", Cureus 2022 — PMID:35733501 (doi:10.7759/cureus.25098) — evidence: case report with anatomy review (human) — supports: the epoophoron is a mesonephric duct remnant between the ovary and the fallopian tube in women.
- Zhao F, Grimm SA, Jia S, Yao HH, "Contribution of the Wolffian duct mesenchyme to the formation of the female reproductive tract", bioRxiv 2022 — PMID:36204418 (doi:10.1101/2022.02.16.480738) — evidence: Gli1-CreER lineage tracing (mouse) — supports: Wolffian duct mesenchyme persists in females (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Mesen_EpoophronFib_Fetal' population (notes only).

---
*Drafted by cap_tracking from work item `083_human-reproductive-system-cell-atlas_epoophoron-fibroblast`. Review before posting.*
