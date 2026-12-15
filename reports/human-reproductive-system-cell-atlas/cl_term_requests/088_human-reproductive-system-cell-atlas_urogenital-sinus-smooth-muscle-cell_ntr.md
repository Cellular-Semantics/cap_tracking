# CL new term request: smooth muscle cell of urogenital sinus

*Drafted from work item `088_human-reproductive-system-cell-atlas_urogenital-sinus-smooth-muscle-cell` (data/work_items/) — atlas: Human Reproductive System Cell Atlas. Body for CL issue #3946 (opened 2026-12-11 with an empty body, titled "urogenital sinus smooth muscle cell").*

**Preferred term label**
smooth muscle cell of urogenital sinus

**Synonyms** (add reference(s), please)
- urogenital sinus smooth muscle cell — EXACT

**Definition** (free text, with reference(s), please. PubMed ID format is PMID:XXXXXX)
A smooth muscle cell that is part of the urogenital sinus, the ventral part of the embryonic cloaca that gives rise to the bladder, the urethra and, in females, the lower vagina and vestibule. This cell differentiates from the urogenital sinus mesenchyme that surrounds the endodermal sinus epithelium; in rodents, this differentiation requires a signal from the epithelium, likely Sonic hedgehog. In the future bladder, smooth muscle forms first in the outer mesenchyme and spreads towards the lumen, leaving the layer under the epithelium largely free of it. In human, smooth muscle first appears in the wall of the future bladder at about 8 weeks post-conception.

Definition xrefs: PMID:20541860; PMID:28127497; PMID:41407855

**Comment** (suggested rdfs:comment, with hasDbXref doi:10.64898/2026.06.10.731198)
Annotated as 'Mesen_UGSSMCs' (L3) in the Human Female Reproductive System Cell Atlas v1 (Cohen et al., 2026). This term covers smooth muscle while the urogenital sinus is still an embryonic structure. Smooth muscle cells of the organs it becomes have their own terms, e.g. smooth muscle cell of bladder (CL:0002597) and smooth muscle cell of prostate (CL:1000487).

