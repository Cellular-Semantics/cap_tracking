# Citation check

- **Checked:** 2026-11-17.
- **Scope:** the 27 marker-evidence reports written by subagents, plus the hand-written Lower Crypt Colonocytes, Foveolar and Brunners additions.

## 1. Identifiers: all checked

- **Extraction:** every DOI, PMID and PMCID in the reports was extracted mechanically: 368 citation lines, 732 distinct identifiers.
- **Resolution:** each identifier was resolved with the Semantic Scholar batch API, the index behind ASTA.
- **Comparison:** each resolved title was compared with the title the report gives on the same line, or with the authors and year where no title is given.

| check | result |
|---|---|
| identifiers that do not resolve | 0 of 732 |
| identifiers on a line that point to a paper not named on that line | 0 |
| lines first flagged and then cleared by hand | 28 |

The 28 flagged lines fell into four groups:

- **Several papers on one line** (most of them). Each identifier was confirmed to sit next to its own title.
- **A preprint and its published version on one line.** Semantic Scholar keeps these as separate records.
- **Titles cut short with "…" in the report.** There are three: EEC N ×2 and Enterocyte Progenitors.
- **Citations given by author and year only:** Ramai 2017, Goldenring 2018, Tarapcsák 2025, Kanke 2021, Gordon 1985, Devall and Casey 2021, Zhan (TSPAN8). Each was checked against the resolved authors and year.

Two cautions the reports already note:

- **Mitrofanova et al. ref 29:** ASTA links this citation to an unrelated *Cell* 2020 macrophage paper. This is noted in `crypt-top-colonocytes.md` and `best4-colonocytes.md`, and the paper is not used as evidence. `enteroendocrine-cells-eec.md` lists the same *Cell* paper as a cited reference ("Neither was read").
- **Sur et al. 2023 is a zebrafish paper.** It is cited in `best4-colonocytes.md` only because it restates a human finding, and the report says so.

## 2. Quotes: sample of 8, all verbatim

One quote per report, taking the first sourced quote in each of 8 reports with high-impact claims. Each was searched in ASTA, restricted to the cited paper where possible.

| report | source | result |
|---|---|---|
| mature-goblet-cells | Serigado et al. 2022 (PMID 35530046) | verbatim, both parts joined by "…" |
| eec-s | Hysenaj et al. 2024 (PMID 38866945) | verbatim |
| microfold-cells-m-cells | Kanaya et al. 2012 (PMID 22706340) | verbatim |
| transiently-amplifying-cells-ta | Wang et al. 2019 (PMID 31753849) | verbatim, including the paper's "transientamplifying" |
| crypt-top-colonocytes | Fischer et al. 2001 (PMID 11231887) | verbatim |
| intestinal-stem-cells-isc | Clevers, ISCO 2008 congress abstract (summarising Barker et al. 2007) | verbatim; the report correctly says the quote is from the congress abstract, not Barker 2007 |
| neutrophils | Garrido-Trigo et al. 2023 (PMID 37495570) | verbatim |
| paneth-cells | He et al. 2022 (PMID 36002022) | verbatim |

## Not checked

- **The other quotes**, roughly 300, were not checked word for word.
- **Whether each quote supports the claim made from it.** This was judged only for the 8 sampled quotes, all of which do.
- **Claims attributed to figures,** which ASTA does not index.
