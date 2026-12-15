# CL new term request: glandular epithelial cell of endometrial functionalis

*Drafted from work item `078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial` (data/work_items/) — atlas: Human Reproductive System Cell Atlas (not yet on CAP, so no project_id); 8 atlas annotations. Body for CL issue #3921, which was opened with an empty body.*

**Preferred term label**
glandular epithelial cell of endometrial functionalis

**Synonyms** (add reference(s), please)
- endometrial functionalis glandular epithelial cell — EXACT; atlas label "Endometrial functionalis glandular epithelia" (Human Reproductive System Cell Atlas, L3)
- glandular epithelial cell of functional layer of endometrium — EXACT; follows the UBERON label for UBERON:0022356

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A glandular epithelial cell of endometrium that is part of a gland in the functional layer of the endometrium. These glands extend from the glands of the basal layer towards the uterine cavity, are shed at menstruation, and regrow from the basal-layer glands in the next cycle (Tempest et al., 2020; Marečková et al., 2024). In humans, it expresses SOX9 in the proliferative phase and SCGB2A2 in the secretory phase (Garcia-Alonso et al., 2021; Marečková et al., 2024).

Definition xrefs: PMID:32476144; PMID:39198675; PMID:34857954

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
glandular epithelial cell of endometrium (CL:0009084)

Suggested logical definition: 'glandular epithelial cell of endometrium' (CL:0009084) and part_of some 'functional layer of endometrium' (UBERON:0022356). CL:0009084 has two children today, CL:0002656 glandular endometrial unciliated epithelial cell and CL:4030042 glandular endometrial multiciliated epithelial cell; neither is split by layer (checked in OLS4, 2026-12-10).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
functional layer of endometrium (UBERON:0022356)

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
This is one of a pair with "glandular epithelial cell of endometrial basalis", and follows the functionalis/basalis split already made for stroma in CL:0020142 stromal cell of endometrial functionalis (#3833). It is part of the Human Reproductive System Cell Atlas round 1 (#3903): terms defined by anatomy, requested now, with markers to be added once more atlas data is available.

Why the term is needed: the atlas has 8 annotations for functionalis glandular epithelium, and CL has no term that separates them from basalis glands, so they all fall back to CL:0009084. Labels covered: L3:Endometrial functionalis glandular epithelia; L4:Epi_EndoGlandFun_Prof; L4:Epi_EndoGlandFun_Prof_Cyc; L4:Epi_EndoGlandFun_lProf; L4:Epi_EndoGlandFun_emSec; L4:Epi_EndoGlandFun_mSec; L4:Epi_EndoGlandFun_lSec; L4:Epi_EndoGlandFun_Menstr. The L4 labels are menstrual-cycle phases (proliferative, cycling, early-mid to late secretory, menstrual), treated here as states of one cell type, not as separate terms.

Markers: the atlas lists SOX9, MMP7, TRH, IHH, MKI67, SPP1, S100P and SCGB2A2. The definition keeps two with published support: SOX9 (proliferative-phase SOX9 functionalis states mapped to the functionalis glands by Visium, PMID:39198675; SOX9 populations enriched in the proliferative phase, PMID:34857954) and SCGB2A2 (glandular epithelium marker in the differentiated secretory epithelium, validated by IHC, PMID:34857954). SOX9 alone does not separate functionalis from basalis glands (HECA's basalis population is also SOX9+); the layer comes from the location in the definition. MKI67 marks cycling cells only, and SPP1/S100P were not checked in the literature. TRH and IHH are also reported in basal-gland SOX9+CDH2+ progenitors (Fitzgerald et al., 2026, PMID:42276064; Garcia-Alonso et al., 2021, PMID:34857954), so they do not separate functionalis from basalis glands. Markers will be revisited once the atlas data is on CAP.

Evidence basis for location/lineage claims:
- "part of a gland in the functional layer" — direct (rank 1): Visium spatial transcriptomics and smFISH map SOX9 functionalis and preGlandular states to the functionalis glands, human (PMID:39198675; PMID:34857954). The atlas's own location data is annotation only (rank 4): its ROIs do not separate functionalis from basalis (7 of 8 sets are ≥0.94 Endometrium or menstrual fluid; one is 0.71 Superficial_Endometrium).
- "extend from the basal-layer glands towards the uterine cavity" — direct (rank 1): 3D histological reconstruction of full-thickness endometrium, human (PMID:32476144); described in HECA (PMID:39198675).
- "shed at menstruation" — direct (rank 1): PMID:32476144.
- "regrow from the basal-layer glands" — direct (rank 1): in vivo lineage tracing with somatic mitochondrial DNA mutations, human (PMID:32476144).

ASTA (Semantic Scholar) searches run:
- `"human endometrium glandular epithelium functionalis basalis single-cell spatial"` — found HECA, Tempest 2020, Fitzgerald 2026.
- Snippet search in HECA and Garcia-Alonso 2021: `"glandular epithelium functionalis basalis SOX9 spatial transcriptomics endometrium"` — gave the spatial mapping quotes above.
- Snippet search in Tempest 2020: `"functionalis glands regenerate from basalis glands after menstruation lineage tracing"` — gave the gland architecture and shedding quotes.
- The atlas preprint (Cohen et al. 2026, doi:10.64898/2026.06.10.731198, supplied by the curator; not found by ASTA) was read: its main text does not describe these glandular populations or name SOX9, SCGB2A2, CDH2, TRH, IHH, MKI67, SPP1, S100P, SLC6A2, CYP24A1 or WIF1. It cites a companion basalis preprint (Lorenzi et al., bioRxiv 2026) that ASTA does not index yet.

**Key references**
- Tempest N et al., "Histological 3D reconstruction and in vivo lineage tracing of the human endometrium", Journal of Pathology 2020 — PMID:32476144 — evidence: 3D histological reconstruction and mtDNA lineage tracing (human) — supports: functionalis glands originate from the basalis gland network, are shed monthly, and stem cells sit in the basalis glands.
- Marečková M et al., "An integrated single-cell reference atlas of the human endometrium" (HECA), Nature Genetics 2024 — PMID:39198675 — evidence: integrated scRNA-seq/snRNA-seq, Visium and smFISH (human) — supports: functionalis glands extend towards the uterine cavity from the basalis glands; basalis glands hold the progenitors that regenerate the functionalis glands after menstruation; functionalis gland states change across the cycle.
- Garcia-Alonso L et al., "Mapping the temporal and spatial dynamics of the human endometrium in vivo and in vitro", Nature Genetics 2021 — PMID:34857954 — evidence: scRNA-seq, Visium, smFISH and IHC (human) — supports: SOX9 populations are enriched in the proliferative phase and cycling SOX9+ cells map to glands of the regenerating superficial layer; SCGB2A2 marks glandular epithelium after secretory differentiation; IHH+ SOX9+LGR5− cells sit in the basal glands.
- Fitzgerald HC et al., "Molecular signature of human endometrial stem/progenitor cells at the single-cell level", Stem Cell Reports 2026 — PMID:42276064 — evidence: scRNA-seq of sorted cells and immunostaining (human) — supports: TRH and IHH are high in CDH2+SOX9+ progenitors of basal glands (used only to explain why these markers are left out).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 8 annotations and the atlas marker list (the L1–L4 nomenclature is in its Supplementary Table 2). Its main text does not describe the endometrial glandular populations or their markers.

---
*Drafted by cap_tracking from work item `078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial`. Review before posting.*
