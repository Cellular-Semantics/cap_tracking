# CL new term request: keratoblast

*Drafted from work item `200_ocular-surface_fetal-keratocytes` (data/work_items/) — atlas: Ocular surface, project_id: 1077.*

**Preferred term label**
keratoblast

**Synonyms** (add reference(s), please)
- embryonic keratocyte (related) — Lwigale, Cressy & Bronner-Fraser 2005 describe late-stage embryonic keratocytes that are not yet terminally differentiated (PMID:16263107)
- fetal keratocyte (related) — used for developing corneal stromal cells in single-cell atlases, e.g. the CAP label "Fetal Keratocytes" (CAP project 1077, dataset 3578). Related, not exact: such labels usually also contain young keratocytes.

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A neural crest derived fibroblast that is located in the developing corneal stroma. It arises from neural crest cells of the periocular mesenchyme that migrate into the cornea between the corneal epithelium and the corneal endothelium. It proliferates, synthesizes the extracellular matrix of the embryonic stroma and differentiates into a keratocyte (PMID:25819456). Unlike the mature keratocyte, it is not terminally differentiated and retains neural crest progenitor potential (PMID:16263107). In mouse, keratocan (Kera) is expressed in periocular mesenchyme migrating toward the cornea from E13.5 (PMID:9712886), whereas the corneal crystallin ALDH3A1, a marker of mature keratocytes, is undetectable in the embryonic cornea and appears only after birth (PMID:23159885).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
neural crest derived fibroblast (CL:0000005)

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
substantia propria of cornea (UBERON:0001777), during embryonic and fetal development. Arises from periocular mesenchyme (UBERON:0004017).

**Your ORCID**
[NEEDS CURATOR INPUT]

**Additional notes or concerns**
Suggested relations: develops_from periocular mesenchyme cells of neural crest origin; develops_into keratocyte (CL:0002363). We put it under neural crest derived fibroblast (CL:0000005), as a sibling of keratocyte, not under keratocyte, because it is the keratocyte's precursor rather than a kind of keratocyte. mesenchymal cell (CL:0008019) is a possible alternative parent if CL editors prefer.

Why we are asking: CAP's Human Ocular Surface atlas (project 1077, dataset 3578) has a label "Fetal Keratocytes" (82,178 cells, 11–23 weeks post-fertilization) mapped to keratocyte. CL has no term for the developing stage, and no existing issue requests one (searched "keratocyte" and "keratoblast" in this tracker; OLS4 has no "keratoblast" in CL). We are **not** asking for the CAP label to move to this term. The label most likely mixes keratoblasts and young keratocytes, and its source authors call the cells keratocytes "in various states of maturation and proliferation" (PMID:33865984). It stays mapped to keratocyte. The new term is for data that can resolve the earlier stage.

Our own reading of the CAP data (not published; for context only): KERA is detected in 87% of these fetal cells (as in adult keratocytes, 87.5%). ALDH3A1, PTGDS and ANGPTL7 are detected in ≤14% (against ≥89% in adult keratocytes). 6–11% express MKI67 or TOP2A. Against fetal fibroblasts, KERA and CHST6 are among the top genes. CHST6 and PTGDS are standard keratocyte markers (PMID:31310658).

Evidence basis for location/lineage claims:
- "located in the developing corneal stroma" — direct (rank 1): histology of developing cornea, chick, with mammals stated comparable (PMID:25819456); human: KERA and LUM immunofluorescence in fetal corneal stroma, 10–21 PCW (PMID:33865984)
- "arises from neural crest cells of the periocular mesenchyme that migrate into the cornea" — direct (rank 1): developmental histology, chick, mammals stated comparable (PMID:25819456); mouse Kera expression in migrating periocular mesenchyme (PMID:9712886)
- "differentiates into a keratocyte" — direct (rank 1–2) in chick and review (PMID:25819456); inferred (rank 3) in human from clustering and label transfer across 10–21 PCW (PMID:33865984)
- "not terminally differentiated; retains neural crest progenitor potential" — direct (rank 1): transplantation of late embryonic keratocytes into earlier embryos, chick (PMID:16263107)
- "ALDH3A1 absent from embryonic cornea, appears after birth" — direct (rank 1–2), rat and mouse (PMID:23159885); no human timing found
Most mechanistic evidence is from chick and rodent. Human evidence is the single-cell atlas and immunofluorescence (PMID:33865984).

Literature search: Asta (Semantic Scholar) relevance and snippet searches for "keratoblast", "keratocyte precursor", "fetal keratocytes", "periocular mesenchyme keratocyte differentiation keratocan", "ALDH3A1 crystallin onset cornea"; full text of PMC8343164. Full evidence dossier: reports/ocular-surface/evidence/200_ocular-surface_fetal-keratocytes.md.

**Key references**
- Chen S, Mienaltowski MJ, Birk DE. Regulation of corneal stroma extracellular matrix assembly. Exp Eye Res 2015 — PMID:25819456 (doi:10.1016/j.exer.2014.08.001) — evidence: review of developmental histology (chick; mammals compared) — supports: keratoblasts arise from neural crest, synthesize the embryonic stroma, proliferate and differentiate into keratocytes
- Lwigale PY, Cressy PA, Bronner-Fraser M. Corneal keratocytes retain neural crest progenitor cell properties. Dev Biol 2005 — PMID:16263107 (doi:10.1016/j.ydbio.2005.09.046) — evidence: transplantation (chick) — supports: embryonic keratocytes are not terminally differentiated
- Liu CY et al. The cloning of mouse keratocan cDNA and genomic DNA and the characterization of its expression during eye development. J Biol Chem 1998 — PMID:9712886 (doi:10.1074/jbc.273.35.22584) — evidence: in situ expression (mouse) — supports: Kera expressed from E13.5 in periocular mesenchyme migrating toward cornea
- Vasiliou V et al. Aldehyde dehydrogenases: from eye crystallins to metabolic disease and cancer stem cells. Chem Biol Interact 2013 — PMID:23159885 (doi:10.1016/j.cbi.2012.10.026) — evidence: review of expression studies (rat, mouse) — supports: ALDH3A1 undetectable in embryonic eye, rises after birth
- Dos Santos A et al. Differentiation capacity of human mesenchymal stem cells into keratocyte lineage. IOVS 2019 — PMID:31310658 (doi:10.1167/iovs.19-27008) — evidence: review statement and qPCR (human cells in vitro) — supports: KERA, LUM, ALDH3A1, PTGDS and CHST6 as keratocyte markers
- Collin J et al. A single cell atlas of human cornea that defines its development, limbal progenitor cells and their interactions with the immune cells. Ocul Surf 2021 — PMID:33865984 (doi:10.1016/j.jtos.2021.03.010) — evidence: scRNA-seq, label transfer, immunofluorescence (human, 10–21 PCW) — supports: human fetal stromal cells express KERA/LUM; multiple fetal keratocyte states; source of the CAP label

---
*Drafted by cap_tracking from work item `200_ocular-surface_fetal-keratocytes`. Review and fill in every [NEEDS CURATOR INPUT] before posting.*
