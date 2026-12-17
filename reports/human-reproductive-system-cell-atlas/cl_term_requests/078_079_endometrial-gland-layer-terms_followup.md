# CL follow-up issue: endometrial gland layer terms — marker sentences apply to non-ciliated cells

*Drafted 2026-12-17 from work items `078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial` (functionalis) and `079_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial` (basalis). Follow-up to CL #3921 / PR #3922 and CL #3923 / PR #3924. Part of #3903. Posted by Maria as CL #3970 (https://github.com/obophenotype/cell-ontology/issues/3970) on 2026-12-17.*

**Title**
Endometrial gland layer terms: limit the marker sentences to non-ciliated cells

**Body**

CL:0020148 glandular epithelial cell of endometrial functionalis and CL:0020153 glandular epithelial cell of endometrial basalis (#3921, #3923) are defined by location:

- CL:0020148 ≡ 'glandular epithelial cell of endometrium' (CL:0009084) and part_of some 'functional layer of endometrium' (UBERON:0022356)
- CL:0020153 ≡ 'glandular epithelial cell of endometrium' (CL:0009084) and part_of some 'basal layer of endometrium' (UBERON:0022355)

CL:0009084 also has CL:4030042 glandular endometrial multiciliated epithelial cell under it. So a ciliated gland cell in either layer falls under the new terms, which is intended: the layer terms cut across the ciliated / unciliated split (CL:4030042 / CL:0002656).

The marker sentences in both definitions, though, describe the non-ciliated (secretory) gland cells. In the endometrial scRNA-seq studies cited, ciliated cells form a separate population (FOXJ1, PIFO, TP73) from the SOX9 and SCGB2A2 glandular populations (Garcia-Alonso et al., 2021, PMID:34857954). As written, the definitions read as if every cell of the term, ciliated ones included, expresses these markers.

**Proposed changes**

1. CL:0020148 glandular epithelial cell of endometrial functionalis — change the last sentence of the definition.

   Current:
   > In humans, it expresses SOX9 in the proliferative phase and SCGB2A2 in the secretory phase (Garcia-Alonso et al., 2021; Marečková et al., 2024).

   Proposed:
   > In humans, the non-ciliated cells express SOX9 in the proliferative phase and SCGB2A2 in the secretory phase (Garcia-Alonso et al., 2021; Marečková et al., 2024).

   Definition xrefs unchanged (PMID:32476144; PMID:34857954; PMID:39198675).

2. CL:0020153 glandular epithelial cell of endometrial basalis — change the last sentence of the definition.

   Current:
   > In humans, it expresses nuclear SOX9 and SSEA-1 (CD15), and cells at the gland bases also express CDH2 (Valentijn et al., 2013; Nguyen et al., 2017; Marečková et al., 2024).

   Proposed:
   > In humans, the non-ciliated cells express nuclear SOX9 and SSEA-1 (CD15), and those at the gland bases also express CDH2 (Valentijn et al., 2013; Nguyen et al., 2017; Marečková et al., 2024).

   Definition xrefs unchanged (PMID:23847113; PMID:29040564; PMID:32476144; PMID:36304009; PMID:39198675).

3. Optional: CL:0002656 glandular endometrial unciliated epithelial cell — add an rdfs:comment so that annotators see the layer terms:

   > Glandular epithelial cells of endometrium can also be classified by layer: glandular epithelial cell of endometrial functionalis (CL:0020148) and glandular epithelial cell of endometrial basalis (CL:0020153).

No changes to labels, synonyms, parents or logical definitions.

**Your ORCID**
https://orcid.org/0000-0003-2034-601X

---

## Notes for the curator (not for posting)

- Ids: CL:0020148 and CL:0020153 are read from `src/ontology/cl-edit.owl` on CL master (2026-12-17). They are not in OLS4 yet (CL release pending). Current definitions copied from the same file.
- CL:0009084, CL:0002656 and CL:4030042 checked in OLS4 on 2026-12-17: not obsolete; CL:0002656 and CL:4030042 are both under CL:0009084.
- The functionalis change is the clearer one: its markers (SOX9 in the proliferative phase, SCGB2A2 in the secretory phase) are glandular secretory-population markers in Garcia-Alonso 2021. For the basalis term, the cited studies (SOX9, SSEA-1, CDH2) did not look at ciliated cells separately. "the non-ciliated cells express" narrows the claim and does not say that ciliated cells lack these markers, so it stays within what the sources show.
- Evidence: `reports/human-reproductive-system-cell-atlas/evidence/078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial.md`, literature-check of 2026-12-17.
- Recorded with `add-cl-change` on both work items (2026-12-17).
