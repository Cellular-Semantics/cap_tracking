# CL new term request: urogenital sinus mesenchymal cell

*Drafted from work item `087_human-reproductive-system-cell-atlas_urogenital-sinus-fibroblast` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. Round 1 item "urogenital sinus fibroblast" in #3903. Named to match the Mullerian (#3935) and mesonephric (#3939) duct mesenchymal cell requests.*

**Preferred term label**
urogenital sinus mesenchymal cell

**Synonyms** (add reference(s), please)
- urogenital sinus mesenchyme cell — EXACT; "urogenital sinus mesenchyme" (PMID:35846302; PMID:41407855)

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A mesenchymal cell that is part of the mesenchyme surrounding the urogenital sinus in the embryo and fetus. In mouse, androgen signalling through the androgen receptor in this cell directs the adjacent urogenital sinus epithelium to form the prostate; when this cell lacks a functional androgen receptor, the sinus epithelium forms vagina-like structures instead (PMID:35846302). In human, this cell type is characterised by expression of GAP43 and TNC in the upper urogenital sinus, and of FOXF1 and FENDRR in the lower urogenital sinus (PMID:41407855).

Definition xrefs: PMID:41407855; PMID:35846302

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
mesenchymal cell (CL:0008019)

Suggested logical definition: 'mesenchymal cell' (CL:0008019) and part_of some 'urogenital sinus mesenchyme' (UBERON:0009845). UBERON defines that structure as "Mesenchyme that surrounds primitive urogenital sinus", so the axiom names the tissue directly (OLS4, 2026-12-11).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
urogenital sinus mesenchyme (UBERON:0009845), around the primitive urogenital sinus (UBERON:0000164)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903), listed there as "urogenital sinus fibroblast".

Why the term is needed: CL has no cell type for the urogenital sinus or its mesenchyme (OLS4 search "urogenital sinus" in CL, 2026-12-11: only UBERON and GO classes). The atlas maps this population to the bare fibroblast (CL:0000057).

Label and parent: the atlas calls these cells fibroblasts ('Urogenital sinus fibroblast', 'Mesen_UGSFib_Upper', 'Mesen_UGSFib_Lower'). The literature calls the tissue urogenital sinus mesenchyme, UBERON has a term for it, and the cells are fetal precursors of later stroma. So this request uses mesenchymal cell (CL:0008019), as do the Mullerian (#3935) and mesonephric (#3939) duct requests. If CL editors prefer fibroblast (CL:0000057), "urogenital sinus fibroblast" would fit. "Urogenital sinus fibroblast" is also the atlas L3 label, so it could be added as a related synonym.

Atlas labels: L3 'Urogenital sinus fibroblast'; L4 'Mesen_UGSFib_Upper' and 'Mesen_UGSFib_Lower' (35,358 cells in all), from the atlas's cell annotation on CAP (Human Female Reproductive System Cell Atlas v1, Cohen et al., 2026, doi:10.64898/2026.06.10.731198). The preprint's main text does not name these labels; it refers prenatal cell types to Lorenzi et al. (2025).

One term or two: Lorenzi et al. (2025) describe "GAP43 + TNC + upper and FOXF1 + FENDRR + lower mesenchyme" of the urogenital sinus (PMID:41407855). This request asks for one term for the whole urogenital sinus mesenchyme. Separate upper and lower child terms could be added later. We suggest waiting, for two reasons:
- In the atlas, the lower set (Mesen_UGSFib_Lower) matches its name: 70% of its cells carry the Lorenzi et al. label for lower urogenital sinus mesenchyme.
- The upper set (Mesen_UGSFib_Upper) is mixed: only 14% of its cells carry the Lorenzi et al. label for upper urogenital sinus mesenchyme. The rest carry 'Mesenchymal_GATA2' (43%), urogenital sinus ligament (34%) and uterine mesenchyme (21%) labels. (Our team's check of the atlas's Lorenzi et al. labels; the shares are as recorded and overlap.)

So the upper set may not be one cell type yet, and markers for an upper child term should wait for the next atlas release.

Later fate (not in the definition): in human fetuses at 9-21 PCW, Lorenzi et al. report SRD5A2+ GAP43+ upper and SRD5A2+ FENDRR+ lower mesenchyme in the prostate, and SRD5A2+ FENDRR+ mesenchyme under the urogenital sinus-derived vaginal epithelium (PMID:41407855). The shared markers suggest these come from the urogenital sinus mesenchyme. That is inferred from marker sharing (rank 3), so it is left out of the definition.

Markers: GAP43, TNC, FOXF1 and FENDRR come from our team's curator list and match Lorenzi et al. (2025) (PMID:41407855). Expression in the atlas cells was not checked for this draft.

Evidence basis for location/lineage claims:
- "part of the mesenchyme surrounding the urogenital sinus": direct (rank 1). Human: scRNA-seq mapped onto in situ sequencing and Visium (PMID:41407855; the figure panel for this population was not checked). Mouse: classic tissue recombination of urogenital sinus mesenchyme and epithelium (reviewed in PMID:35846302).
- "androgen receptor in this cell directs prostate formation; without it the sinus forms vagina-like structures": direct (rank 1), mouse. Tissue recombination with androgen-insensitive (Tfm) mesenchyme, reviewed in PMID:35846302 (original study Cunha and Lung 1978, PMID:681909; its abstract was not available to read, so it is not cited in the definition).
- "upper (GAP43+ TNC+) and lower (FOXF1+ FENDRR+) parts": scRNA-seq with spatial mapping, human (PMID:41407855).
- "gives rise to prostatic and lower vaginal stroma" (not in the definition): inferred (rank 3) from shared markers, human (PMID:41407855).

ASTA (Semantic Scholar) searches run (2026-12-11):
- Snippet search in Lorenzi et al. 2025: `"urogenital sinus mesenchyme upper lower GAP43 TNC FOXF1 FENDRR prostate vagina"`: found the upper/lower mesenchyme markers and the later prostate and vaginal mesenchyme.
- Snippet search: `"urogenital sinus mesenchyme androgen receptor induces prostate development tissue recombination Cunha"`: found Amato et al. 2022, Ghosh et al. 2011 and Neubauer et al. 1983 (mouse, rat); Cunha and Lung 1978 found by reference.
- research_priorities.tsv, which the curator list cites for splitting the upper set, is not in this repo and was not read.

**Key references**
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium (human fetal) — supports: GAP43+ TNC+ upper and FOXF1+ FENDRR+ lower urogenital sinus mesenchyme; later SRD5A2+ prostate and vaginal mesenchyme (notes only).
- Amato CM, Yao HH, Zhao F, "One Tool for Many Jobs: Divergent and Conserved Actions of Androgen Signaling in Male Internal Reproductive Tract and External Genitalia", Front Endocrinol 2022 — PMID:35846302 (doi:10.3389/fendo.2022.910964) — evidence: review of tissue recombination studies (mouse) — supports: androgen receptor in urogenital sinus mesenchyme decides prostatic versus vagina-like development of the sinus epithelium.
- Cunha GR, Lung B, "The possible influence of temporal factors in androgenic responsiveness of urogenital tissue recombinants from wild-type and androgen-insensitive (Tfm) mice", J Exp Zool 1978 — PMID:681909 (doi:10.1002/jez.1402050203) — evidence: tissue recombination (mouse) — supports: the original Tfm recombination study (notes only; abstract not read).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the atlas this population comes from (notes only; the labels are from the atlas's annotation on CAP).

---
*Drafted by cap_tracking from work item `087_human-reproductive-system-cell-atlas_urogenital-sinus-fibroblast`. Review before posting.*
