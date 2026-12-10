# CL new term request: glandular epithelial cell of endometrial basalis

**Preferred term label**
glandular epithelial cell of endometrial basalis

**Synonyms** (add reference(s), please)
- endometrial basalis glandular epithelial cell — EXACT; atlas L3 label "Endometrial basalis glandular epithelial" (Human Female Reproductive System Cell Atlas v1, Supplementary Table 2; doi:10.64898/2026.06.10.731198)
- glandular epithelial cell of basal layer of endometrium — EXACT; follows the UBERON label for UBERON:0022355

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A glandular epithelial cell of endometrium that is part of a gland in the basal layer of the endometrium. These glands form a horizontally branching network next to the myometrium, are retained at menstruation, and contain the progenitor cells from which the functional-layer glands regrow (Tempest et al., 2020; Cousins et al., 2022; Marečková et al., 2024). In humans, it expresses nuclear SOX9 and SSEA-1 (CD15), and cells at the gland bases also express CDH2 (Valentijn et al., 2013; Nguyen et al., 2017; Marečková et al., 2024).

Definition xrefs: PMID:32476144; PMID:36304009; PMID:39198675; PMID:23847113; PMID:29040564

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Endometrial basalis glandular epithelial' in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
glandular epithelial cell of endometrium (CL:0009084)

Suggested logical definition: 'glandular epithelial cell of endometrium' (CL:0009084) and part_of some 'basal layer of endometrium' (UBERON:0022355). CL has no term for endometrial epithelial stem or progenitor cells (OLS4 search, 2026-12-10), so none is proposed as a parent.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
basal layer of endometrium (UBERON:0022355)

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

