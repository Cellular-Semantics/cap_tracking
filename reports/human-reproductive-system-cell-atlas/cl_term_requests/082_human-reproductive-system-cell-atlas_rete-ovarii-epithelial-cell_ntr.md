# CL new term request: epithelial cell of rete ovarii

*Drafted from work item `082_human-reproductive-system-cell-atlas_rete-ovarii-epithelial-cell` (data/work_items/) — atlas: Human Reproductive System Cell Atlas.*

**Preferred term label**
epithelial cell of rete ovarii

**Synonyms** (add reference(s), please)
- rete ovarii epithelial cell — EXACT
- rete ovarii cell — RELATED (doi:10.1101/2022.07.20.500903)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
An epithelial cell that is part of the rete ovarii, a network of epithelial cords and tubules at the hilum of the ovary that arises from a subset of the mesonephric tubules and is the female counterpart of the rete testis. In mouse, the rete ovarii has three regions: solid cords of squamous cells inside the ovary (intraovarian rete), a convoluted tubule of columnar, partly ciliated cells outside it (extraovarian rete), and a connecting rete between them. In human, this cell is present in the fetal ovary from at least 8 weeks post-fertilization and expresses PAX8 and KRT19. In mouse, PAX8 marks the whole rete ovarii.

Definition xrefs: PMID:40105200; PMID:32716007; doi:10.1101/2022.07.20.500903

**Comment** (suggested rdfs:comment, with hasDbXref PMID:40105200)
The rete ovarii persists after birth in mouse, so this term is not limited to the fetal stage. In mouse, cells of the extraovarian rete secrete proteins into a lumen whose contents flow towards the ovary.

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
epithelial cell (CL:0000066)

