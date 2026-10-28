# CL new term request: muscularis propria fibroblast

*Drafted from `data/findings_tracker.xlsx` row `073_gut_muscularis-propria-fibroblasts` — atlas: Gut, project_id: 1030 (Integrated Human Gut Cell Atlas, labelset hgca_celltype_v1, dataset "Stroma" (current CAP id 3545), 2,419 cells, confirmed live on CAP during this draft).*

**Preferred term label**
muscularis propria fibroblast

**Synonyms** (add reference(s), please)
- fibroblast-like cell (FLC) of the tunica muscularis — literature term, PMID:22225616
- PDGFRA+ interstitial cell of the gut muscularis — descriptive, per PMID:22225616 and PMID:41474471 (flagged below as a classification question for CL editors, not a plain synonym)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A fibroblast forming branching networks within the tunica muscularis of the intestine, distributed through the circular and longitudinal smooth muscle layers and concentrated around the myenteric plexus. These cells express platelet-derived growth factor receptor alpha and small-conductance Ca2+-activated K+ (SK3/KCNN3) channels, lie closely apposed to varicosities of substance-P-positive excitatory and nNOS-positive inhibitory motor neurons, and are molecularly distinct from c-Kit+ interstitial cells of Cajal in human colon (PMID:22225616). This population mediates purinergic inhibitory neurotransmission from enteric motor neurons to smooth muscle, and its disruption abolishes post-junctional inhibitory motor responses (PMID:41474471). Also expresses DPT, C7, CA8, and PLCB4 (CAP project 1030).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
fibroblast (CL:0000057) — https://www.ebi.ac.uk/ols4/ontologies/cl/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCL_0000057

**A classification question for CL editors, flagged rather than silently resolved**: the literature supporting this definition (PMID:22225616, PMID:41474471, and the broader "fibroblast-like cell" / FLC body of work from the Sanders/Ward lab) consistently treats these cells as a distinct, electrically excitable interstitial-cell population functionally paired with interstitial cells of Cajal (ICC) in gut motility — not as a conventional ECM-secreting fibroblast. CL already classifies ICC outside the fibroblast lineage. Whether "muscularis propria fibroblast" should parent to `fibroblast` (CL:0000057, matching CAP's own current classification and this project's other S1/S2/S3-type fibroblast terms) or to a different interstitial-cell grouping is a judgment call CL editors are better placed to make than this tracker.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
muscular coat (UBERON:0006660) — https://www.ebi.ac.uk/ols4/ontologies/uberon/classes/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FUBERON_0006660 ("a region of muscle in many organs... adjacent to the submucosa membrane" — i.e. the tunica muscularis / muscularis propria / muscularis externa, used as a synonym in the literature cited above). No single UBERON term covers "muscle layer of intestine" generically; segment-specific terms exist (`muscle layer of small intestine` UBERON:0011201, `muscle layer of large intestine` UBERON:0011198) if CL editors prefer a narrower axiom.

**Your ORCID**
Not provided

**Additional notes or concerns**
class: new-term-requested-by-curators
section_ref: 1;5a
verdict: correct

CL confirmed to have no existing term for a PDGFRA+ fibroblast(-like) cell of the gut muscularis, nor a general "fibroblast-like cell" term distinct from interstitial cells of Cajal (verified via OLS4 search, 2026-10).

**This row carries real uncertainty the curator themselves flagged, and it should not be hidden from CL editors.** Per `data/archive/2026_01_09_ols_report.csv` row 11/26: *"our experts repeatedly note that some clusters with this label are present in many biopsy-derived datasets, which is difficult to reconcile with a strictly muscularis-only population... current spatial evidence is insufficient to cleanly separate muscularis propria fibroblasts from subserosal or submucosal fibroblasts in the integrated data. We therefore keep this label as a provisional deeper muscle-layer fibroblast class with moderate confidence... Do we need a 'deep S3' sub-label?"* The curator's tracker note adds: *"We should find a consensus from fibroblast experts and create a new label for these that fits the nomenclature."* `findings.tsv` (row F061) similarly flagged this as `needs-literature` and noted CAP's own ask for "expert consensus on nomenclature first" as "a reasonable blocker."

The literature search below partially resolves that uncertainty: independent of CAP's internal atlas data, there is a well-established, human-colon-specific body of work (Kurahashi/Sanders/Ward) describing PDGFRA+/SK3+ fibroblast-like cells specifically resident in the tunica muscularis, anatomically and functionally distinct from both ICC and from subepithelial/subserosal/submucosal PDGFRA+ fibroblast populations (compare PMID:23429582, which describes a *subepithelial* PDGFRA+ population as a contrast case). That supports treating "muscularis propria fibroblast" as a real, distinct anatomical/functional class rather than a mislabeled S3/subserosal cluster. It does **not** resolve CAP's separate, internal concern that some atlas clusters carrying this label may be misassigned (e.g. biopsy-derived material that shouldn't reach the muscularis layer at all) — that is a CAP-side annotation-QC question this NTR cannot settle, and the curator should weigh it before applying this mapping broadly.

A related label in the same project, "Submucosal Fibroblasts (S3)" (`072_gut_submucosal-fibroblasts-s3`, already filed as https://github.com/obophenotype/cell-ontology/issues/3814), is flagged by CAP's own curators as potentially overlapping with this population from the other direction. CL editors reviewing this issue may want to consider both together.

ASTA (Semantic Scholar) search note: searched `"PDGFRA fibroblast-like cells muscularis propria gut smooth muscle purinergic"`, `"KCNN3 CA8 PLCB4 DPT fibroblast intestine muscularis"` (no results), and `"SK3 KCNN3 PDGFRA fibroblast-like cells purinergic neurotransmission gastrointestinal smooth muscle"` — found genuine, human-colon-specific supporting literature rather than falling back to the atlas paper alone.

**Key references**
- Kurahashi M et al., "Platelet derived growth factor receptor α-positive cells in the tunica muscularis of human colon", Journal of Cellular and Molecular Medicine 2012 — PMID:22225616 — supports: PDGFRA+ fibroblast-like cells form networks through the circular/longitudinal muscle layers and myenteric plexus of human colon, express SK3 (KCNN3), lie against excitatory/inhibitory motor neuron varicosities, and are molecularly distinct from c-Kit+ ICC — i.e. this exact population, in human colon specifically.
- Hwang S, Sanders K, Ward SM, "Disruption of gastrointestinal PDGFRα+ cells leads to loss of post-junctional inhibitory motor responses", American Journal of Physiology - Gastrointestinal and Liver Physiology 2025 — PMID:41474471 — supports: PDGFRA+ cells in the GI smooth muscle layers co-express Kcnn3 and P2ry1, and disrupting them specifically abolishes purinergic inhibitory motor neurotransmission — functional confirmation of the population's role.
- Kurahashi M et al., "A novel population of subepithelial platelet-derived growth factor receptor α-positive cells in the mouse and human colon", American Journal of Physiology - Gastrointestinal and Liver Physiology 2013 — PMID:23429582 — supports (as a contrast case): a separate, *subepithelial* PDGFRA+ fibroblast population exists in the same tissue, reinforcing that the muscularis-resident population described above is anatomically distinct rather than the same cells relabeled.

---
*Drafted by cap_tracking from `data/findings_tracker.xlsx#073_gut_muscularis-propria-fibroblasts`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
