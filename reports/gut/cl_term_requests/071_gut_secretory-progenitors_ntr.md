# CL new term request: secretory progenitor cell

*Drafted from `data/findings_tracker.xlsx` row `071_gut_secretory-progenitors` — atlas: Gut, project_id: 1030 (Integrated Human Gut Cell Atlas, labelset hgca_celltype_v1, datasets 3397 "Epithelial Lineage" and 3400 "All Cells").*

**Preferred term label**
secretory progenitor cell

**Synonyms** (add reference(s), please)
- secretory TA cell — CAP curator synonym, project 1030 (`data/archive/2026_01_09_ols_report.csv` row 10/37)
- secretory transit-amplifying cell — reflects relationship to parent class "transit amplifying cell of gut" (CL:4047017)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A transit amplifying cell of the gut epithelium that has committed to the secretory lineage, giving rise to goblet, enteroendocrine, Paneth, or tuft cells rather than absorptive enterocytes. Lineage commitment is driven by the transcription factor ATOH1, which specifies secretory over absorptive fate from the crypt progenitor pool (PMID:30055169; PMID:35081371). These cells retain residual proliferative activity while upregulating early secretory markers including TFF3, CLCA1, KLK1, HEPACAM2, ANXA13, and PHLDA2, and transcriptionally overlap with both the transit-amplifying compartment and nascent goblet/Paneth cells (PMID:36691900). Found in human small intestine and colon crypts (CAP project 1030).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
transit amplifying cell of gut (CL:4047017) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_4047017

Note: the row's `current_cl_id` (CL:1100001, secretory epithelial cell) is CAP's existing mapping, which the curator flags as not even an intestinal term. The row's `proposed_cl_id` (CL:0009012, transit amplifying cell of small intestine) is a closer *interim* mapping per section 5c, but it is not secretory-specific and does not cover the colon side of this project's cells — hence this NTR, with CL:4047017 (gut-wide, lineage-inclusive) as the more precise parent.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
intestine (UBERON:0000160) — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0000160 (general term used because this HGCA label spans both small intestine and colon crypts)

**Your ORCID**
Not provided

**Additional notes or concerns**
class: new-term-requested-by-curators; interim-mapping-available
section_ref: 5a;5c
Curator claim confirmed correct: CL:1100001 ("secretory epithelial cell") is not an intestinal term at all. §5c's suggested interim mapping, CL:0009012 ("transit amplifying cell of small intestine"), is closer but still not secretory-lineage-specific and is restricted to small intestine, whereas this label (4,875 cells) is drawn from both the "Epithelial Lineage" and "All Cells" HGCA datasets spanning the whole gut.

CAP's own curator rationale (`data/archive/2026_01_09_ols_report.csv` rows 10/37): "Epithelial secretory lineage progenitors clearly separate from early absorptive lineages in the gut cell atlas. These appear to be on their way to goblet, paneth, or EEC fates, with treffoils (TFF3), KLK1, CLCA1, and clear proliferative markers. Overlaps with TA and goblet cells so could be clearer." CAP's ontology assessment: "GCA supports an intermediate between TA/ISCs and mature, subtype differentiated secretory lineage cells like EEC progenitors or early goblet cells." A related label in the same project, "Tuft Progenitors" (CL:0002204 interim mapping), is described by CAP as a further intermediate state branching off from this secretory progenitor population — CL editors reviewing this issue may want to consider both together.

ASTA (Semantic Scholar) search note: searched `"secretory progenitor cell intestinal epithelium ATOH1 goblet enteroendocrine Paneth"` — found genuine marker-to-fate literature (cited below) rather than falling back to the atlas paper alone, though the atlas paper is also cited for dataset provenance.

**Key references**
- Gracz AD et al., "SOX4 Promotes ATOH1-independent Intestinal Secretory Differentiation Toward Tuft and Enteroendocrine Fates", Gastroenterology 2018 — PMID:30055169 — supports: ATOH1-dependent secretory lineage specification (enteroendocrine, goblet, Paneth) from intestinal stem/progenitor cells, distinct from the ATOH1-independent tuft path.
- Lin X et al., "IL-17RA-signaling in Lgr5+ intestinal stem cells induces expression of transcription factor ATOH1 to promote secretory cell lineage commitment", Immunity 2022 — PMID:35081371 — supports: ATOH1 induction in crypt stem/progenitor cells drives commitment to the Paneth/tuft/goblet/enteroendocrine secretory lineage.
- Gu N-X et al., "Frizzled 7 modulates goblet and Paneth cell fate, and maintains homeostasis in mouse intestine", Development 2023 — PMID:36691900 — supports: explicit use of "secretory progenitors" as the term for precursors of goblet and Paneth cells, and their transcriptional overlap with the broader transit-amplifying/absorptive-progenitor decision point.
- Kimler K et al., "The Human Gut Cell Atlas v1.0: A Unified, Community-Built Reference of Cellular Diversity Across the Gut", bioRxiv 2026 — DOI:10.64898/2026.10.09.753994 — supports: dataset provenance (this is the source atlas for CAP project 1030's consensus cell-type taxonomy); preprint, not yet peer-reviewed.

---
*Drafted by cap_tracking from `data/findings_tracker.xlsx#071_gut_secretory-progenitors`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
