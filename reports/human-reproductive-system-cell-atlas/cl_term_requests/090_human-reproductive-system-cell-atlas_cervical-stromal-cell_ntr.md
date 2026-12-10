# CL new term request: stromal cell of cervix

**Preferred term label**
stromal cell of cervix

**Synonyms** (add reference(s), please)
- cervical stromal cell — EXACT
- cervical fibroblast — RELATED; atlas L4 labels "Mesen_CervixFibs" and "Mesen_CervixFib_Fetal" (Human Female Reproductive System Cell Atlas v1, Supplementary Table 2; doi:10.64898/2026.06.10.731198)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A stromal cell that is part of the uterine cervix. It is the main cell of the cervical stroma, a connective tissue rich in collagen that remodels during pregnancy so that the cervix can soften and dilate for birth (Shi et al., 2020; Tantengco and Menon, 2020). In humans, it expresses PDGFRA, DCN and HOXA13 (Cohen et al., 2026).

Definition xrefs: PMID:32549767; PMID:33049595; doi:10.64898/2026.06.10.731198

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Cervix stroma' in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
stromal cell (CL:0000499)

Suggested logical definition: 'stromal cell' (CL:0000499) and part_of some 'uterine cervix' (UBERON:0000002). This follows the existing organ series for the female reproductive tract and prostate, all direct children of CL:0000499: CL:0002132 stromal cell of ovary, CL:0002255 stromal cell of endometrium and CL:0002622 prostate stromal cell. The label follows CL:0002535 epithelial cell of cervix. UBERON has no term for the cervical stroma itself (OLS4 search, 2026-12-10), so the logical definition uses the cervix.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
uterine cervix (UBERON:0000002)

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903): terms defined by anatomy, requested now, with markers to be revisited once more atlas data is available. Sibling requests to follow: stromal cells of the vagina and the fallopian tube.

Why the term is needed: CL has no stromal cell or fibroblast term located in the cervix, so the atlas maps its cervical stroma to the bare CL:0000499 stromal cell. Labels covered: L3:Cervix stroma; L4:Mesen_CervixFibs (adult); L4:Mesen_CervixFib_Fetal ("Fetal cervical fibroblast").

Stromal cell or fibroblast as the parent: two of the three atlas labels say "fibroblast", and the atlas groups them under "Stromal-interstitial fibroblasts". This request uses stromal cell (CL:0000499) to match the existing organ stroma terms above. If CL editors prefer the series to sit under fibroblast (CL:0000057), that would be fine with us; the same choice should then apply to the vaginal and fallopian tube requests.

The term does not cover the smooth muscle cells of the cervical stroma (a separate request, cervical smooth muscle cell). The atlas lists MYH11 as a negative marker for this population.

Markers (Supplementary Table 2 of the atlas preprint): positive PDGFRA, DCN, HOXA13 and GATA2; negative RERGL, MCAM, MYH11 and FOXF1. The definition uses PDGFRA, DCN and HOXA13. GATA2 is left out because no supporting literature was found.
- HOXA13 rests on the atlas annotation only, and the literature does not clearly support it for the cervix. Taylor et al. (1997, PMID:9408238) report, for the adult mouse, "Hoxa-11 in the uterus and uterine cervix, and Hoxa-13 in the upper vagina", and that these genes "are expressed in the same pattern in the human" (abstract; full text not available). Later reviews summarise the mouse pattern as Hoxa13 in the cervix and vagina (e.g. Cunha et al., 2017, PMID:29053991). Human fetal immunostaining shows HOXA11 in the mesenchyme of the uterine corpus and, to a lesser extent, the endocervix (Cunha et al., 2017).
- The same atlas table lists HOXA13 as a negative marker and FOXF1 as a positive marker for vaginal stroma. This is the reverse of what Taylor et al. report (HOXA13 in the upper vagina). We ask CL editors to treat the HOXA13 marker as provisional; it will be checked against the atlas expression data once the atlas is on CAP.

Evidence basis for location claims:
- "part of the uterine cervix" — annotation only (rank 4): the atlas's adult set is 94% cervix by organ part; the fetal sets come from samples containing cervix. No spatial data was found.
- "main cell of the cervical stroma, rich in collagen, remodels during pregnancy" — reviews, human (PMID:32549767; PMID:33049595).

ASTA (Semantic Scholar) searches run:
- `"human cervix stromal fibroblasts single-cell RNA sequencing"` and `"single-cell atlas healthy human cervix fibroblasts stroma ectocervix endocervix"` (2019 onwards) — no study of healthy cervical stroma found.
- Snippet search: `"cervical stroma fibroblasts collagen extracellular matrix majority of the cervix cervical remodeling pregnancy"` — found the two reviews cited.
- Snippet search: `"HOXA13 expression cervix stroma vagina HOXA10 HOXA11 uterus Mullerian duct positional identity"` — mouse Hox axis (Taylor 1997, cited by several reviews) and human fetal HOXA11/ISL1 immunostaining (Cunha et al., 2017, PMID:29053991).
- Taylor et al. 1997 full text: not reachable (no PMC copy, no open-access location, not in ASTA). Its abstract was read via NCBI E-utilities.
- The atlas preprint's Supplementary Table 2 was read for the labels and markers.

**Key references**
- Shi JW et al., "Collagen at the maternal-fetal interface in human pregnancy", International Journal of Biological Sciences 2020 — PMID:32549767 — evidence: review (human) — supports: the cervical stroma is mainly fibroblasts, then smooth muscle cells, which secrete a collagen-rich matrix; it remodels through softening, ripening and dilation in pregnancy.
- Tantengco OAG, Menon R, "Contractile function of the cervix plays a role in normal and pathological pregnancy and parturition", Medical Hypotheses 2020 — PMID:33049595 — evidence: review (human) — supports: the cervical stroma is composed mainly of collagen and extracellular matrix, and its matrix is remodelled as the cervix softens before birth.
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Cervix stroma' labels and the marker list (Supplementary Table 2).
- Taylor HS, Vanden Heuvel GB, Igarashi P, "A conserved Hox axis in the mouse and human female reproductive system: late establishment and persistent adult expression of the Hoxa cluster genes", Biology of Reproduction 1997 — PMID:9408238 — evidence: expression study (mouse; human pattern stated in the abstract; full text not available) — supports: in the adult, Hoxa11 in the uterus and cervix and Hoxa13 in the upper vagina (notes only; it does not support HOXA13 in cervical stroma).
- Cunha GR et al., "Molecular mechanisms of development of the human fetal female reproductive tract", Differentiation 2017 — PMID:29053991 — evidence: immunohistochemistry (human fetal) — supports: HOXA11 in uterine corpus mesenchyme and, less, the endocervix (notes only).
