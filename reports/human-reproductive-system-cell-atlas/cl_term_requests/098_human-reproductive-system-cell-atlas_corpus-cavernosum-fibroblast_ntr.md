# CL new term request: corpus cavernosum fibroblast

*Drafted from work item `098_human-reproductive-system-cell-atlas_corpus-cavernosum-fibroblast` (data/work_items/) — atlas: Human Reproductive System Cell Atlas (Human Female Reproductive System Cell Atlas v1).*

**Preferred term label**
corpus cavernosum fibroblast

**Synonyms** (add reference(s), please)
- cavernosal fibroblast — EXACT; "cavernosal fibroblasts" (PMID:35879305)
- fetal corpus cavernosum fibroblast — RELATED; the atlas's fine label 'Mesen_CorpusCavernosumFib_Fetal' (doi:10.64898/2026.06.10.731198)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A fibroblast that is part of a corpus cavernosum, one of the paired columns of erectile tissue in the penis and the clitoris. The corpora cavernosa form from mesoderm-derived mesenchyme of the genital tubercle in both sexes. In the fetus, this cell type is present in males and females alike, and is characterised by expression of SOX9 and PRR16 in human and of Sox9 in mouse. In the adult human penis, this cell is found throughout the trabecular tissue of the corpus cavernosum, between the sinusoids.

Definition xrefs: PMID:41407855; PMID:34155146; PMID:30249413; PMID:35879305

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
fibroblast (CL:0000057)

Suggested logical definition: 'fibroblast' (CL:0000057) and part_of some 'corpus cavernosum' (UBERON:0006609). UBERON:0006609 is the general term; its children are corpus cavernosum penis (UBERON:0004713) and corpus cavernosum clitoridis (UBERON:0006608) (OLS4, 2026-12-22). So one term covers both sexes.

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
corpus cavernosum (UBERON:0006609); in this atlas, corpus cavernosum clitoridis (UBERON:0006608) and the developing genital tubercle

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903).

Why the term is needed: CL has no cell type for the corpus cavernosum, the penis or the clitoris (OLS4 searches in CL for "corpus cavernosum", "penis fibroblast", "clitoris" and "genital tubercle mesenchymal cell", 2026-12-22: only UBERON classes came back). The atlas maps this population to the bare fibroblast (CL:0000057). Adult human corpus cavernosum fibroblasts are already well studied in single-cell work on erectile dysfunction (PMID:35879305; PMID:39299236), so the term would be used outside this atlas too.