Suggested logical definition: 'epithelial cell' (CL:0000066) and part_of some 'rete ovarii' (UBERON:0010185).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
rete ovarii (UBERON:0010185)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903). Related requests: epithelial cell of Mullerian duct (#3942), Mullerian and mesonephric duct mesenchymal cells (#3935, #3939).

Why the term is needed: CL has no cell type for the rete ovarii, or for the rete testis (OLS4 searches "rete ovarii" and "rete" in CL, 2026-12-15: only UBERON and GO classes). UBERON has rete ovarii (UBERON:0010185). The atlas maps this population to secretory epithelial cell (CL:1100001). That is too broad, and it is not clear that it fits every cell type here.

Why the parent is epithelial cell and not secretory epithelial cell: the evidence for secretion is from the mouse extraovarian rete only (PMID:40105200). The cells of the intraovarian rete form solid cords with no lumen. The human fetal cells in this atlas are labelled "undifferentiated". So "secretory" is not shown for all rete ovarii cells, and we use the broader parent. If CL editors prefer secretory epithelial cell, the logical definition still holds.

Why the term is not limited to fetal cells: the atlas population is fetal, but in mouse the rete ovarii persists into adulthood (PMID:40105200), and in human it is described in the hilum of adult ovaries (PMID:32716007). A fetal-only term would leave the adult cells without a term. A fetal subtype can be added later if needed.

The atlas population (please note):
- L4 'Epi_reteOvarii_Fetal_Undiff' and L3 'Rete ovarii epithelial'. Organ-part breakdown: "gonad and extragonadal" samples 0.56, gonad 0.42.
- The atlas gives no markers for this population. The markers in the definition (PAX8, KRT19) come from Taelman et al. (2022), not from the atlas.
- Lorenzi et al. (2025) do not name a rete ovarii population. They describe Wolffian-like FXYD2+ epithelial cells near the fallopian tube (epoophoron) in female fetuses up to 21 PCW (PMID:41407855). The epoophoron is a separate mesonephric remnant, but this population may overlap with ours. We could not check this with the data we have.

Evidence basis for location/lineage claims:
- "part of the rete ovarii at the hilum of the ovary": direct (rank 1). PAX8 and KRT19 immunofluorescence, human fetal ovary at 8 and 18 weeks post-fertilization (doi:10.1101/2022.07.20.500903). Hilum location from a review of human ovarian anatomy (PMID:32716007).
- "arises from a subset of the mesonephric tubules": direct (rank 1–2). Pax8 reporter (Pax8-rtTA; Tre-H2B-GFP) imaging across development, mouse (PMID:40105200). Not genetic lineage tracing. In human, mesonephric origin is the long-held anatomical view (PMID:32716007) and was not tested directly.
- "female counterpart of the rete testis": the same mouse study (PMID:40105200) and human scRNA-seq showing rete ovarii cells comparable to rete testis epithelial cells (doi:10.1101/2022.07.20.500903).
- "three regions: intraovarian, connecting and extraovarian rete": direct (rank 1). Confocal imaging, mouse (PMID:40105200).
- "present in the fetal ovary from at least 8 weeks; PAX8+ KRT19+": direct (rank 1). scRNA-seq plus immunofluorescence, human (doi:10.1101/2022.07.20.500903).

ASTA (Semantic Scholar) searches run (2026-12-15):
- Relevance search: `"rete ovarii epithelium development PAX8 ovary"`: found Anbarci et al. 2025 and 2024, McKey et al. 2022, McNatty et al. 1995.
- Snippet search: `"human fetal ovary rete ovarii PAX8 epithelial cells single-cell"`: found Taelman et al. 2022 (human fetal rete ovarii cells, PAX8+ KRT19+ PCP4+).
- Snippet search: `"rete ovarii cells derived from mesonephros mesonephric origin human fetal ovary"`: found Kinnear et al. 2020, Jha et al. 2022, Zhang and Zhang 2025.
- Snippet search in Lorenzi et al. 2025: `"rete ovarii PAX8 epithelial cells fetal ovary mesonephros"`: no rete ovarii population; found the epoophoron population above.
- Relevance search for a journal version of Taelman et al.: none found; the bioRxiv preprint is cited.
- Lardenois et al. 2023 (bioRxiv, doi:10.1101/2023.08.07.552336) also reports rete ovarii cells in human fetal gonads (as cited by PMID:40105200). We did not read it, so it is not cited above.

**Key references**
- Anbarci DN, McKey J, Levic DS, Bagnat M, Capel B, "Rediscovering the rete ovarii, a secreting auxiliary structure to the ovary", eLife 2025 — PMID:40105200 (doi:10.7554/eLife.96662) — evidence: Pax8 reporter imaging, immunofluorescence, microinjection and mass spectrometry (mouse) — supports: rete ovarii arises from a subset of mesonephric tubules, like the rete testis; three regions and their cell shapes; PAX8 marks the whole rete ovarii; persists into adulthood; extraovarian rete secretes into a lumen that flows to the ovary.
- Taelman J et al., "Characterization of the human fetal rete region by single cell transcriptional analysis of gonads and mesonephros/epididymis", bioRxiv 2022 — doi:10.1101/2022.07.20.500903 — evidence: scRNA-seq and immunofluorescence (human fetal) — supports: rete ovarii epithelial cells in the human fetal ovary at 8 and 18 weeks; PAX8+ KRT19+; comparable to rete testis epithelial cells.
- Kinnear HM et al., "The ovarian stroma as a new frontier", Reproduction 2020 — PMID:32716007 (doi:10.1530/REP-19-0501) — evidence: review of ovarian anatomy (human and other mammals) — supports: rete ovarii are mesonephric remnants in the hilum of the ovary, lined by cuboidal or columnar epithelium; KRT19 in human rete ovarii.
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq with spatial mapping (human fetal) — supports: FXYD2+ Wolffian-like epoophoron epithelium in female fetuses (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Epi_reteOvarii_Fetal_Undiff' population (notes only).

---
*Drafted by cap_tracking from work item `082_human-reproductive-system-cell-atlas_rete-ovarii-epithelial-cell`. Review before posting.*
