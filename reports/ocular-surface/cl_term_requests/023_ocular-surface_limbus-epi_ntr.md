# CL new term request: corneal limbal wing epithelial cell

*Drafted from work item `023_ocular-surface_limbus-epi` (data/work_items/) — atlas: Ocular surface, project_id: 1077 (Single cell atlas of the human ocular surface v3.0, labelset author_cell_type, dataset 3581, label Limbus_Epi). Evidence dossier: `reports/ocular-surface/evidence/023_ocular-surface_limbus-epi.md`. Companion request for the parent term: `023_ocular-surface_limbus-epi-parent-term_ntr.md`.*

**Preferred term label**
corneal limbal wing epithelial cell

**Synonyms** (add reference(s), please)
- limbal wing cell (exact) — PMID:35858321
- limbal wing epithelial cell (exact) — PMID:35858321
- suprabasal limbal epithelial cell (exact) — PMID:2424919

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A corneal limbus epithelial cell that is located in the suprabasal (wing) layers of the epithelium of the corneal limbus, above the limbal basal layer that holds the limbal epithelial stem cells and below the limbal superficial cells. In humans, this cell type is characterised by co-expression of KRT15 with the corneal keratin KRT12 and with GJB6, which distinguishes it from limbal basal cells (KRT12-negative, GJB6-negative) and from conjunctival wing cells (KRT13-positive) (PMID:35858321). Expression of corneal-type keratin in suprabasal but not basal limbal cells marks this layer as more differentiated than the limbal basal layer (PMID:2424919).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
corneal limbus epithelial cell (new; requested in a companion issue). If that term is not added: stratified squamous epithelial cell (CL:0000240) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000240

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
corneo-scleral junction (UBERON:0006761; exact synonym "corneal limbus") — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0006761

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Source label: "Limbus_Epi" in the single-nucleus dataset of CAP project 1077 (1,719 nuclei), currently mapped to epithelial cell (CL:0000066): https://celltype.info/project/1077/dataset/3581/label/986066 (dataset: https://celltype.info/project/1077/dataset/3581). The limbal basal stem/progenitor cells of the same dataset are labelled LPC: https://celltype.info/project/1077/dataset/3581/label/986068. The atlas has no publication yet; an ASTA search for "single cell atlas of the human ocular surface" found none. The authors' rationale cites a 73.9% match to Limbal_Epi-Wing in the "Sanes" reference, which is the van Zyl et al. anterior segment atlas (PMID:35858321).

The label says "corneal limbal" because other structures are also called a limbus, for example the spiral limbus of the cochlea (UBERON:0002276), whose epithelium includes the interdental cell of cochlea (CL:0002172).

CL has no limbal epithelial cell term other than limbal epithelial stem cell of cornea (CL:4033093), which is defined as basal-layer stem cells. Those are KRT12-negative (PMID:35858321) and are labelled separately in this atlas (LPC), so CL:4033093 does not fit this population. The companion request proposes corneal limbus epithelial cell as a parent for this term and for CL:4033093.

Evidence basis for location/lineage claims:
- "located in the suprabasal (wing) layers of the epithelium of the corneal limbus" — direct (rank 1): in situ hybridisation of KRT12 and other markers on human corneoscleral tissue, human (PMID:35858321); immunostaining of a corneal keratin (AE5), rabbit (PMID:2424919).
- "above the limbal basal layer that holds the limbal epithelial stem cells" — direct (rank 1) for the stem cell location: keratin immunostaining, rabbit (PMID:2424919). That limbal wing cells derive from the limbal basal cells is not stated in the definition; it is the accepted limbal stem cell model but rests on inference for human limbus.
- Marker profile in this atlas (nuclei from limbus samples, n = 1,176): KRT15 58%, KRT12 97%, GJB6 68%, IGFBP3 7%, KRT13 21%. Limbal basal/progenitor label (LPC): KRT12 26%, GJB6 8%. Detection rates from CAP expression, project 1077 dataset 3581.

A second population with this profile in the same atlas: Limbus_superficial_TDC_like in the single-cell datasets (18,530 cells; https://celltype.info/project/1077/dataset/3580/label/985778, also in dataset 3579 as label 985748) has the clearest limbal wing profile of any label there: KRT15 80%, KRT12 97%, GJB6 85%, with few cells in the cell cycle (MKI67 0.3%). Despite its name, it lacks superficial markers (BCAS1 14%, KRT24 14%, ENTPD1 0%; van Zyl et al. mark limbal superficial cells with BCAS1, RARRES1 and ENTPD1, PMID:35858321). The atlas's limbal basal label (Limbus_basal_LSC/LPC) is KRT15 97%, GJB6 28%, which fits the KRT12-negative, GJB6-negative limbal basal profile instead.

Caveats for reviewers:
- About a third of the Limbus_Epi nuclei (543) come from central cornea samples and look like corneal wing cells (KRT15 1%, KRT3 82%). The term is proposed for the limbal majority; the atlas authors may want to review the label.
- A recent preprint also places KRT12-positive suprabasal cells in the limbus, apart from KRT13-positive conjunctival cells, with KRT15 in a subset of limbal suprabasal cells (PMID:42396502; not peer reviewed).
- Two other limbal labels in the same atlas, Limbus_suprabasal_eTAC_CorFate (https://celltype.info/project/1077/dataset/3580/label/985771) and Limbus_suprabasal_eTAC_ConjFate (https://celltype.info/project/1077/dataset/3580/label/985773), both also in dataset 3579, were checked against this definition. CorFate is KRT12-leaning (75%) but only partly KRT15+ (36%) and GJB6+ (39%). ConjFate is KRT12-low (25%) and IGFBP3-high (78%). Neither fits this term cleanly, and both fall under the companion parent term. Despite "eTAC" in their names, almost none of their cells were cycling (TK1 1.6 to 1.8%, against 23.5% in the atlas's corneal TAC label).

**Key references**
- van Zyl T et al. (2022) Cell atlas of the human ocular anterior segment: tissue-specific and shared cell types. PNAS 119:e2200914119 — PMID:35858321 — evidence: single-nucleus RNA-seq with in situ hybridisation (human) — supports: limbal wing cells as a distinct population, KRT15+ KRT12+ GJB6+; limbal basal cells KRT12− GJB6−; IGFBP3 as a conjunctival marker.
- Schermer A, Galvin S, Sun TT (1986) Differentiation-related expression of a major 64K corneal keratin in vivo and in culture suggests limbal location of corneal epithelial stem cells. J Cell Biol 103:49-62 — PMID:2424919 — evidence: immunostaining (rabbit) — supports: corneal keratin in suprabasal but not basal limbal epithelium; stem cells in the limbal basal layer.
- Sasamoto Y et al. (2026) The human limbus functions as an instructive epithelial transition zone. Research Square preprint — PMID:42396502 — evidence: CITE-seq, Visium HD spatial transcriptomics and immunostaining (human) — supports: KRT12+ suprabasal limbal epithelium distinct from KRT13+ conjunctival epithelium; KRT15 in some limbal suprabasal cells. Not peer reviewed.
- Nieto-Miguel T et al. (2011) A comparison of stem cell-related gene expression in the progenitor-rich limbal epithelium and the differentiating central corneal epithelium. Mol Vis 17:2102-2117 — PMID:21850186 — evidence: qPCR (human) — supports: KRT15 and KRT14 higher in limbal than central corneal epithelium.

---
*Drafted by cap_tracking from work item `023_ocular-surface_limbus-epi`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
