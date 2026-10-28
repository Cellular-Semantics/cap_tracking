# CL new term request: intestinal submucosal fibroblast

*Drafted from `data/findings_tracker.xlsx` row `072_gut_submucosal-fibroblasts-s3` — atlas: Gut, project_id: 1030 (Integrated Human Gut Cell Atlas, labelset hgca_celltype_v1, dataset "Stroma", 5,204 cells, confirmed live on CAP as of this draft — see Additional notes for the dataset-id correction).*

**Preferred term label**
intestinal submucosal fibroblast

**Synonyms** (add reference(s), please)
- submucosal fibroblast (S3) — CAP/HGCA curator label, project 1030 (`data/archive/2026_01_09_ols_report.csv` row 2)
- S3 fibroblast — HGCA stromal-lineage nomenclature (S1/S2/S3 fibroblast compartments), per the same curator rationale
- related (not exact synonym): trophocyte — PMID:37028407 describes a deep sub-cryptal CD81+ PDGFRAlo trophocyte population with an overlapping marker/location profile, but trophocyte identity has not been established as equivalent to this CAP label; flagged as related, not merged

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A fibroblast located in the submucosa of the intestine, positioned deeper than the lamina propria and crypt-associated subepithelial fibroblast populations. Cells in this compartment occupy the crypt-base and sub-cryptal region and support epithelial stem cell maintenance by secreting Wnt potentiators and BMP antagonists, resembling the deep sub-cryptal CD81+ PDGFRAlo trophocyte population shown to sustain intestinal stem cell function ex vivo along a spatial gradient with more superficial peri-cryptal fibroblasts (PMID:37028407). Distinct colonic mesenchymal fibroblast subsets, including niche populations positioned near epithelial crypts, have been defined by single-cell profiling of the human colonic mesenchyme (PMID:30270042). Expresses GREM1, RSPO3, C7, PTGS2, THY1, SEMA3A, and GLI1 (CAP project 1030).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
fibroblast (CL:0000057) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000057

Matches the existing sibling-term pattern: `intestinal subserosal fibroblast` (CL:4052005), `intestinal lamina propria fibroblast` (CL:4047023), and `subepithelial intestinal fibroblast` (CL:4052007, parent of `crypt-bottom fibroblast` CL:4052008 and `crypt-top fibroblast` CL:4052009) all parent directly to `fibroblast` (CL:0000057) rather than to an intermediate "intestinal fibroblast" node — this term should follow the same pattern for consistency.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
intestinal submucosa (UBERON:0009566) — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0009566 (general "intestine" term used, not a segment-specific one, because this label's cells span both small intestine (ileum, jejunum, duodenum) and large intestine (colon, caecum, rectum, appendix) per the live CAP tissue-metadata breakdown on this dataset)

**Your ORCID**
Not provided

**Additional notes or concerns**
class: new-term-requested-by-curators
section_ref: 1;5a
verdict: correct

CL confirmed to currently have subepithelial, subserosal, lamina propria, crypt-bottom, crypt-top, and fibroblastic reticular intestinal fibroblast terms (verified via OLS4 search, 2026-10) but no submucosal member — the curator's gap claim is correct.

**Dataset-id correction**: `findings.tsv` (row F060) and the archived `2026_01_09_ols_report.csv` (row 2) both cite this label as living on datasets `3400,3401` ("All Cells" / "Stromal Lineage"). Live CAP (checked via `cap labelsets` during this draft) now serves the same label — same name, same cell count, 5,204 — under current dataset ids **3548** ("Human Gut Cell Atlas (HGCA) v1 - All Cells") and **3545** ("Human Gut Cell Atlas (HGCA) v1 - Stroma"). CAP appears to have re-indexed its gut-atlas datasets since the Jan 2026 snapshot; use the current ids when locating this label on CAP.

CAP's own curator rationale (`data/archive/2026_01_09_ols_report.csv` row 2): "Submucosal S3 fibroblasts occupy deeper layers and crypt base regions and are enriched for GREM1, C7, OLFM4, PTGS2, THY1, SEMA3A and GLI1, consistent with crypt-support or trophocyte roles. Cluster-level annotations describe RSPO3, GREM1, DCN and C3 as strong markers of submucosal fibroblasts... S3 populations have lower dataset diversity and appear deeper than lamina propria fibroblasts, especially in resection-derived data... This is a commonly used label in literature for deeper tissue (submucosa) gut fibroblasts, and fits with existing S2a/S2b labels. It is supported by HGCA subclustering."

A related label in the same project, "Muscularis Propria Fibroblasts" (`073_gut_muscularis-propria-fibroblasts`, also pending), is flagged by CAP's own curators as potentially overlapping with this S3/deep-submucosal compartment ("marker profiles suggest a deeper S3-like or muscle-adjacent fibroblast population... difficult to cleanly separate muscularis propria fibroblasts from subserosal or submucosal fibroblasts") — CL editors reviewing this issue may want to consider both NTRs together.

ASTA (Semantic Scholar) search note: searched `"submucosal fibroblast intestine GREM1 trophocyte crypt support S3"` (no results) and `"GREM1 trophocyte intestinal stem cell niche mesenchymal"` (used below) and `"colonic mesenchyme fibroblast subsets S1 S2 S3 inflammatory bowel disease Kinchen"` (used below) — found genuine supporting literature on the trophocyte/deep-niche biology rather than falling back to the atlas paper alone.

**Key references**
- Kraiczy J et al., "Graded BMP Signaling Within Intestinal Crypt Architecture Directs Self-organization of the Wnt-secreting Stem Cell Niche", Cell Stem Cell 2023 — PMID:37028407 — supports: deep sub-cryptal CD81+ PDGFRAlo trophocytes sustain intestinal stem cell function and form a spatial/molecular gradient with more superficial peri-cryptal fibroblasts, consistent with this label's "deeper than lamina propria, crypt-support" identity.
- Kinchen J et al., "Structural Remodeling of the Human Colonic Mesenchyme in Inflammatory Bowel Disease", Cell 2018 — PMID:30270042 — supports: single-cell profiling of the human colonic mesenchyme resolves multiple distinct fibroblast subsets, including a niche population near epithelial crypts, establishing the general precedent for fibroblast-subset resolution this NTR extends.

---
*Drafted by cap_tracking from `data/findings_tracker.xlsx#072_gut_submucosal-fibroblasts-s3`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
