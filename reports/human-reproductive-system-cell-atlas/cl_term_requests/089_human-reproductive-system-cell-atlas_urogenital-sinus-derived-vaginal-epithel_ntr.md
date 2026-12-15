# CL new term request: urogenital sinus-derived vaginal epithelial cell

*Drafted from work item `089_human-reproductive-system-cell-atlas_urogenital-sinus-derived-vaginal-epithel` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. Body for CL issue #3949 (opened 2026-12-11, titled "urogenital sinus-derived vaginal epithelial cell").*

**Preferred term label**
urogenital sinus-derived vaginal epithelial cell

**Synonyms** (add reference(s), please)
[none proposed: no cell-level synonym was found in the literature; see notes]

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
An endo-epithelial cell that is part of the epithelium of the vagina and derives from the endodermal epithelium of the urogenital sinus, not from the Mullerian duct. In the human fetus, urogenital sinus epithelial cells invade the Mullerian epithelium of the developing vagina in the 9th to 12th weeks of development, and the Mullerian cells are then eliminated in the 12th to 15th weeks (PMID:40850930). In mouse, this cell is lost from the vagina after birth and remains only in the vulva (PMID:20638775). In human, this cell type is characterised by expression of FOXA1 (PMID:28918284), and in fetal single-cell data by FOXA1 and PRAC1 (PMID:41407855).

Definition xrefs: PMID:40850930; PMID:20638775; PMID:28918284; PMID:41407855

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Vaginal urogenital sinus-derived epithelial' (L3) and 'Epi_Vagina_Lower_Fetal' (L4) in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026). How much of the human vaginal epithelium comes from the urogenital sinus has long been debated. Histology and PAX2/FOXA1 immunostaining of fetuses suggest that urogenital sinus epithelium lines the whole vagina, from the introitus to the cervix, by about 21 weeks (PMID:28918284; PMID:40850930). Fetal single-cell data still distinguish a Mullerian-derived DLX5+ TP63+ vaginal epithelium from this cell type up to 21 PCW (PMID:41407855). Adult mouse vaginal epithelium is Mullerian-derived (PMID:20638775).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
endo-epithelial cell (CL:0002076)