**Additional notes or concerns**
This is the counterpart of "glandular epithelial cell of endometrial functionalis" (#3921), and follows the functionalis/basalis split already made for stroma in CL:0020142 stromal cell of endometrial functionalis (#3833). It is part of the Human Reproductive System Cell Atlas round 1 (#3903): terms defined by anatomy, requested now, with markers to be revisited once more atlas data is available.

Why the term is needed: CL has no term that separates basalis glandular epithelium from functionalis glandular epithelium, so the atlas annotations fall back to CL:0009084. Labels covered: L3:Endometrial basalis glandular epithelial; L4:Epi_EndoGlandBas; L4:Epi_EndoGlandBas_WIF1 (a WIF1-high subset, treated here as part of the same type).

The term covers all glandular epithelium of the basalis, not only its progenitors. The published work describes a gradient within these glands: N-cadherin+ SSEA-1− cells at the deep gland bases next to the myometrium, and N-cadherin− SSEA-1+ nuclear SOX9+ cells nearer the basalis-functionalis junction (Nguyen et al., 2017; Cousins et al., 2022). The definition's marker sentence reflects this. A separate progenitor term could be requested later if the atlas data supports one.

Markers:
- In the definition: nuclear SOX9 and SSEA-1 (immunostaining of basal glandular epithelium, PMID:23847113), CDH2/N-cadherin at the gland bases (immunostaining, PMID:29040564), and SOX9 with CDH2 co-localised in the basalis glands by smFISH and Visium (PMID:39198675).
- Caveats: SOX9 is also expressed in functionalis glands in the proliferative phase, and HECA's "SOX9 functionalis I" state also expresses CDH2 (PMID:39198675). Neither marker alone separates the layers; the layer comes from the location in the definition.
- Atlas markers (Supplementary Table 2, doi:10.64898/2026.06.10.731198): positive PAX8, SLC6A2, CDH2 and CYP24A1 (WIF1 for the WIF1 subset); negative PIFO, FOXJ1 and WT1. CDH2 is in the definition. PAX8 is not used because the same table lists it as positive for the functionalis glandular label too, so it does not separate the layers. SLC6A2, CYP24A1 and WIF1 are not used because a snippet search of HECA, Garcia-Alonso 2021 and Fitzgerald 2026 found no published support for them as basalis markers. They will be revisited once the atlas data is on CAP.
- The atlas's description of this population reads: "This population is a more defiend subtype than the basalis eptihelial progenitos defined by Nguyen et al 2017" (verbatim, Supplementary Table 2). So the atlas cluster is not simply the N-cadherin+ progenitor population; this is one reason the term is defined by location and covers all basalis glandular epithelium.
- The atlas preprint reports a MUC5B+ LTF+ partial mucinous programme in a small subset of endometrial glands, mainly in the basalis (Xenium; doi:10.64898/2026.06.10.731198). It marks only a subset, so it is not used.
- Also reported in basalis progenitors, but not used: AXIN2, ALDH1A1 (PMID:39198675), and TRH and IHH (Fitzgerald et al., 2026, PMID:42276064).

Evidence basis for location/lineage claims:
- "part of a gland in the basal layer" — direct (rank 1): smFISH and Visium place the SOX9 basalis (CDH2+) population in the basalis glands, human (PMID:39198675); immunostaining of basal glands, human (PMID:23847113; PMID:29040564). The atlas's own ROIs do not separate basalis from functionalis (all 3 sets are ≥0.85 Endometrium): annotation only (rank 4).
- "horizontally branching network next to the myometrium" — direct (rank 1): 3D histological reconstruction of full-thickness endometrium, human (PMID:32476144).
- "retained at menstruation" — review, human (PMID:36304009).
- "contain the progenitor cells from which the functional-layer glands regrow" — direct (rank 1): in vivo lineage tracing with somatic mitochondrial DNA mutations places a stem cell population in the basalis glands, human (PMID:32476144); stated in HECA (PMID:39198675).

ASTA (Semantic Scholar) searches run:
- Snippet search: `"basalis glandular epithelium markers N-cadherin CDH2 SOX9 SSEA-1 basal layer endometrial glands"` — found Cousins 2021/2022 reviews, Fitzgerald 2026 and HECA.
- Snippet search in HECA, Garcia-Alonso 2021 and Fitzgerald 2026: `"SOX9 basalis CDH2 markers CYP24A1 WIF1 SLC6A2 PAX8 basalis glands"` — no support for PAX8, SLC6A2, CYP24A1 or WIF1.
- `"Nguyen 2017 N-cadherin identifies human endometrial epithelial progenitor cells"` — resolved PMID:29040564.
- The atlas preprint (Cohen et al. 2026, doi:10.64898/2026.06.10.731198, supplied by the curator; not found by ASTA) was read: its main text does not describe these glandular populations. Its Supplementary Table 2 (the atlas label table) was read for the labels, markers and description used above. It cites a companion basalis preprint (Lorenzi et al., bioRxiv 2026) that ASTA does not index yet.

**Key references**
- Tempest N et al., "Histological 3D reconstruction and in vivo lineage tracing of the human endometrium", Journal of Pathology 2020 — PMID:32476144 — evidence: 3D histological reconstruction and mtDNA lineage tracing (human) — supports: basalis glands form a horizontally interconnected network on the myometrium; a stem cell population resides in the basalis glands.
- Marečková M et al., "An integrated single-cell reference atlas of the human endometrium" (HECA), Nature Genetics 2024 — PMID:39198675 — evidence: integrated scRNA-seq/snRNA-seq, Visium and smFISH (human) — supports: SOX9 basalis (CDH2+) cells map to the basalis glands; basalis glands hold the progenitors that regenerate the functionalis glands after menstruation.
- Cousins FL, Filby CE, Gargett CE, "Endometrial Stem/Progenitor Cells–Their Role in Endometrial Repair and Regeneration", Frontiers in Reproductive Health 2022 — PMID:36304009 — evidence: review (human) — supports: the basalis is retained and the functionalis regrows from it; the N-cadherin / SSEA-1 / nuclear SOX9 hierarchy within the basalis glands.
- Valentijn A et al., "SSEA-1 isolates human endometrial basal glandular epithelial cells", Human Reproduction 2013 — PMID:23847113 — evidence: immunostaining and cell sorting (human) — supports: SSEA-1 and nuclear SOX9 mark basal glandular epithelium.
- Nguyen et al., "N-cadherin identifies human endometrial epithelial progenitor cells by in vitro stem cell assays", Human Reproduction 2017 — PMID:29040564 — evidence: immunostaining and clonogenic assays (human) — supports: N-cadherin+ epithelial cells sit at the bases of the glands next to the myometrium.
- Fitzgerald HC et al., "Molecular signature of human endometrial stem/progenitor cells at the single-cell level", Stem Cell Reports 2026 — PMID:42276064 — evidence: scRNA-seq of sorted cells and immunostaining (human) — supports: TRH and IHH in basalis progenitors (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 3 annotation labels, the atlas's positive and negative markers and its description of the population (all in Supplementary Table 2), and the MUC5B+ LTF+ gland subset (Xenium, main text).
