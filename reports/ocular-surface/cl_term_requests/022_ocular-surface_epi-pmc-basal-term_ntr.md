# CL new term request: corneal basal epithelial cell

*Drafted from work item `022_ocular-surface_epi-pmc-basal-term` (data/work_items/) — atlas: Ocular surface, project_id: 1077 (Single cell atlas of the human ocular surface v3.0, labelset author_cell_type, datasets 3581 and 3578, label Epi-PMC). Evidence dossier: `reports/ocular-surface/evidence/022_ocular-surface_epi-pmc.md`.*

**Preferred term label**
corneal basal epithelial cell

**Synonyms** (add reference(s), please)
- basal cell of corneal epithelium (exact)
- corneal basal cell (exact) — PMID:29380756

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A corneal epithelial cell that forms the single innermost layer of the corneal epithelium. It is a columnar cell, about 20 µm tall, that rests on the epithelial basement membrane and is attached to it by hemidesmosomes; apart from stem and transit amplifying cells, it is the only corneal epithelial cell capable of mitosis (PMID:29380756). In humans, it expresses the laminin gene LAMA3 and the neurotrophin receptor gene NTRK2, which distinguish it from the wing and superficial cells of the corneal epithelium (PMID:35858321), and the hemidesmosome integrin gene ITGB4 (PMID:34741068).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
corneal epithelial cell (CL:0000575) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000575

Not basal cell (CL:0000646): CL defines it as an undifferentiated, mitotic stem cell for other epithelial cell types, while most corneal basal cells are committed cells; the corneal epithelial stem cells are held to be in the limbal basal layer (limbal epithelial stem cell of cornea, CL:4033093).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
corneal epithelium (UBERON:0001772) — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0001772. Uberon has no term for the basal layer of the corneal epithelium, so the layer is stated in the definition only.

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
Source label: "Epi-PMC" in CAP project 1077, currently mapped to epithelial cell (CL:0000066): single-nucleus dataset 3581 (23,875 nuclei), https://celltype.info/project/1077/dataset/3581/label/986057, and single-cell dataset 3578 (64,378 cells), https://celltype.info/project/1077/dataset/3578/label/985644. "PMC" (post-mitotic cell) is a stage name taken from the Li DQ et al. reference (PMID:33388438). The authors' 3581 rationale gives a 95.3% match to the corneal basal cluster ("K_Epi-Basal") of the van Zyl et al. atlas (PMID:35858321). The atlas has no publication yet.

Marker profile in this atlas (CAP expression, % of cells with detection):
- Dataset 3581, Epi-PMC: LAMA3 88%, NTRK2 82%, COL17A1 99%, ITGB4 78%, MKI67 0%. The wing-type label Epi-TDC: LAMA3 17%, NTRK2 14%. The superficial label Corneal_Superficial_Epi: LAMA3 6%.
- Dataset 3580 (single-cell, finer labels): Corneal_suprabasal_PMC (45,660 cells; https://celltype.info/project/1077/dataset/3580/label/985779) and Corneal_basal_lTAC (7,301 cells; https://celltype.info/project/1077/dataset/3580/label/985790) both have NTRK2 79%, LAMA3 81–82% and COL17A1 99%, against NTRK2 15% and LAMA3 19% in Corneal_superficial_TDC. Despite its name, Corneal_suprabasal_PMC is basal by these markers. The two labels differ mainly in how many cells are dividing (31% of lTAC cells with MKI67, TOP2A or TK1 detected, against 7%). The 3578 Epi-PMC cells became these two labels in datasets 3579/3580.

Evidence basis for location/lineage claims:
- "forms the single innermost layer of the corneal epithelium ... attached to it by hemidesmosomes" — established histology, from a review (PMID:29380756); basal markers placed in the basal layer by RNAscope, human (WNT10A, PMID:34381080).
- LAMA3 and NTRK2 as basal markers — single-nucleus RNA-seq, human (PMID:35858321): "basal cells of all three regions expressed LAMA3"; "corneal basal epithelial cells were strongly NTRK2 positive".
- Lineage is not stated in the definition. Basal cells are described as the source of the wing and superficial cells (PMID:29380756), and, with stem and transit amplifying cells, as the only dividing corneal epithelial cells. In the classic model, corneal basal cells correspond to transit amplifying cells derived from limbal stem cells (PMID:2424919); this is debated (PMID:25815115).

Relation to other requests:
- Transit amplifying cell of corneal epithelium (#3917) would be a subtype of this term: the dividing basal cells. van Zyl et al. separate "committed basal cells" from transit amplifying cells within the basal layer (PMID:35858321). If both terms are added, please consider making #3917 a subclass of this one.
- Related requests from the same atlas: #3908 (corneal limbus epithelial cell), #3909 (corneal limbal wing epithelial cell), #3914 (corneal superficial epithelial cell), #3917 (transit amplifying cell of corneal epithelium).

Caveats for reviewers:
- Li DQ et al. (PMID:33388438) placed HTRA1+ cells, their "PMC", in suprabasal layers by RNAscope. In this atlas HTRA1 is detected in 87–88% of both basal labels (dataset 3580) and 40% of the wing/superficial label, and the atlas named its PMC labels after a 97–99% match to the Li DQ PMC cells. The basal markers settle the layer for this atlas, but the "PMC" name should not be read as suprabasal here.
- Detection rates are from single-cell and single-nucleus RNA-seq only; there are no in situ data for this atlas.

**Key references**
- Sridhar MS (2018) Anatomy of cornea and ocular surface. Indian J Ophthalmol — PMID:29380756 — evidence: review of histology (human) — supports: a single basal layer of columnar cells on the basement membrane, attached by hemidesmosomes; basal cells as the source of wing and superficial cells.
- van Zyl T et al. (2022) Cell atlas of the human ocular anterior segment: tissue-specific and shared cell types. PNAS — PMID:35858321 — evidence: single-nucleus RNA-seq with in situ validation (human) — supports: committed corneal basal cells marked by LAMA3 and strongly NTRK2 positive; transit amplifying cells distinguished from them by proliferation genes.
- Ligocki AJ et al. (2021) Molecular characteristics and spatial distribution of adult human corneal cell subtypes. Sci Rep — PMID:34381080 — evidence: scRNA-seq with RNAscope (human) — supports: basal corneal clusters; WNT10A staining in basal cells from the limbus to the central cornea; no KRT3 staining in basal cells.
- Català P et al. (2021) Single cell transcriptomics reveals the heterogeneity of the human cornea to identify novel markers of the limbus and stroma. Sci Rep — PMID:34741068 — evidence: scRNA-seq (human) — supports: ITGB4 (with GJB2, GJB6) as a basal corneal epithelial cell marker.
- Schermer A, Galvin S, Sun TT (1986) J Cell Biol — PMID:2424919 — evidence: immunostaining (rabbit) — supports: corneal basal cells as transient amplifying cells (lineage note only).
- West JD, Dorà NJ, Collinson JM (2015) World J Stem Cells — PMID:25815115 — evidence: review — supports: the debate over corneal epithelial maintenance (lineage note only).
- Li DQ et al. (2021) Ocul Surf — PMID:33388438 — evidence: scRNA-seq with RNAscope (human) — supports: the "PMC" stage name and the HTRA1 placement (caveat only).

---
*Drafted by cap_tracking from work item `022_ocular-surface_epi-pmc-basal-term`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