Suggested logical definition: 'endo-epithelial cell' (CL:0002076) and part_of some 'epithelium of vagina' (UBERON:0001344).
- The genus records the origin. Endo-epithelial cell is "an epithelial cell derived from endoderm". The urogenital sinus epithelium is endoderm-derived (UBERON:0004902 is_a endoderm-derived structure), while the Mullerian duct is mesoderm-derived (UBERON:0003890 is_a mesoderm-derived structure). So the axiom separates this cell from Mullerian vaginal epithelium without a new relation.
- This follows epithelial cell of prostate (CL:0002231), another urogenital sinus derivative that sits under endo-epithelial cell.
- Optional extra axiom: develops_from (RO:0002202) some 'urogenital sinus epithelium' (UBERON:0004902).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
epithelium of vagina (UBERON:0001344)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903). Related requests: urogenital sinus mesenchymal cell (#3943), smooth muscle cell of urogenital sinus (#3946), Mullerian duct epithelial cell (#3942).

Why the term is needed: CL has no way to say where vaginal epithelium comes from. Its only vaginal epithelial term, vagina squamous cell (CL:1001578, "Squamous cell of vaginal epithelium"), covers neither origin. The atlas maps this population to secretory epithelial cell (CL:1100001). We found no evidence that these cells are secretory, so that mapping looks wrong. OLS4 search "vaginal epithelial cell" in CL, 2026-12-11: only CL:1001578 and general epithelial terms.

Please check the scope. The extent of this cell in the human vagina is disputed:
- Classic view (Koff, 1933): the upper four-fifths of the vagina is Mullerian and the lower fifth comes from the urogenital sinus.
- Bulmer (1957): the urogenital sinus forms the whole lining.
- Robboy et al. (2017): by PAX2 (Mullerian) and FOXA1 (urogenital sinus) immunostaining, the boundary moves cranially from the caudal end of the vaginal plate at 12 weeks to the cervix by 21 weeks, so "the entire vaginal epithelium was FOXA1-reactive and PAX2-negative" (PMID:28918284).
- Hülsman et al. (2025): 3D reconstructions show urogenital cells invading the Mullerian epithelium and the Mullerian cells being eliminated, until "the vaginal epithelium consists of urogenital cells only" (PMID:40850930).
- Lorenzi et al. (2025): fetal single-cell and spatial data at 9-21 PCW still show two vaginal epithelia, Mullerian-derived DLX5+ TP63+ and urogenital sinus-derived FOXA1+ PRAC1+ (PMID:41407855).

So the definition does not say "lower vagina". It defines the cell by origin. If the full-replacement view holds, most or all adult human vaginal epithelial cells fall under this term. That is a reason the term is useful, but CL editors may want to look at how it relates to vagina squamous cell (CL:1001578). We do not propose a subclass link either way.

Species difference: in mouse, lineage tracing with Cre lines for each epithelium shows that the urogenital sinus part of the vagina shrinks after birth. At puberty, urogenital sinus epithelium is "detected only in the vulva, but not in the vagina" (PMID:20638775). Human and mouse differ in the opposite direction.

The atlas population:
- 'Epi_Vagina_Lower_Fetal' (L4) under 'Vaginal urogenital sinus-derived epithelial' (L3), 12,094 cells, from our team's curator list.
- Organ-part breakdown: "uterus, cervix, vagina" samples 0.77 and "fallopian tube, uterus, cervix, vagina" 0.09.
- The L4 name says the cells are fetal and from the lower vagina, consistent with Lorenzi et al.'s urogenital sinus-derived vaginal epithelium. We did not check whether the atlas has an adult population of this cell.

Markers: FOXA1 and PRAC1 come from the atlas authors' rationale on CAP and match Lorenzi et al. (2025): "urogenital sinus-derived FOXA1 + PRAC1 + epithelium" (PMID:41407855). FOXA1 is the established immunohistochemical marker of urogenital sinus epithelium in the human fetal vagina (PMID:28918284; PMID:30236463). PRAC1 has only the single-cell evidence. Lorenzi et al. also report ESR1 upregulation in the lower vaginal epithelium after 10 PCW (PMID:41407855). We left that out as it is not specific. Expression in the atlas cells was not checked.

Synonyms: Lorenzi et al. use "vaginal plate epithelium" as a cell-type grouping for >10 PCW female fetuses. Robboy et al. say the vaginal plate arises from both Mullerian and urogenital sinus epithelium (PMID:28918284). So "vaginal plate epithelial cell" is not offered as a synonym. "Sinus vagina" (PMID:20638775) names the mouse structure, not the cell.

Evidence basis for location/lineage claims:
- "derives from the urogenital sinus epithelium, not the Mullerian duct": human, direct (rank 1). PAX2/FOXA1 immunohistochemistry of serial fetal specimens (PMID:28918284) and histology with 3D reconstruction (PMID:40850930). No genetic lineage tracing is possible in human.
- "urogenital sinus cells invade the Mullerian epithelium in the 9th-12th weeks and Mullerian cells are eliminated in the 12th-15th weeks": direct (rank 1). Histology and 3D reconstruction, human (PMID:40850930): "We have tracked the penetration and spreading of the sinusal cells into the Müllerian epithelium in the 9th-12th week, and the subsequent elimination of the Müllerian cells from the mixed cell population by the vaginal plates in the 12th-15th week", with replacement complete "in the 16th week". Robboy et al. place the PAX2/FOXA1 boundary at the caudal end of the vaginal plate at 12 weeks, moving to the cervix by 21 weeks (PMID:28918284). So the two papers disagree on when replacement ends (16 versus 21 weeks); they may also count age differently ("weeks of development" versus gestational age).
- "in mouse, lost from the vagina after birth, remains in the vulva": direct (rank 1). Genetic lineage tracing (Cre reporter lines for Mullerian, Wolffian and urogenital sinus epithelia), mouse (PMID:20638775).
- "FOXA1+ PRAC1+ in fetal single-cell data": scRNA-seq with spatial mapping, human (PMID:41407855).

ASTA (Semantic Scholar) searches run (2026-12-11):
- Snippet search in Lorenzi et al. 2025: `"urogenital sinus-derived vaginal epithelium FOXA1 PRAC1 vaginal plate lower vagina"` and `"vaginal plate epithelium FOXA1 PRAC1 lower vagina urogenital sinus-derived epithelium spatial location"`: found the FOXA1+ PRAC1+ and DLX5+ TP63+ vaginal epithelia and the "vaginal plate epithelium" grouping.
- Snippet search: `"human vaginal epithelium origin urogenital sinus FOXA1 Müllerian replaced caudal to cranial Cunha Robboy"`: found Robboy et al. 2017, Cunha et al. 2017, Cunha et al. 2018, Cunha et al. 2019, Kurita 2010 and Hülsman et al. 2025.
- Snippet search: `"sinovaginal bulb vaginal plate lower vagina urogenital sinus epithelium human development"`: found textbook accounts (sinovaginal bulb, lower vagina from urogenital sinus) and Thomas 2019's summary of Robboy et al.
- Reich and Fritsch (2014), cited by Cunha et al. as arguing that the upper vagina is Mullerian, was not read.

**Key references**
- Robboy SJ, Kurita T, Baskin L, Cunha GR, "New insights into human female reproductive tract development", Differentiation 2017 — PMID:28918284 (doi:10.1016/j.diff.2017.08.002) — evidence: PAX2/FOXA1 immunohistochemistry, serial fetal specimens 5-22 weeks (human) — supports: urogenital sinus (FOXA1+) epithelium replaces Mullerian (PAX2+) epithelium cranially; entire vaginal epithelium FOXA1+ by 21 weeks; FOXA1 as marker.
- Hülsman CJM et al., "The Development of the Human Female Reproductive Tract: Part 2—Vagina", Clin Anat 2025 — PMID:40850930 (doi:10.1002/ca.70015) — evidence: histology and 3D reconstruction (human embryos and fetuses) — supports: urogenital epithelial cells invade the Mullerian vaginal epithelium in the 9th-12th weeks; Mullerian cells eliminated in the 12th-15th weeks; vaginal epithelium then consists of urogenital cells only.
- Kurita T, "Developmental origin of vaginal epithelium", Differentiation 2010 — PMID:20638775 (doi:10.1016/j.diff.2010.06.007) — evidence: genetic lineage tracing (mouse) — supports: adult mouse vaginal epithelium is Mullerian; urogenital sinus epithelium remains only in the vulva.
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium (human fetal) — supports: urogenital sinus-derived FOXA1+ PRAC1+ and Mullerian-derived DLX5+ TP63+ vaginal epithelia at 9-21 PCW.
- Cunha GR et al., "Development of the human female reproductive tract", Differentiation 2018 — PMID:30236463 (doi:10.1016/j.diff.2018.09.001) — evidence: review and immunohistochemistry (human) — supports: FOXA1 as an endodermal urogenital sinus epithelial marker; history of the Koff/Bulmer debate (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Vaginal urogenital sinus-derived epithelial' and 'Epi_Vagina_Lower_Fetal' labels (comment and notes only).

---
*Drafted by cap_tracking from work item `089_human-reproductive-system-cell-atlas_urogenital-sinus-derived-vaginal-epithel`. Review before posting.*
