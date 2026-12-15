# CL new term request: stromal cell of vagina

**Preferred term label**
stromal cell of vagina

**Synonyms** (add reference(s), please)
- vaginal stromal cell — EXACT
- vaginal fibroblast — RELATED; atlas L4 labels "Mesen_VaginaFibs", "Mesen_VaginaFib_Upper_Fetal" and "Mesen_VaginaFib_Lower_Fetal" (Human Female Reproductive System Cell Atlas v1, Supplementary Table 2; doi:10.64898/2026.06.10.731198)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A stromal cell that is part of the vagina, whose connective tissue forms the lamina propria beneath the stratified squamous epithelium and the adventitia outside the smooth muscle layer (Hu et al., 2013).

Definition xrefs: PMID:23915857

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Vagina stroma' in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
stromal cell (CL:0000499)

Suggested logical definition: 'stromal cell' (CL:0000499) and part_of some 'vagina' (UBERON:0000996). This matches "stromal cell of cervix" (#3925) and the existing organ stroma terms that are direct children of CL:0000499 (CL:0002132 stromal cell of ovary, CL:0002255 stromal cell of endometrium, CL:0002622 prostate stromal cell). CL has no vaginal stromal or fibroblast term; its vaginal terms are epithelial (CL:1001578 vagina squamous cell, CL:0000436 vaginal lubricant secreting cell).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
vagina (UBERON:0000996)

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903): terms defined by anatomy, requested now, with markers to be revisited once more atlas data is available. Sibling of "stromal cell of cervix" (#3925); the same choice of parent (stromal cell or fibroblast) should apply to both.

Why the term is needed: CL has no stromal cell or fibroblast term located in the vagina, so the atlas maps its vaginal stroma to the bare CL:0000499 stromal cell. Labels covered: L3:Vagina stroma; L4:Mesen_VaginaFibs (adult); L4:Mesen_VaginaFib_Upper_Fetal ("Fetal upper vaginal stromal fibroblast"); L4:Mesen_VaginaFib_Lower_Fetal ("Fetal lower vaginal stromal fibroblast").

Anatomical location: the term is placed in the vagina as a whole. The atlas annotates vaginal adventitial fibroblasts as a separate population ("Vaginal Adventitial fibroblasts"), so its "Vagina stroma" may correspond to the lamina propria, but the atlas does not state this. If it is confirmed, the logical definition could use UBERON:0005205 lamina propria of vagina instead, and the adventitial fibroblasts would be a separate subtype.

Upper and lower fetal vagina: the atlas separates fetal stromal fibroblasts of the upper and lower vagina. These are treated here as states of one type, not as separate terms. Location data for the lower fetal label is unusual (96% of its cells are from samples labelled "Gonad_and_extragonadal"), which should be checked when the atlas is on CAP.

Markers (Supplementary Table 2 of the atlas preprint): adult positive PDGFRA, DCN and FOXF1; negative RERGL, MCAM, RGS5, HOXA13 and EMX2; fetal upper SRD5A2 and FENDRR; fetal lower SRD5A2 and GAP43. The definition has no marker sentence yet, to be added once the atlas data is on CAP:
- PDGFRA and DCN mark fibroblasts generally.
- FOXF1 (positive here, negative for cervical stroma in the same table) would separate vaginal from cervical stroma. Its only literature support found is in fetal mouse, where Foxf1a "extended into the mesenchymal stroma of ejaculatory duct and vagina" (Abler et al., 2011, PMID:21905163).
- HOXA13 is listed as negative, but Taylor et al. (1997, PMID:9408238; abstract) report Hoxa-13 "in the upper vagina" in the adult mouse and the same pattern in human. The atlas lists HOXA13 as positive for cervical stroma (#3925), so the two tables are the reverse of the published pattern. This needs checking against the atlas expression data.

Evidence basis for location claims:
- "part of the vagina" — annotation only (rank 4): the adult set is 100% vagina by organ part; the upper fetal set is 55% vagina. No spatial data was found.
- "connective tissue forms the lamina propria beneath the stratified squamous epithelium and the adventitia outside the smooth muscle layer" — histology of the human anterior vaginal wall (PMID:23915857).

ASTA (Semantic Scholar) searches run:
- `"single-cell RNA sequencing human vaginal wall fibroblasts lamina propria"` (2019 onwards) — found a single-cell study of vaginal wall stromal cells in pelvic organ prolapse (Wang et al., 2026, PMID:42939442), which resolves nine fibroblast subpopulations but does not localise them; not cited.
- Snippet search: `"vaginal wall layers epithelium lamina propria fibroblasts muscularis adventitia"` — found the histology cited.
- Snippet search: `"FOXF1 expression vagina mesenchyme stroma fibroblasts"` — fetal mouse lower urogenital tract atlas only.
- The atlas preprint's Supplementary Table 2 was read for the labels and markers.

**Key references**
- Hu JM et al., "Vasoactive intestinal peptide expression in the vaginal anterior wall of patients with pelvic organ prolapse", Taiwanese Journal of Obstetrics & Gynecology 2013 — PMID:23915857 — evidence: histology (human) — supports: the vaginal mucosa is squamous epithelium over a lamina propria principally of connective tissue, and the rest of the wall is muscularis and adventitia.
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Vagina stroma' labels and the marker list (Supplementary Table 2; comment and notes only).
- Abler LL et al., "A High Resolution Molecular Atlas of the Fetal Mouse Lower Urogenital Tract", Developmental Dynamics 2011 — PMID:21905163 — evidence: in situ hybridisation (fetal mouse) — supports: Foxf1a in vaginal mesenchymal stroma (notes only).
- Taylor HS, Vanden Heuvel GB, Igarashi P, "A conserved Hox axis in the mouse and human female reproductive system", Biology of Reproduction 1997 — PMID:9408238 — evidence: expression study (mouse; human pattern stated in the abstract) — supports: Hoxa13 in the upper vagina (notes only).
