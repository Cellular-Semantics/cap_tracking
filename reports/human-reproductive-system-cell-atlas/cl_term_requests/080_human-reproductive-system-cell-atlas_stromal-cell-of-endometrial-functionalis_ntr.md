# CL new term request: stromal cell of endometrial functionalis

*Drafted from `data/findings_tracker.xlsx` row `080_human-reproductive-system-cell-atlas_stromal-cell-of-endometrial-functionalis` — atlas: Human Reproductive System Cell Atlas (not yet on CAP, so no project_id); 5 atlas annotations, 830,107 cells.*

**Preferred term label**
stromal cell of endometrial functionalis

**Synonyms** (add reference(s), please)
- endometrial functionalis stromal cell — EXACT; atlas label "Endometrial functionalis stroma" (Human Reproductive System Cell Atlas, L3)
- stromal cell of functional layer of endometrium — EXACT; follows the UBERON label for UBERON:0022356

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A stromal cell of endometrium that is located in the functional layer of the endometrium, the layer adjacent to the uterine lumen that is shed at menstruation and regrows from the basal layer each cycle (PMID:39198675; PMID:36304009). Spatial transcriptomics of full-thickness human uterus places these cells, in both their non-decidualized proliferative-phase and decidualized secretory-phase states, in the functional layer, distinct from C7-expressing fibroblasts restricted to the basal layer (PMID:34857954; PMID:39198675). In human, this cell type is characterised by expression of PDGFRA, DCN, HOXA11, HOXD10 and MMP11 (Human Reproductive System Cell Atlas annotation).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
stromal cell of endometrium (CL:0002255)

Suggested logical definition: 'stromal cell of endometrium' (CL:0002255) and part_of some 'functional layer of endometrium' (UBERON:0022356). CL:0002255 currently has no subclasses and no functionalis/basalis distinction (checked against `cl-edit.owl` on master, 2026-11-02).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
functional layer of endometrium (UBERON:0022356; exact synonym "stratum functionalis of endometrium")

**Your ORCID**
[NEEDS CURATOR INPUT]

**Additional notes or concerns**
class: new-term-requested-by-curators | priority: high

Why the term is needed: 12 atlas annotations currently collapse onto CL:0002255 because CL has no term for functionalis stroma. This mirrors the glandular epithelium case (requested separately as "glandular epithelial cell of endometrial functionalis" and "... basalis"). Atlas labels covered: L3:Endometrial functionalis stroma; L4:Mesen_EndoStromalFib_Prolif; L4:Mesen_EndoStromalFib_eSec; L4:Mesen_EndoStromalFib_mSec; L4:Mesen_EndoStromalFib_lSec.

Menstrual-cycle phase (proliferative; early, mid and late secretory) is treated as a cell state of this one type, not as separate terms. The L4 labels above are phase states.

Relationship to 'decidual cell' (CL:2000002): CL:2000002 currently develops_from CL:0002255 and is part_of decidua (UBERON:0002450). Decidualization takes place in the functionalis, so CL editors may want CL:2000002 to develop_from this new term instead. The decidualized secretory-phase stroma covered here (HECA "dStromal" states) is a non-pregnant cycle state, not the decidua of pregnancy.

Basalis counterpart: Garcia-Alonso et al. 2021 and HECA describe a basal-layer fibroblast population ("fibroblasts C7" / "fibroblast basalis C7+"). No basalis stromal term is requested here, but CL editors may want to consider one alongside this term.

Marker caution: the atlas marker list also includes F13A1, TUNAR and GATA2. F13A1 is usually a macrophage marker, so it has been left out of the definition pending a check against the atlas data. TUNAR and GATA2 are omitted because no supporting literature was found.

Location evidence from the atlas itself is weak: every set is ≥0.91 Organ_part=Endometrium, but the atlas's ROI vocabulary does not separate functionalis from basalis. The functionalis claim therefore rests on the published spatial data below, not on the atlas ROIs.

Evidence basis for location/lineage claims:
- "located in the functional layer of the endometrium" — direct (rank 1): Visium spatial transcriptomics with cell2location mapping of full-thickness uterus, human (PMID:34857954); spatially mapped consensus atlas, human (PMID:39198675). Atlas ROI split: annotation only (rank 4).
- "distinct from C7-expressing fibroblasts restricted to the basal layer" — direct (rank 1): Visium spatial transcriptomics, human (PMID:34857954; PMID:39198675)
- "functional layer is shed at menstruation and regrows from the basal layer" — tissue-level background, not a claim about this cell's lineage: review, human (PMID:36304009); HECA introduction (PMID:39198675)

ASTA (Semantic Scholar) searches run:
- `"human reproductive system cell atlas endometrium single-cell"` — found HECA (Marečková 2024); no separate publication for the Human Reproductive System Cell Atlas was found.
- `"endometrial stromal cells functionalis basalis menstrual cycle single-cell transcriptome"` — found the Cousins 2022 review and other papers; only the cited ones support specific claims.
- Snippet searches within Garcia-Alonso 2021 and HECA for functionalis/basalis stroma and spatial mapping — gave the quotes behind the location claims.
- `"endometrial stromal fibroblasts functionalis basalis single-cell PDGFRA HOXA11 MMP11"` and `"HOXA11 HOXA10 endometrial stromal cells decidualization human uterus"` — no marker-specific support found, so the markers are attributed to the atlas annotation.

**Key references**
- Garcia-Alonso L et al., "Mapping the temporal and spatial dynamics of the human endometrium in vivo and in vitro", Nature Genetics 2021 — PMID:34857954 — evidence: Visium spatial transcriptomics + scRNA-seq of full-thickness uterus (human) — supports: non-decidualized (eS) and decidualized (dS) stromal cells map to the functional layer microenvironment, while fibroblasts C7 are enriched in the basal layer in both proliferative and secretory phases.
- Marečková M et al., "An integrated single-cell reference atlas of the human endometrium" (HECA), Nature Genetics 2024 — PMID:39198675 — evidence: integrated scRNA-seq/snRNA-seq atlas with spatial transcriptomics (human) — supports: functionalis vs basalis layer organisation; functionalis stromal states (eStromal, dStromal) are distinct from fibroblast basalis C7+; the functionalis is shed and regrows each cycle.
- Cousins FL, Filby CE, Gargett CE, "Endometrial Stem/Progenitor Cells–Their Role in Endometrial Repair and Regeneration", Frontiers in Reproductive Health 2022 — PMID:36304009 — evidence: review (human) — supports: after menstruation the functionalis regrows from the residual basalis layer.
- Human Reproductive System Cell Atlas (source atlas; not yet on CAP, no publication found by ASTA) — evidence: atlas annotation — supports: marker genes PDGFRA, DCN, HOXA11, HOXD10, MMP11 and the 5 functionalis stroma annotations.

---
*Drafted by cap_tracking from `data/findings_tracker.xlsx#080_human-reproductive-system-cell-atlas_stromal-cell-of-endometrial-functionalis`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