Label and parent: the atlas calls these cells fibroblasts. Its Supplementary Table 2 classes them as Mesenchymal > Stromal-interstitial fibroblast > "Corpus cavernosum fibroblast" > "Fetal corpus cavernosum fibroblast". Studies of the adult tissue also call them fibroblasts (PMID:35879305). So this request uses fibroblast (CL:0000057), not mesenchymal cell. The other fetal requests in this round use mesenchymal cell (#3935, #3939) because those ducts are transient. The corpus cavernosum lasts for life, so a fibroblast term that covers fetal and adult cells seemed more useful. If CL editors prefer "corpus cavernosum mesenchymal cell" for the fetal cells, we are happy to change it.

Sex: the corpora cavernosa form in both the penis and the clitoris (PMID:30249413; PMID:38419143), and Lorenzi et al. 2025 found no sex-specific cell types in the developing penis or clitoris (PMID:41407855). So the term is not limited to one sex. The cells in this atlas all come from female fetuses (see below).

Fetal markers only: SOX9 and PRR16 come from fetal data. We found no report of SOX9 in normal adult corpus cavernosum fibroblasts. A review reports SOX9 in the corpus cavernosum of aged (14-month) mice and describes it as "ectopic" (PMID:37663955). This is why the definition limits the markers to the fetus. Adult human cavernosal fibroblasts fall into PI16+, APOC1+ and COMP+ groups, with six subclusters (PMID:35879305). None of these is specific to the corpus cavernosum, so none is used as a defining marker.

The atlas population (please note):
- L4 'Mesen_CorpusCavernosumFib_Fetal' and L3 'Corpus cavernosum fibroblast'. Atlas markers: SOX9;PRR16 (Supplementary Table 2). The atlas authors' rationale on CAP: "No CL term contains corpus cavernosum. SOX9/PRR16."
- 9,472 cells from 13 donors, all from one dataset (Lorenzi 2025) and all female fetuses. Age: 6.2–19 PCW; 63% before 8 PCW (the indifferent stage), 14% at 8–11 PCW, 23% at 12–19 PCW. Organ part: whole tract 3,612, lower tract 3,484, external genitalia 2,147, other 229.
- Agreement with the source paper's labels: 85% of the cells that carry a Lorenzi 2025 label are 'Corpus Cavernosum'; 9% are 'Prepuce' and 1.5% 'Glans'.
- Lorenzi et al. split this population further by stage: RFLNA+ GAS2+ early and TTYH1+ SCRG1+ late corpus cavernosum (PMID:41407855). The atlas label covers both, and so does this term.

Evidence basis for location/lineage claims:
- "part of a corpus cavernosum": in mouse, direct (rank 1). SOX9+ mesenchyme sits in the corpus cavernosum, shown by histology and marker staining (PMID:34155146). In human, annotation plus marker (rank 3–4). The population was named corpus cavernosum by marker expression in scRNA-seq (PMID:41407855). We did not check whether the paper's in situ sequencing or Visium data place SOX9+ PRR16+ cells in the human corpus cavernosum. The paper says only that it validated the urethral epithelium and the corpus spongiosum by spatial mapping.
- "corpora cavernosa form from mesoderm-derived mesenchyme of the genital tubercle in both sexes": a review of human fetal histology, immunohistochemistry and 3D imaging (PMID:30249413), and confocal imaging of the fetal penis and clitoris (PMID:38419143), human.
- "found throughout the trabecular tissue, between the sinusoids" (adult human penis): direct (rank 1). LUM, highly expressed in all fibroblast subclusters, was found by immunohistochemistry "widely distributed in the cavernosal trabecular region" (PMID:35879305). Note that LUM was also high in one smooth muscle subcluster (SMC4).

ASTA (Semantic Scholar) searches run (2026-12-22):
- Snippet search `"corpus cavernosum fibroblast SOX9 PRR16 fetal penis phallus single-cell"`: found Lorenzi et al. 2025, Amato & Yao 2021, Zhao et al. 2022 and Yin et al. 2024.
- Snippet search within Lorenzi et al. 2025, `"corpus cavernosum SOX9 PRR16 mesenchyme penis clitoris spatial"`: found the marker passage and the early/late stage split.
- Snippet search within Zhao 2022 and Yin 2024, `"fibroblast subclusters corpus cavernosum immunohistochemistry spatial distribution markers"`: found the adult fibroblast subclusters and the LUM staining.
- Snippet search `"Sox9 expression corpus cavernosum genital tubercle mesenchyme development"`: found Amato & Yao 2021, Hashimoto et al. 2023 and Armfield & Cohn 2021.
- Snippet search `"human fetal penis clitoris corpus cavernosum development immunohistochemistry mesenchymal condensation weeks gestation"`: found Baskin et al. 2018 and Aksel et al. 2024. No human study staining SOX9 in the fetal corpus cavernosum was found.
- Snippet search `"PRR16 expression corpus cavernosum or genital mesenchyme"`: nothing beyond Lorenzi et al. 2025. PRR16 rests on that paper and the atlas alone.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq annotation (human fetal, both sexes) — supports: SOX9+ PRR16+ corpus cavernosum mesenchyme in both sexes at all stages; no sex-specific cell types in the developing penis or clitoris; early (RFLNA+ GAS2+) and late (TTYH1+ SCRG1+) corpus cavernosum.
- Amato CM, Yao HH-C, "Developmental and sexual dimorphic atlas of the prenatal mouse external genitalia at the single-cell level", PNAS 2021 — PMID:34155146 (doi:10.1073/pnas.2103856118) — evidence: scRNA-seq with histology and marker staining (mouse fetal, both sexes) — supports: SOX9+ NR2F2− mesenchyme of the corpus cavernosum, which is separate from glans and prepuce mesenchyme.
- Baskin L et al., "Development of the Human Penis and Clitoris", Differentiation 2018 — PMID:30249413 (doi:10.1016/j.diff.2018.08.001) — evidence: review with histology, immunohistochemistry and 3D imaging (human fetal) — supports: penis and clitoris both have corporal bodies of sinusoidal erectile tissue in a tunica albuginea; mesoderm gives rise to the corporal bodies.
- Aksel S et al., "Neurovascular anatomy of the developing human fetal penis and clitoris", J Anat 2024 — PMID:38419143 (doi:10.1111/joa.14029) — evidence: confocal microscopy (human fetal) — supports: corporal bodies develop in both penis and clitoris (notes only).
- Zhao L-Y et al., "Single-cell transcriptome atlas of the human corpus cavernosum", Nat Commun 2022 — PMID:35879305 (doi:10.1038/s41467-022-31950-9) — evidence: scRNA-seq with immunohistochemistry (human adult penis) — supports: "cavernosal fibroblasts" as a name; fibroblasts across the trabecular region; PI16+, APOC1+ and COMP+ fibroblast groups.
- Yin Y et al., "Molecular and spatial signatures of human and rat corpus cavernosum physiopathological processes at single-cell resolution", Cell Rep 2024 — PMID:39299236 (doi:10.1016/j.celrep.2024.114760) — evidence: scRNA-seq with spatial transcriptomics (human and rat adult) — supports: corpus cavernosum fibroblast subtypes have distinct spatial distributions (notes only).
- Hashimoto D et al., "Emerging structural and pathological analyses on the erectile organ, corpus cavernous containing sinusoids", Reprod Med Biol 2023 — PMID:37663955 (doi:10.1002/rmb2.12539) — evidence: review (mouse) — supports: SOX9 in the aged mouse corpus cavernosum is ectopic (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Mesen_CorpusCavernosumFib_Fetal' population and its SOX9;PRR16 markers (synonym and notes).

---
*Drafted by cap_tracking from work item `098_human-reproductive-system-cell-atlas_corpus-cavernosum-fibroblast`. Review before posting.*