**Parent cell type term** (check the hierarchy here https://www.ebi.ac.uk/ols4/ontologies/cl)
smooth muscle cell (CL:0000192)

Suggested logical definition: 'smooth muscle cell' (CL:0000192) and part_of some 'primitive urogenital sinus' (UBERON:0000164). UBERON's primitive urogenital sinus is an embryonic structure (a gross anatomical part, not an epithelium), so a smooth muscle cell in its wall can be part of it. Its epithelium (UBERON:0004902) and mesenchyme (UBERON:0009845) are separate UBERON terms. An optional extra axiom is develops_from some 'urogenital sinus mesenchyme' (UBERON:0009845), linking to the urogenital sinus mesenchymal cell request (#3943).

**Anatomical structure where the cell type is found** (check Uberon for anatomical structures: https://www.ebi.ac.uk/ols4/ontologies/uberon)
primitive urogenital sinus (UBERON:0000164)

**Your ORCID**
https://orcid.org/0009-0003-5092-2089

**Additional notes or concerns**
Part of the Human Reproductive System Cell Atlas round 1 (#3903). Related requests: urogenital sinus mesenchymal cell (#3943), smooth muscle cell of vagina (#3932), smooth muscle cell of cervix (#3929).

Why the term is needed: CL has no cell type for the urogenital sinus (OLS4 searches "urogenital sinus" and "urogenital sinus smooth muscle" in CL, 2026-12-11: only UBERON and GO classes). CL has smooth muscle terms for organs that come from the sinus (bladder, CL:0002597; prostate, CL:1000487) but none for the embryonic sinus itself, and no urethral smooth muscle term. The atlas maps this population to the bare smooth muscle cell (CL:0000192).

Please check: does a stage-specific term fit here? The urogenital sinus is transient. Its smooth muscle could instead be annotated to the term for the organ it is becoming (bladder, urethra, vagina). We ask for the sinus term because:
- the atlas names the population by the sinus, not by an organ;
- CL already has terms for cells of transient embryonic structures, and the Mullerian and mesonephric duct requests in this round (#3935, #3939, #3942) follow the same pattern.
If CL editors prefer organ terms, the population could go to smooth muscle cell of vagina (#3932) or a urethral smooth muscle term instead.

The atlas population (please note):
- 'Mesen_UGSSMCs' (L3), 383 cells, from our team's curator list. Organ-part breakdown: "uterus, cervix, vagina" samples 0.50 and lower tract 0.24.
- The label does not say "Fetal", but the urogenital sinus exists only before birth, so we read this as a fetal population. The age of the cells was not checked.
- The atlas has a second fetal lower-tract smooth muscle population, 'Mesen_VaginaSMCs_Lower_Fetal' ("Fetal lower vaginal smooth muscle"; #3932). The lower vagina comes from the urogenital sinus (PMID:41407855). So the two populations may overlap, or 'Mesen_UGSSMCs' may be urethral or vestibular smooth muscle. We could not tell which from the data we have.
- The atlas gives no markers for this population, and Lorenzi et al. (2025) do not name a urogenital sinus smooth muscle population. They describe a MYH11+ smooth muscle layer around each developing organ (PMID:41407855). So no markers are put in the definition.

Most of the developmental evidence is from the bladder (the upper part of the sinus), mostly in rodents. We found no study of smooth muscle formation around the lower sinus (urethra, lower vagina) in human. In mouse at 17 dpc, Acta2+ smooth muscle forms the muscularis of the pelvic urethra and is also in the vagina (PMID:21905163).

Evidence basis for location/lineage claims:
- "part of the urogenital sinus, which gives rise to the bladder, urethra and, in females, the lower vagina and vestibule": UBERON's definition of UBERON:0000164 (bladder, urethra, vestibule); human scRNA-seq with spatial mapping for urogenital sinus-derived lower vagina (PMID:41407855).
- "differentiates from the urogenital sinus mesenchyme surrounding the endodermal epithelium": direct (rank 1). Tissue recombination and organ culture, mouse and rat, reviewed (PMID:20541860).
- "requires a signal from the epithelium, likely Sonic hedgehog": direct (rank 1) for the epithelial signal (tissue recombination: isolated E12 bladder mesenchyme does not form smooth muscle unless urothelium or Shh is added), rodent; Shh as the signal is the review's conclusion (PMID:20541860).
- "forms first in the outer mesenchyme and spreads towards the lumen; the layer under the epithelium stays largely free of it": histology, rodent, reviewed (PMID:20541860).
- "in human, first appears in the wall of the future bladder at about 8 weeks": direct (rank 1). Serial histology of human embryos and fetuses (PMID:28127497).

ASTA (Semantic Scholar) searches run (2026-12-11):
- Snippet search in Lorenzi et al. 2025: `"urogenital sinus smooth muscle cells vagina prostate fetal"`: found MYH11+ smooth muscle around each organ and the urogenital sinus-derived vagina; no urogenital sinus smooth muscle population.
- Snippet search: `"urogenital sinus mesenchyme differentiates into smooth muscle cells"`: found Tasian et al. 2010, Islam et al. 2013 and Jin et al. 2016 (bladder).
- Snippet search: `"human fetal urogenital sinus smooth muscle alpha-actin immunohistochemistry development urethra vagina"`: found Jin et al. 2016, Shen et al. 2018 and Abler et al. 2011. Shen et al. 2018 (PMID:30287094; human fetal lower urogenital tract immunohistochemistry) was not read beyond the abstract, which does not describe smooth muscle.
- Snippet search restricted to Tasian et al. 2010: `"urothelium required to induce smooth muscle differentiation bladder mesenchyme tissue recombination Shh"`: confirmed the epithelial-signal and Shh statements.

**Key references**
- Tasian G, Cunha G, Baskin L, "Smooth Muscle Differentiation and Patterning in the Urinary Bladder", Differentiation 2010 — PMID:20541860 (doi:10.1016/j.diff.2010.05.004) — evidence: review of tissue recombination, organ culture and histology (mouse, rat) — supports: bladder forms from the upper urogenital sinus; its mesenchyme forms smooth muscle; an epithelial signal (likely Shh) is needed; smooth muscle forms outside-in, sparing the subepithelial layer.
- Jin ZW et al., "Descent of mesonephric duct to the final position of the vas deferens in human embryo and fetus", Anat Cell Biol 2016 — PMID:28127497 (doi:10.5115/acb.2016.49.4.231) — evidence: serial histology (human embryos and fetuses) — supports: smooth muscle first seen in the future bladder wall at 8 weeks; rhabdosphincter (striated) muscle along the future urethra.
- Lorenzi V et al., "Spatiotemporal cellular map of the developing human reproductive tract", Nature 2025 — PMID:41407855 (doi:10.1038/s41586-025-09875-2) — evidence: scRNA-seq mapped onto in situ sequencing and Visium (human fetal) — supports: urogenital sinus-derived lower vagina; MYH11+ smooth muscle around each developing organ (notes).
- Abler LL et al., "A High Resolution Molecular Atlas of the Fetal Mouse Lower Urogenital Tract", Dev Dyn 2011 — PMID:21905163 (doi:10.1002/dvdy.22730) — evidence: in situ hybridisation and immunofluorescence (mouse, 17 dpc) — supports: Acta2+ smooth muscle in the urethral muscularis and the vagina (notes only).
- Cohen CE et al., "An integrated multimodal pan-organ atlas of the female reproductive system across the lifespan contextualises gynaecological pathologies" (Human Female Reproductive System Cell Atlas v1), bioRxiv 2026 — doi:10.64898/2026.06.10.731198 — evidence: atlas annotation (human) — supports: the 'Mesen_UGSSMCs' label (comment and notes only).

---
*Drafted by cap_tracking from work item `088_human-reproductive-system-cell-atlas_urogenital-sinus-smooth-muscle-cell`. Review before posting.*
