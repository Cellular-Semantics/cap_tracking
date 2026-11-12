# Bone marrow vessels: human support and sinusoid fenestration

Literature check (step 4), 2026-11-11 to 2026-11-12. Working notes for a
possible new term request for "bone marrow sinusoid". Nothing here has been
posted anywhere.

## 1. Which marrow vessel terms have human support

Asta full-text passage searches (37 queries, passages read, not full papers).
"Not found" means not found in Asta's index.

| Term | Human support | Main evidence |
|---|---|---|
| Bone marrow sinusoid | Strong | Steiniger 2016 (10.1371/journal.pone.0168173); Panvini 2020 (10.3389/fcell.2020.596452); Bandyopadhyay 2024 preprint (10.1101/2024.03.14.585083) |
| Bone marrow arteriole | Strong | Same three studies |
| Transitional capillary / transition zone vessel | Moderate, depends on interpretation | Panvini 2020 ("probably part of the transitional zone capillary network"); Steiniger 2016 finds capillaries and sinuses rarely connect |
| Type H capillary | Moderate, thin | Wang 2017 (10.1038/cddis.2017.36); Gao 2020 (10.21037/apm-20-121). Marker cut-offs come from mouse |
| Trans-cortical vessel | Limited, disputed | Grüneboom 2019 (10.1038/s42255-018-0016-5, mainly mouse); disputed by Asghar 2020 (10.5115/acb.19.171) |
| Type L capillary | Weak | Mouse only |
| Central sinus / central vein of bone marrow | Weak | Reviews of the mouse long-bone model only |
| Emissary vein of bone | Strong in skull, weak in marrow | Katsarelias 2019 (10.1093/jscr/rjz090) is the one long-bone mention |
| Collecting sinusoid | None found | — |

## 2. Existing ontology terms (OLS4, checked 2026-11-11)

None of the nine has its own term. Nearest general terms:

- `UBERON:0003909` sinusoid (children: liver and spleen only). It sits under
  `UBERON:2005260` fenestrated capillary.
- `CL:0002262` endothelial cell of sinusoid (children: liver and spleen only).
- `UBERON:0001980` arteriole; `CL:1000412` endothelial cell of arteriole.
- `UBERON:8480067` bone marrow microvessel ("including arterioles and
  sinusoids"), no children, no CL counterpart.
- `CL:4047029` post-arteriole capillary cell, a possible home for
  transitional capillaries.

Re-check these ids in OLS4 before using them in a request.

## 3. Are marrow sinusoids fenestrated?

Why it matters: a bone marrow sinusoid term under `UBERON:0003909` would
inherit "fenestrated capillary".

**Answer:** yes in rodents, as diaphragmed fenestrae. Not shown in human.

Two different things get called "fenestrations":

- Permanent diaphragmed fenestrae, 60–80 nm.
- Large temporary openings, 1–3 µm, where blood cells cross the wall.

### Primary evidence

| Source | Species | What it shows |
|---|---|---|
| de Bruyn & Michelson 1979, J Cell Biol 82:708–14 (PMID 41843) | Rat | Diaphragmed fenestrae 60–80 nm, about 430 per mm of cell profile, in central and smaller sinusoids |
| Bankston & de Bruyn 1974, Am J Anat 141:281–90 | Rat | Carbon particles pass through the fenestrae |
| Muto 1976 (10.1679/AOHC1950.39.51) | Rat | Clusters of pores about 0.1 µm, plus temporary openings 1–3 µm |
| Nagaoka 1986, Br J Haematol (PMID 3460628) | Human (leukaemia biopsies, with controls) | Pores in the sinus lining. Abstract only seen |
| Kuto 1984, Ultrastruct Pathol 6:307–17 (PMID 6592869) | Human | Temporary large openings; lining otherwise continuous |
| Kuto 1982, J Clin Pathol 35:240–3 | Human | Methods paper; no mention of fenestrae |
| Hirasawa 1982 (PMID 7136467); Kuto 1982b (PMID 7136466); Kuto 1980 (PMID 7223332) | Human | Japanese, no abstracts; not read |

### Dissent

Sarin 2010, J Angiogenesis Res 2:14 (10.1186/2040-2384-2-14): marrow
endothelium "generally non-fenestrated" apart from temporary openings. Its
refs 40–44 are animal electron microscopy from 1967–79, mostly about cells
crossing the wall. It does not cite de Bruyn 1979 or Muto 1976.

### Reviews that state "fenestrated" without primary evidence

Kopp 2005 (Physiology 20:349–56); Testa 2020 (10.20517/2394-4722.2020.111);
Mosteo 2021 (10.3389/fcell.2021.635189); Adjei 2018 (Pharmaceutics 10:205;
"up to 170 nm" is inferred from mouse nanoparticle uptake); Bertolini & Roato
2022 (PMC9467890); Psaila 2009. Not citable as evidence. The browser Asta
answer ("very high confidence") reflects this agreement among reviews.

Not relevant: Taichman 2005, Blood 105:2631–9.

## 4. For a term request

- Cite de Bruyn & Michelson 1979 and Bankston & de Bruyn 1974 as primary
  evidence, and say they are rat studies. Cite Nagaoka 1986 for pores in
  human sinus lining.
- If the definition says "fenestrated", say "diaphragmed fenestrae, shown in
  rodents". These differ from the open fenestrae of liver sinusoids.
- Optionally note Sarin 2010 as a dissenting review.

## Open leads

- Full texts of Nagaoka 1986 and Kuto 1984 (Sanger library).
- McCuskey 1971, Blood 38:87–95.

PDFs read are in `reports/bone_marrow/raw/` (gitignored).
