# CL new term request: transit amplifying cell of corneal epithelium

*Drafted from work item `131_ocular-surface_epi-tac-new-term` (data/work_items/) — atlas: Ocular surface, project_id: 1077 (Single cell atlas of the human ocular surface v3.0, labelset author_cell_type, dataset 3581, label Epi-TAC). Evidence dossier: `reports/ocular-surface/evidence/131_ocular-surface_epi-tac.md`.*

**Preferred term label**
transit amplifying cell of corneal epithelium

**Synonyms** (add reference(s), please)
- transit amplifying cell of cornea (exact)
- corneal epithelial transit amplifying cell (exact)
- corneal transient amplifying cell (exact) — PMID:2424919

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A transit amplifying cell that is part of the corneal epithelium, located in its basal layer, mainly in the peripheral cornea, where it is sparsely distributed among the basal cells (PMID:33388438). In humans, this cell type is distinguished from the committed basal cells of the corneal epithelium by expression of genes for cell proliferation and division, including MKI67, TOP2A, BIRC5 and UBE2C (PMID:35858321) and TK1 (PMID:33388438). Transit amplifying cells sampled from the human corneal limbus share this proliferation signature, with RRM2, CENPF, NUSAP1 and CDC20 (PMID:34297801).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
Two parents, as for transit amplifying cell of gut (CL:4047017), which is under both transit amplifying cell and epithelial cell:
- transit amplifying cell (CL:0009010) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0009010
- corneal epithelial cell (CL:0000575) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000575

CL:0009010 is not itself under epithelial cell (CL:0000066), so a logical definition of "transit amplifying cell and part of corneal epithelium" may not place the term under CL:0000575 by inference. Please assert both parents.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
corneal epithelium (UBERON:0001772) — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0001772. Uberon has no term for the basal layer of the corneal epithelium, so the layer is stated in the definition only.

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Source label: "Epi-TAC" in the single-nucleus dataset of CAP project 1077 (1,770 nuclei), currently mapped to epithelial cell (CL:0000066): https://celltype.info/project/1077/dataset/3581/label/986064 (dataset: https://celltype.info/project/1077/dataset/3581). The authors' rationale: "77.7% K_Epi-TA from Sanes datasets ... high expression of MKI67, RRM2". The "Sanes" reference is the van Zyl et al. anterior segment atlas (PMID:35858321), whose corneal transit amplifying cluster this label matches. The atlas has no publication yet.

Marker profile in this atlas (CAP expression, dataset 3581, % of nuclei with detection): Epi-TAC MKI67 40%, KRT12 96%, KRT3 63%, KRT15 3%, KRT13 1%. The other corneal epithelial labels of the dataset (Epi-PMC, 23,875 nuclei; Epi-TDC, 50,366) have MKI67 0%. 98% of the Epi-TAC nuclei come from cornea samples.

The label says "corneal epithelium" rather than "cornea" because the cornea's other layers also have proliferative progenitor cells, which this term does not cover: peripheral endothelial and transition-zone progenitors (reviewed in PMID:33276809) and stromal stem cells of the limbal stroma (reviewed in PMID:22489057).

Evidence basis for location/lineage claims:
- "located in its basal layer, mainly in the peripheral cornea" — direct (rank 1): RNAscope and immunostaining of TK1 in human cornea, "sparsely distributed at the basal epithelium of peripheral cornea" (PMID:33388438).
- Lineage is not stated in the definition. The majority view is that these cells derive from limbal epithelial stem cells: corneal basal cells are more differentiated than limbal basal cells by keratin immunostaining, rabbit (PMID:2424919), and slow-cycling label-retaining cells sit in the limbal basal epithelium, mouse (PMID:2702690). It is contested: oligopotent stem cells throughout the ocular surface, mouse and other mammals (PMID:18830243); corneal maintenance by its own basal cells (PMID:24820068); reviewed in PMID:25815115.
- That these cells give rise to the corneal wing and superficial cells is inferred from position and expression gradients (rank 3), so it is left out of the definition.

