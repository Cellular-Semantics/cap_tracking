# CL new term request: corneal superficial epithelial cell

*Drafted from work item `132_ocular-surface_corneal-superficial-epi` (data/work_items/) — atlas: Ocular surface, project_id: 1077 (Single cell atlas of the human ocular surface v3.0, labelset author_cell_type, dataset 3581, label Corneal_Superficial_Epi). Evidence dossier: `reports/ocular-surface/evidence/132_ocular-surface_corneal-superficial-epi.md`.*

**Preferred term label**
corneal superficial epithelial cell

**Synonyms** (add reference(s), please)
- superficial corneal epithelial cell (exact)
- corneal superficial cell (exact) — PMID:41060151

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A corneal epithelial cell that is located in the outermost (superficial) layers of the corneal epithelium, above the corneal wing cells. These squamous cells form the apical surface of the stratified corneal epithelium (PMID:35858321). In humans, this cell type is characterised by expression of the keratin KRT24 (PMID:34381080; PMID:31358806), BCAS1 and the membrane-associated mucin MUC16, together with KRT4 and KRT78, and by lower expression of KRT3 and KRT12 than the underlying wing and basal cells (PMID:35858321; PMID:41060151). MUC16 distinguishes it from limbal and conjunctival superficial cells, which mainly express MUC4, and KRT24 is not detected in the limbal epithelium (PMID:35858321; PMID:34381080).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
corneal epithelial cell (CL:0000575) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000575

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
corneal epithelium (UBERON:0001772) — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0001772. Uberon has no term for the superficial layer of the corneal epithelium, so the layer is stated in the definition only.

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Source label: "Corneal_Superficial_Epi" in the single-nucleus dataset of CAP project 1077 (5,330 nuclei), currently mapped to corneal epithelial cell (CL:0000575): https://celltype.info/project/1077/dataset/3581/label/986056 (dataset: https://celltype.info/project/1077/dataset/3581). The authors' rationale: "30.3% K_Epi-Superficial from Sanes dataset ... different from Epi-TDC, low expression of KRT12, high expression of KRT24". The "Sanes" reference is the van Zyl et al. anterior segment atlas (PMID:35858321), whose corneal superficial cluster this label matches. The atlas has no publication yet.

CL has no subtypes of corneal epithelial cell (CL:0000575): no basal, wing or superficial term. This request covers the outermost layer only. Related requests from the same atlas: #3908 (corneal limbus epithelial cell) and #3909 (corneal limbal wing epithelial cell).

Evidence basis for location/lineage claims:
- "located in the outermost (superficial) layers of the corneal epithelium" — direct (rank 1): RNAscope of KRT24 in the superficial-most corneal epithelial layers, human (PMID:34381080). BCAS1 restricted to the superficial corneal layer: in situ hybridisation, human (PMID:35858321, Fig. 2D).
- "above the corneal wing cells" — the basal, wing and superficial layering of corneal epithelium is described in PMID:35858321 (single-nucleus RNA-seq with in situ validation, human); RNAscope places the superficial marker KRT24 in the outermost layers (PMID:34381080). The marker split between wing (higher KRT3) and superficial cells is repeated in an independent scRNA-seq and snRNA-seq atlas (PMID:41060151; computational, rank 3).
- Lineage (superficial cells arise from wing cells and are shed) is not stated in the definition. van Zyl et al. describe wing cells as "the transitional state between basal and superficial cells" from expression gradients (inferred, rank 3; PMID:35858321).

Marker profile in this atlas (CAP expression, project 1077 dataset 3581, % of nuclei with detection): Corneal_Superficial_Epi KRT24 87%, BCAS1 94%, KRT12 63%, KRT3 30%, KRT5 41%, TP63 20%, KRT4 43%, KRT13 11%, KRT15 20%. The deeper corneal label Epi-TDC: KRT24 40%, BCAS1 33%, KRT12 96%, KRT3 85%, KRT5 93%, TP63 83%. Conjunctival epithelium (Conj-Epi): KRT13 94%, MUC4 93%. 95% of the Corneal_Superficial_Epi nuclei come from cornea samples.

Caveats for reviewers:
- The label exists only in the single-nucleus dataset. The single-cell datasets of the atlas (3579, 3580) have a Corneal_superficial_TDC label, but its markers (KRT24 51%, BCAS1 20%) suggest it mixes wing and superficial cells, so it is not offered as a second example.
- KRT19 is detected in 62% of these nuclei and MUC4 in 31%. Both are more typical of limbus and peripheral cornea (KRT19: PMID:21738394; MUC4: PMID:35858321), so the label may include some peripheral corneal cells. MUC16 could not be checked in this atlas.
- KRT12 is lower here (63%) than in deeper corneal cells (96%), as the authors' own rationale notes. This fits van Zyl et al., who find KRT3 and KRT12 "expressed predominantly in the wing and basal cells of the corneal epithelium" (PMID:35858321).

**Key references**
- van Zyl T et al. (2022) Cell atlas of the human ocular anterior segment: tissue-specific and shared cell types. PNAS — PMID:35858321 — evidence: single-nucleus RNA-seq with in situ hybridisation (human) — supports: corneal superficial cells as a distinct population expressing KRT4, KRT24, KRT78, MUC16 and BCAS1; BCAS1 limited to the superficial layer in cornea (in situ hybridisation); MUC16 in corneal and MUC4 in limbal and conjunctival superficial cells; KRT3 and KRT12 mainly in wing and basal cells.
- Ligocki AJ et al. (2021) Molecular characteristics and spatial distribution of adult human corneal cell subtypes. Sci Rep — PMID:34381080 — evidence: scRNA-seq with RNAscope (human) — supports: KRT24 in the superficial-most corneal epithelial layers and not in the limbus.
- Ehrlich F et al. (2019) Comparative genomics suggests loss of keratin K24 in three evolutionary lineages of mammals. Sci Rep — PMID:31358806 — evidence: RT-PCR, western blot and immunofluorescence (human) — supports: K24 protein highly expressed in corneal epithelium.
- Zhao HR et al. (2025) Comparative transcriptomic profiling of corneal compartments using single-cell and single-nucleus sequencing. IOVS — PMID:41060151 — evidence: scRNA-seq and snRNA-seq (human) — supports: corneal superficial cells (KRT24+, MUC16+, MUC4+) as one of three corneal epithelial subclusters.
- Ramírez-Miranda A et al. (2011) Keratin 13 is a more specific marker of conjunctival epithelium than keratin 19. Mol Vis — PMID:21738394 — evidence: immunostaining (human) — supports: KRT19 in limbal and peripheral corneal epithelium, rarely central (caveat only).

---
*Drafted by cap_tracking from work item `132_ocular-surface_corneal-superficial-epi`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
