# CL new term request: Mullerian duct mesenchymal cell

*Drafted from work item `084_human-reproductive-system-cell-atlas_paramesonephric-mullerian-duct-stromal-f` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. Body for CL issue #3935 (opened 2026-12-10 with an empty body).*

**Preferred term label**
Mullerian duct mesenchymal cell

**Synonyms** (add reference(s), please)
- paramesonephric duct mesenchymal cell — EXACT
- Mullerian duct mesenchyme cell — EXACT; "Müllerian duct mesenchyme" (PMID:21490063; PMID:41407855)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A mesenchymal cell that is part of the Mullerian duct, where it surrounds the Mullerian duct epithelium in the embryo and fetus. This cell type is the target of anti-Mullerian hormone: in males, anti-Mullerian hormone signalling through its receptor on this cell drives regression of the adjacent duct epithelium. In females, the cell persists and, in mouse, gives rise to most of the mesenchyme of the oviduct and to stromal and smooth muscle cells on the anti-mesometrial side of the uterus. In human, this cell type is characterised by expression of AMHR2 and CNTN1.

Definition xrefs: PMID:41407855; PMID:21490063; PMID:31232694; PMID:36204418

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Mullerian duct stroma' (L3) and 'Mesen_MullerianFib' (L4) in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026). In the developing human reproductive tract, an AMHR2+ CNTN1+ Mullerian duct mesenchyme is identified up to about 9-10 weeks post-conception (PMID:41407855). In mouse, the Wolffian duct mesenchyme also contributes to the uterus, on the mesometrial side (PMID:36204418), so this cell is not the only source of mesenchyme in the female reproductive tract.

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
mesenchymal cell (CL:0008019)

Suggested logical definition: 'mesenchymal cell' (CL:0008019) and part_of some 'Mullerian duct' (UBERON:0003890). This follows the organ stroma terms, which are defined as their genus part_of the organ (e.g. CL:0002132 stromal cell of ovary, CL:0002255 stromal cell of endometrium). UBERON's Mullerian duct is a mesoderm-derived tube, not only an epithelium (contrast UBERON:0013247 male paramesonephric duct, an epithelial tube), so its mesenchyme can be part of it. The axiom does not reach cells after the duct has formed the oviduct and uterus, as the duct is part of the embryo, and it excludes the adjacent Wolffian duct mesenchyme. UBERON has no term for the Mullerian duct mesenchyme itself (OLS4 search, 2026-12-10), so the logical definition uses the duct.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
Mullerian duct (UBERON:0003890)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903).

Why the term is needed: CL has no cell type for the Mullerian (paramesonephric) duct or its mesenchyme (OLS4 searches for "Mullerian", "Mullerian duct mesenchyme" and "paramesonephric duct fibroblast", 2026-12-10). The atlas maps this population to the bare fibroblast (CL:0000057). Labels covered: L3:Mullerian duct stroma; L4:Mesen_MullerianFib.

Label and parent differ from the atlas labels, which call this population stroma ('Mullerian duct stroma') or fibroblasts ('Mesen_MullerianFib'). The literature calls it Mullerian duct mesenchyme (PMID:21490063; PMID:41407855). It is an embryonic and fetal precursor, not a mature fibroblast. So this request uses mesenchymal cell (CL:0008019), whose definition ("a non-polarised cell precursor cell that is part of some mesenchyme") fits. The label follows UBERON's "Mullerian duct" (UBERON:0003890). If CL editors prefer fibroblast (CL:0000057) as the parent, a label such as "Mullerian duct fibroblast" would match. The name "paramesonephric (Mullerian) duct stromal fibroblast" is our team's working name from a curator list, not an atlas label, so it is not offered as a synonym.

The atlas authors' rationale calls this "the progenitor mesenchyme of the entire upper female tract". That is too strong for the definition. Mouse lineage tracing shows that Amhr2+ Mullerian duct mesenchyme gives rise to most oviduct mesenchyme but only the anti-mesometrial side of the uterus. The mesometrial side comes from Wolffian duct mesenchyme (PMID:36204418). The definition says only what the mouse tracing shows, and says it is mouse.

Markers: AMHR2 and CNTN1 come from the atlas authors' rationale on CAP and match Lorenzi et al. (2025), who report "AMHR2 + CNTN1 + mesenchyme" for the human Mullerian duct up to about 9-10 PCW (PMID:41407855). Amhr2 in Mullerian duct mesenchyme is well established in mouse (PMID:21490063; PMID:31232694). The atlas's full marker list (Supplementary Table 2) was not available for this draft.

Atlas labels: 'Mullerian duct stroma' (L3) and 'Mesen_MullerianFib' (L4), 4,942 cells, from the atlas's cell annotation (Supplementary Table 2 and the cellxgene objects at reproductivecellatlas.org). The preprint's main text does not name them; it refers prenatal cell types to Lorenzi et al. In the atlas, 67% of these cells carry the Lorenzi et al. label for Mullerian mesenchyme, so the population is the one Lorenzi et al. describe.