Scope:
- Transit amplifying cells are also found in the limbal basal epithelium (PMID:34297801). This term covers the corneal epithelium only. Limbal ones would fall under the requested corneal limbus epithelial cell (#3908), or could have a term of their own.
- These cells are defined by dividing when sampled. CL already holds transit amplifying cells as types for gut (CL:4047017 and subtypes).

A supporting label in the same atlas: Corneal_basal_lTAC in the single-cell datasets (https://celltype.info/project/1077/dataset/3580/label/985790; also dataset 3579, label 985750; 7,299 cells). It holds 128 of the 307 cells that the Li DQ et al. reference (PMID:33388438) called TAC, and its cell-cycle genes (TK1, UBE2C, CENPF, RRM2) are at 19 to 25%, about ten times the neighbouring suprabasal label. About three quarters of its cells show no cell-cycle signal, so it is not offered as a clean example.

Related requests from the same atlas: #3908 (corneal limbus epithelial cell), #3909 (corneal limbal wing epithelial cell), #3914 (corneal superficial epithelial cell).

**Key references**
- Li DQ et al. (2021) Single-cell transcriptomics identifies limbal stem cell population and cell types mapping its differentiation trajectory in limbal basal epithelium of human cornea. Ocul Surf — PMID:33388438 — evidence: scRNA-seq with RNAscope and immunostaining (human) — supports: TK1+ transit amplifying cells in the basal epithelium of the peripheral cornea.
- van Zyl T et al. (2022) Cell atlas of the human ocular anterior segment: tissue-specific and shared cell types. PNAS — PMID:35858321 — evidence: single-nucleus RNA-seq (human) — supports: corneal transit amplifying cells distinguished from committed basal cells by MKI67, BIRC5, UBE2C and TOP2A.
- Li JM et al. (2021) Single-cell transcriptomics identifies a unique entity and signature markers of transit-amplifying cells in human corneal limbus. IOVS — PMID:34297801 — evidence: scRNA-seq with immunostaining and culture assays (human) — supports: a transit amplifying cluster with 98.1% of cells in S and G2/M; signature genes RRM2, TK1, CENPF, NUSAP1, UBE2C, CDC20; transit amplifying cells in limbal basal epithelium.
- Schermer A, Galvin S, Sun TT (1986) Differentiation-related expression of a major 64K corneal keratin in vivo and in culture suggests limbal location of corneal epithelial stem cells. J Cell Biol — PMID:2424919 — evidence: immunostaining (rabbit) — supports: corneal basal cells correspond to "transient amplifying cells".
- Cotsarelis G et al. (1989) Existence of slow-cycling limbal epithelial basal cells that can be preferentially stimulated to proliferate: implications on epithelial stem cells. Cell — PMID:2702690 — evidence: label retention (mouse) — supports: slow-cycling cells in the limbal basal epithelium (lineage note only).
- Majo F et al. (2008) Oligopotent stem cells are distributed throughout the mammalian ocular surface. Nature — PMID:18830243 — evidence: clonal and transplantation assays (mouse and other mammals) — supports: the alternative to a limbal-only stem cell source (lineage note only).
- Haddad A, Faria-e-Sousa SJ (2014) Maintenance of the corneal epithelium is carried out by germinative cells of its basal stratum and not by presumed stem cells of the limbus. Braz J Med Biol Res — PMID:24820068 — supports: the lineage debate (note only).
- West JD, Dorà NJ, Collinson JM (2015) Evaluating alternative stem cell hypotheses for adult corneal epithelial maintenance. World J Stem Cells — PMID:25815115 — evidence: review — supports: the lineage debate (note only).
- Sie NM et al. (2020) Regenerative capacity of the corneal transition zone for endothelial cell therapy. Stem Cell Res Ther — PMID:33276809 — evidence: review — supports: endothelial progenitors at the corneal periphery (scope note only).
- Pinnamaneni N, Funderburgh JL (2012) Concise review: stem cells in the corneal stroma. Stem Cells — PMID:22489057 — evidence: review — supports: stromal stem cells in the limbal stroma (scope note only).

---
*Drafted by cap_tracking from work item `131_ocular-surface_epi-tac-new-term`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
