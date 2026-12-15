# CL new term request: epithelial cell of Mullerian duct

*Drafted from work item `085_human-reproductive-system-cell-atlas_paramesonephric-mullerian-duct-epithelia` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. The Mullerian partner of CL:0020121 (epithelial cell of mesonephric duct), and the epithelial partner of the Mullerian duct mesenchymal cell request (CL issue #3935). To be filed as a new issue; #3939 was first created from this checklist item in #3903 but now holds the mesonephric duct mesenchymal cell request.*

**Preferred term label**
epithelial cell of Mullerian duct

**Synonyms** (add reference(s), please)
- Mullerian duct epithelial cell — EXACT; "Müllerian duct epithelium" (PMID:24560999; PMID:41407855)
- paramesonephric duct epithelial cell — EXACT

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A duct epithelial cell that is part of the Mullerian (paramesonephric) duct in the embryo and fetus, where it forms the epithelial tube of the duct. In chick and mouse, this cell derives from the coelomic epithelium at the anterior end of the mesonephros (PMID:17070514). In females, it gives rise to the epithelium of the oviduct, uterus, cervix and upper vagina; in males, it is eliminated when anti-Mullerian hormone drives regression of the duct (PMID:24560999). In human, this cell type is characterised by expression of WNT7A and SOX17, and is found up to about 9-10 weeks post-conception (PMID:41407855).

Definition xrefs: PMID:41407855; PMID:17070514; PMID:24560999

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
duct epithelial cell (CL:0000068)

Suggested logical definition: 'duct epithelial cell' (CL:0000068) and part_of some 'Mullerian duct' (UBERON:0003890). This matches CL:0020121 epithelial cell of mesonephric duct, which uses the same genus. The atlas currently maps this population to the bare epithelial cell (CL:0000066).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
Mullerian duct (UBERON:0003890)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903). Companion to the Mullerian duct mesenchymal cell request (#3935); the two should be reviewed together.

Why the term is needed: CL has the epithelial cell of the mesonephric duct (CL:0020121) but nothing for the Mullerian duct epithelium (OLS4 searches for "Mullerian duct epithelial cell" and "paramesonephric" in CL, 2026-12-11). The atlas maps this population to the bare epithelial cell (CL:0000066).

Atlas label: L3 'Epi_Mullerian_Undiff' (3,605 cells; organ-part breakdown Gonad_and_extragonadal 0.35, Whole_tract 0.16), from the atlas's cell annotation on CAP (Human Female Reproductive System Cell Atlas v1, Cohen et al., 2026, doi:10.64898/2026.06.10.731198). The preprint's main text does not name the label; it refers prenatal cell types to Lorenzi et al. (2025).

Type or state: the atlas label says "Undiff" (undifferentiated). Lorenzi et al. (2025) describe an "undifferentiated Müllerian epithelium" at 6-8 PCW, before the duct epithelium becomes fallopian or uterocervical epithelium (PMID:41407855). So the label marks the embryonic duct stage, which is what this term covers. The later fetal uterocervical epithelium (atlas label 'Epi_Uterocervical_Fetal') is a derivative of this cell, not the same cell, and is not covered here.

Markers: WNT7A and SOX17 come from our team's curator list and match Lorenzi et al. (2025), who report "WNT7A + SOX17 + epithelium" for the human Mullerian duct up to about 9-10 PCW, with WNT7A shown by smFISH (PMID:41407855). In mouse, Wnt7a and Lhx1 are expressed in the Mullerian duct epithelium (PMID:24560999; PMID:33763415). The atlas's own marker list was not checked for this draft, and expression in the atlas cells was not checked.

Evidence basis for location/lineage claims:
- "part of the Mullerian duct, forming its epithelial tube": direct (rank 1). smFISH for WNT7A marking the duct epithelium, human (PMID:41407855); Wnt7a-Cre in Mullerian duct epithelium, mouse (PMID:24560999).
- "derives from the coelomic epithelium at the anterior end of the mesonephros": direct (rank 1). Lineage tracing, chick and mouse (PMID:17070514), which also excludes a contribution from the Wolffian duct. Human: trajectory analysis from coelomic epithelium (rank 3; PMID:41407855).
- "in females, gives rise to the epithelium of the oviduct, uterus, cervix and upper vagina": direct (rank 1) in mouse. Wnt7a-Cre conditional knockout of Lhx1 removes the epithelial lineages derived from the duct (PMID:24560999).
- "in males, eliminated by AMH-driven duct regression": established; reviewed in PMID:24560999 (introduction).
- "found up to about 9-10 PCW" in human: scRNA-seq with spatial mapping (PMID:41407855).

ASTA (Semantic Scholar) searches run (2026-12-11):
- Snippet search in Lorenzi et al. 2025: `"Mullerian duct epithelium markers PAX8 LHX1 WNT7A human fetal single-cell epithelial"`: found the WNT7A+ SOX17+ epithelium, smFISH and coelomic-epithelium trajectory passages.
- Snippet search: `"Müllerian duct epithelium derived from coelomic epithelium lineage tracing gives rise to oviduct uterine cervical vaginal epithelium Wnt7a Lhx1"`: found Huang et al. 2014, Santana-Gonzalez et al. 2021 and Harada & Akita 2023 (mouse).
- Snippet search: `"Müllerian duct epithelium arises from coelomic epithelium not Wolffian duct cell lineage analysis Orvis Behringer Guioli"`: found citations to Guioli et al. 2007 and Orvis & Behringer 2007; Guioli et al. abstract read directly.
- No study of this population in human adults; it is an embryonic and fetal cell.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium; smFISH; trajectory analysis (human fetal) — supports: WNT7A+ SOX17+ Mullerian duct epithelium up to about 9-10 PCW; undifferentiated Mullerian epithelium at 6-8 PCW; coelomic origin (inferred).
- Guioli S, Sekido R, Lovell-Badge R, "The origin of the Mullerian duct in chick and mouse", Dev Biol 2007 — PMID:17070514 (doi:10.1016/j.ydbio.2006.09.046) — evidence: lineage tracing (chick, mouse) — supports: the duct epithelium derives from coelomic epithelium at the anterior mesonephros, with no significant Wolffian duct contribution.
- Huang CC, Orvis GD, Kwan KM, Behringer RR, "Lhx1 is required in Müllerian duct epithelium for uterine development", Dev Biol 2014 — PMID:24560999 (doi:10.1016/j.ydbio.2014.01.025) — evidence: Wnt7a-Cre conditional knockout (mouse) — supports: female tract epithelia derive from the duct epithelium; Lhx1 in duct epithelium; AMH-driven regression in males.
- Santana-Gonzalez L et al., "Mechanistic Drivers of Müllerian Duct Development and Differentiation Into the Oviduct", Front Cell Dev Biol 2021 — PMID:33763415 (doi:10.3389/fcell.2021.605301) — evidence: review (mouse, chick, human) — supports: Wnt7a in the mouse duct epithelium (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the atlas this population comes from (notes only; the label itself is from the atlas's annotation on CAP).

---
*Drafted by cap_tracking from work item `085_human-reproductive-system-cell-atlas_paramesonephric-mullerian-duct-epithelia`. Review before posting.*