Evidence basis for location/lineage claims:
- "part of the Mullerian duct, surrounding the duct epithelium": direct (rank 1). Amhr2-Cre reporter histology, mouse (PMID:21490063). Human: scRNA-seq mapped onto in situ sequencing and Visium (PMID:41407855; the figure panel for this population was not checked).
- "in males, AMH signalling through its receptor on this cell drives regression of the duct epithelium": genetic knockouts and review of the literature, mouse (PMID:31232694; PMID:21490063).
- "in mouse, gives rise to most oviduct mesenchyme and anti-mesometrial uterine stroma and smooth muscle": direct (rank 1). Amhr2-Cre genetic lineage tracing, mouse (PMID:36204418).
- "…and smooth muscle" (myometrium): direct (rank 1) but confounded. Amhr2-Cre (Misr2-Cre) lineage tracing labels both endometrial stroma and myometrium, mouse (PMID:31232694, Figure 1—figure supplement 1A; PMID:22970108, Figures 2B and 3). The Cre is not inducible, and Amhr2 is itself switched on in the myometrium after birth (PMID:31232694; PMID:22970108), so the labelling cannot fully separate descent from Mullerian duct mesenchyme from later Amhr2 expression. The restriction to the anti-mesometrial side rests on PMID:36204418.
- "derived from coelomic epithelium" (not in the definition): inferred (rank 3). Trajectory analysis, human (PMID:41407855).

ASTA (Semantic Scholar) searches run (2026-12-10):
- Snippet search: `"Amhr2 expressed in Mullerian duct mesenchyme regression anti-Mullerian hormone receptor"`: found Saatcioglu et al. 2019 and Moses et al. 2022 (mouse).
- Snippet search: `"human fetal Mullerian duct mesenchyme single-cell RNA sequencing stroma AMHR2"`: found Lorenzi et al. 2025 (human AMHR2+ CNTN1+ mesenchyme) and Zhao et al. 2022 (mouse lineage tracing).
- Snippet search: `"Mullerian duct mesenchyme gives rise to uterine stroma myometrium oviduct lineage tracing Amhr2-Cre"`: found Kobayashi et al. 2011, Zhao et al. 2022 and Ghosh et al. 2020.
- Snippet search: `"CNTN1 Mullerian duct mesenchyme"`: only Lorenzi et al. 2025 links CNTN1 to this population.
- No study of this population in the adult was found. Its presence in adult tissue is not claimed.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium; trajectory analysis (human fetal) — supports: AMHR2+ CNTN1+ Mullerian duct mesenchyme up to about 9-10 PCW; derivation from coelomic epithelium (notes only).
- Kobayashi A et al., "β-Catenin is essential for Müllerian duct regression during male sexual differentiation", Development 2011 — PMID:21490063 — evidence: Amhr2-Cre reporter histology and conditional knockout (mouse) — supports: Amhr2 expressed in the Mullerian duct mesenchyme along the length of the duct, in both sexes; its role in duct regression.
- Saatcioglu HD et al., "Single-cell sequencing of neonatal uterus reveals an Misr2+ endometrial progenitor indispensable for fertility", eLife 2019 — PMID:31232694 — evidence: summary of genetic studies in its introduction (mouse) — supports: Mullerian duct epithelial regression in males is driven by paracrine signals from Amhr2+ mesenchyme responding to AMH.
- Zhao F et al., "Contribution of the Wolffian duct mesenchyme to the formation of the female reproductive tract", bioRxiv 2022 (indexed in PubMed; a journal version was not checked) — PMID:36204418 (doi:10.1101/2022.02.16.480738) — evidence: Amhr2-Cre and Gli1-based genetic lineage tracing (mouse) — supports: Amhr2+ Mullerian duct mesenchyme gives rise to most oviduct mesenchyme and to the anti-mesometrial side of the uterus; the Wolffian duct mesenchyme gives rise to the mesometrial side.
- Huang CC, Orvis GD, Wang Y, Behringer RR, "Stromal-to-epithelial transition during postpartum endometrial regeneration", PLoS ONE 2012 — PMID:22970108 — evidence: Amhr2-Cre; R26R genetic fate mapping (mouse) — supports: Amhr2-Cre-marked cells give endometrial stromal and myometrial cells in the adult uterus, never luminal or glandular epithelium; notes Amhr2 is expressed in adult myometrium (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Mullerian duct stroma' and 'Mesen_MullerianFib' labels (comment only).

---
*Drafted by cap_tracking from work item `084_human-reproductive-system-cell-atlas_paramesonephric-mullerian-duct-stromal-f`. Review before posting.*
