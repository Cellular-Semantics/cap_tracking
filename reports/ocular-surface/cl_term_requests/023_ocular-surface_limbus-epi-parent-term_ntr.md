# CL new term request: corneal limbus epithelial cell

*Parent-term companion to the request drafted from work item `023_ocular-surface_limbus-epi` (`023_ocular-surface_limbus-epi_ntr.md`) — atlas: Ocular surface, project_id: 1077. This request has no work item of its own. Evidence dossier: `reports/ocular-surface/evidence/023_ocular-surface_limbus-epi.md`.*

**Preferred term label**
corneal limbus epithelial cell

**Synonyms** (add reference(s), please)
- limbal epithelial cell (exact) — PMID:35858321
- corneal limbal epithelial cell (exact) — [no reference]

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A stratified squamous epithelial cell that is part of the epithelium of the corneal limbus, the border zone between the cornea and the sclera where the corneal and conjunctival epithelia meet. The limbal epithelium is stratified into basal, wing and superficial layers, and its basal layer holds the limbal epithelial stem cells (PMID:2424919). Limbal epithelial cells have expression profiles that reflect this transitional location: limbal wing cells are transcriptionally closer to corneal epithelial cells, whereas limbal basal and superficial cells are closer to their conjunctival counterparts (PMID:35858321).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
stratified squamous epithelial cell (CL:0000240) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000240

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
corneo-scleral junction (UBERON:0006761; exact synonym "corneal limbus") — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0006761

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
This is a grouping term for the epithelial cells of the corneal limbus, defined by location; the limbal layers have different marker profiles (PMID:35858321), so no single marker set defines it. Proposed children:
- limbal epithelial stem cell of cornea (CL:4033093), the existing basal stem cell term, which now sits under epithelial fate stem cell (CL:0000036) with no limbal or epithelial grouping above it. The editors may also want to align its label with this one.
- corneal limbal wing epithelial cell, requested in a companion issue (KRT15+ KRT12+ GJB6+; PMID:35858321).
- a corneal limbal superficial epithelial cell could follow later. van Zyl et al. describe a limbal superficial population (PMID:35858321). This atlas gives no evidence for it: its Limbus_superficial_TDC_like label (https://celltype.info/project/1077/dataset/3580/label/985778) has the wing profile instead, and is cited in the wing request.

The label says "corneal limbus" because other structures are also called a limbus, for example the spiral limbus of the cochlea (UBERON:0002276), whose epithelium includes the interdental cell of cochlea (CL:0002172). "Corneal limbus" is an exact synonym of UBERON:0006761 corneo-scleral junction in Uberon.

The term is also needed for limbal labels that don't fit a single layer. In CAP project 1077:
- Limbus_Epi (https://celltype.info/project/1077/dataset/3581/label/986066) is mostly limbal wing cells but includes other limbal cells.
- Limbus_suprabasal_eTAC_CorFate (https://celltype.info/project/1077/dataset/3580/label/985771; 28,791 cells) is suprabasal limbal epithelium leaning corneal (KRT12 75%, TP63 5%).
- Limbus_suprabasal_eTAC_ConjFate (https://celltype.info/project/1077/dataset/3580/label/985773; 29,438 cells) leans conjunctival (IGFBP3 78%, KRT12 25%) and sits between the basal and suprabasal states.

All three come mainly from limbus samples. They map here, not to the wing term or to the stem cell term. The two eTAC labels appear in dataset 3578 as Limbus_Epi-C2 (https://celltype.info/project/1077/dataset/3578/label/985637) and Limbus_Epi-C1 (https://celltype.info/project/1077/dataset/3578/label/985638). Despite "eTAC" in their names, almost none of their cells were cycling (TK1 1.6 to 1.8%, against 23.5% in the atlas's corneal TAC label).

Evidence basis for location/lineage claims:
- "part of the epithelium of the corneal limbus, where the corneal and conjunctival epithelia meet" — direct (rank 1): single-nucleus RNA-seq of separately dissected corneoscleral tissue with in situ hybridisation, human (PMID:35858321).
- "its basal layer holds the limbal epithelial stem cells" — direct (rank 1) for location: keratin immunostaining, rabbit (PMID:2424919).

**Key references**
- van Zyl T et al. (2022) Cell atlas of the human ocular anterior segment: tissue-specific and shared cell types. PNAS 119:e2200914119 — PMID:35858321 — evidence: single-nucleus RNA-seq with in situ hybridisation (human) — supports: the limbus as the transition zone where corneal and conjunctival epithelia meet; limbal basal, wing and superficial populations and how each relates to corneal and conjunctival cells.
- Schermer A, Galvin S, Sun TT (1986) Differentiation-related expression of a major 64K corneal keratin in vivo and in culture suggests limbal location of corneal epithelial stem cells. J Cell Biol 103:49-62 — PMID:2424919 — evidence: immunostaining (rabbit) — supports: stem cells in the limbal basal layer.

---
*Drafted by cap_tracking as a companion to work item `023_ocular-surface_limbus-epi`. It has no work item of its own, so `just mark-ntr-filed` cannot record it yet; note its issue URL on 023's request when filed. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
