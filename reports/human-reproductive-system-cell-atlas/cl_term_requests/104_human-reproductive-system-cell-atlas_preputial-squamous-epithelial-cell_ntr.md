# CL new term request: preputial lamina epithelial cell

*Drafted from work item `104_human-reproductive-system-cell-atlas_preputial-squamous-epithelial-cell` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. Body for CL issue #3964 (opened 2026-12-15, titled "preputial squamous epithelial cell"; see the first note about the label).*

**Preferred term label**
preputial lamina epithelial cell

**Synonyms** (add reference(s), please)
- preputial squamous epithelial cell (related; the atlas's L3 label, doi:10.64898/2026.06.10.731198)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
An ecto-epithelial cell that is part of the preputial lamina, the epithelial layer that lies between the prepuce and the glans of the developing penis or clitoris. In the human fetus, the preputial lamina forms from about 10 to 12 weeks of gestation, when the thick epidermis of the glans splits into the outer epidermis and the inner preputial lamina (Liu et al., 2018; Cunha et al., 2019). In humans, this cell expresses KRT14 and WNT3, in both sexes (Lorenzi et al., 2025).

Definition xrefs: PMID:30245194; PMID:31654825; PMID:41407855

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Preputial squamous epithelial' (L3) and 'Epi_PrepuceSquamous_Fetal' (L4) in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026). The solid preputial lamina is still intact at birth. It later canalises to form the preputial space, leaving the inner surface of the prepuce lined by a stratified epithelium (Liu et al., 2018; PMID:30245194).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
ecto-epithelial cell (CL:0002077)

Suggested logical definition: 'ecto-epithelial cell' (CL:0002077) and part_of some 'prepuce' (UBERON:0011374).
- Uberon has no term for the preputial lamina (OLS4 search "preputial lamina" in Uberon, 2026-12-15: no hits), so the axiom uses the whole prepuce. See notes.
- prepuce (UBERON:0011374) covers both 'prepuce of penis' (UBERON:0001332) and 'prepuce of clitoris' (UBERON:0005299). This fits Lorenzi et al. (2025), who found this cell in both sexes.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
prepuce (UBERON:0011374)

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas requests (#3903).

Label: we propose "preputial lamina epithelial cell", not the atlas's "preputial squamous epithelial cell", for two reasons:
- The same group's fetal atlas names this population "preputial lamina epithelium (KRT14+ WNT3+)" and keeps it apart from "surface genital epidermis (KRT14+ KRTDAP+)" (Lorenzi et al., 2025; PMID:41407855). The atlas markers for 'Preputial squamous epithelial' are the same pair, KRT14 and WNT3.
- We found no source that describes the fetal preputial lamina as squamous. It is a solid epithelial layer with a basement membrane on both faces (Liu et al., 2018; PMID:30245194). So the parent is ecto-epithelial cell, not squamous epithelial cell (CL:0000076, the atlas's current mapping). If CL editors prefer to keep "squamous", we would need a source for it.

Why the term is needed: CL has no cell type for the prepuce epithelium apart from foreskin keratinocyte (CL:1001606, "Keratinocyte from foreskin"). That term is not a good fit: it is for the adult foreskin (penis only), and the cell in question is fetal and found in both sexes. OLS4 searches in CL on 2026-12-15 for "foreskin keratinocyte" and "prepuce" found only CL:1001606 and foreskin melanocyte (CL:2000045).

Origin: Liu et al. call the fully formed preputial lamina "an epithelial structure (undoubtedly of ectodermal origin)" (PMID:30245194). Cunha et al. show it forms by splitting of the glans epidermis (PMID:31654825), and epidermis is ectodermal. Neither paper traces the lineage directly.

Female prepuce: the developmental studies of the human preputial lamina (Liu et al., 2018; Cunha et al., 2019) used male fetuses. For the clitoris we rely on Lorenzi et al. (2025), who found no sex-specific cell types in the developing penis or clitoris and list the preputial lamina epithelium for both sexes (PMID:41407855). The human clitoris has all the parts of the penis except the urethra (Cunha et al., 2019b; PMID:31731099). Mouse is a poor model here: mouse and human clitoral development are "virtually non-comparable" (PMID:31731099).

Uberon: a 'preputial lamina' term would let the axiom be more exact. After canalisation the lamina's cells line both the inner prepuce and the glans, so part_of prepuce is an approximation. We have not filed an Uberon request; we can if editors want one.

The atlas population:
- 'Epi_PrepuceSquamous_Fetal' (L4) under 'Preputial squamous epithelial' (L3), from our team's curator list. Atlas markers: KRT14, WNT3 (Supplementary Table 2 of Cohen et al., 2026).
- Organ-part breakdown: "external genitalia" samples 0.59 and "uterus, cervix, vagina" 0.20. We did not look into the 0.20.
- The atlas is the female reproductive system atlas, so its prepuce cells are presumably from the clitoral prepuce. We did not check sample sex.
- Expression in the atlas cells was not checked.

Evidence basis for location/lineage claims:
- "part of the preputial lamina, between the prepuce and the glans": direct (rank 1) for the structure, histology and immunohistochemistry of human fetal penes (PMID:30245194; PMID:31654825). That this population sits in the lamina rests on its name and markers in Lorenzi et al. (2025), who report spatial mapping for their atlas (PMID:41407855); we did not check whether this population was mapped in situ.
- "forms from about 10 to 12 weeks, when the glans epidermis splits into epidermis and preputial lamina": direct (rank 1), histology and immunohistochemistry, human male fetuses 8-17 weeks (PMID:31654825: "begins at 10 to 11 weeks"; PMID:30245194: "~11 weeks").
- "in both sexes": scRNA-seq, human fetal (PMID:41407855).
- "ecto-epithelial": inferred from formation from the epidermis (PMID:31654825) and stated by Liu et al. (PMID:30245194); no lineage tracing.

ASTA (Semantic Scholar) searches run (2026-12-15):
- Snippet search: `"prepuce squamous epithelium KRT14 WNT3 fetal external genitalia single-cell"`: found Lorenzi et al. 2025 (preputial lamina epithelium, KRT14+ WNT3+) and mouse genital atlases.
- Snippet search in Lorenzi et al. 2025: `"preputial lamina epithelium KRT14 WNT3 spatial clitoris penis prepuce glans"`: only the same sentence; the main text says no more about this population.
- Snippet search: `"human fetal preputial lamina epithelial ingrowth separates prepuce from glans development"`: found Liu et al. 2018 and Cunha et al. 2019 (human), plus mouse papers.
- Snippet search: `"human fetal clitoris development preputial lamina clitoral prepuce epithelium"`: found Cunha et al. 2019b (clitoral development); no human clitoral preputial lamina study.
- Tan et al. 2023 (scRNA-seq of child and adult foreskin, PMID:37658288) came up but covers postnatal male foreskin only, so it is not cited.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq with spatial mapping (human fetal) — supports: preputial lamina epithelium (KRT14+ WNT3+) in the developing penis and clitoris, no sex-specific cell types.
- Liu X et al., "Human Glans and Preputial Development", Differentiation 2018 — PMID:30245194 (doi:10.1016/j.diff.2018.08.002) — evidence: histology and immunohistochemistry (human male fetal) — supports: preputial lamina forms from ~11 weeks and lies between prepuce and glans; ectodermal epithelial structure; canalises after birth.
- Cunha GR, Sinclair A, Cao M, Baskin LS, "Development of the human prepuce and its innervation", Differentiation 2019 — PMID:31654825 (doi:10.1016/j.diff.2019.10.002) — evidence: histology, immunohistochemistry, SEM (human male fetal, 9-17 weeks) — supports: preputial lamina forms by splitting of the glans epidermis, from 10-11 weeks.
- Cunha GR et al., "Clitoral development in the mouse and human", Differentiation 2019 — PMID:31731099 (doi:10.1016/j.diff.2019.07.006) — evidence: histology, immunohistochemistry (mouse and human) — supports: human clitoris has the parts of the penis except the urethra; mouse and human clitoral development differ (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Preputial squamous epithelial' and 'Epi_PrepuceSquamous_Fetal' labels and their KRT14/WNT3 markers (comment and notes only).

---
*Drafted by cap_tracking from work item `104_human-reproductive-system-cell-atlas_preputial-squamous-epithelial-cell`. Review before posting.*
