---
name: draft-github-issue
description: Draft a Cell Ontology (CL) New Term Request from a cap_tracking row whose action_route is github_issue or both. Reads the row's current/proposed mapping and evidence, applies CL's definition and naming conventions, and fills in the NTR stub so it's ready for human review. The curator posts it to the CL repo by hand; this repo has no way to post to GitHub. Afterwards, records the CL issue and PR links in the tracker.
---

# draft-github-issue

Turns one work item (`just findings {ROW_ID}` shows it) into a posting-ready Cell
Ontology New Term Request. Mirrors the judgment-call steps of
`~/Documents/GitHub/evidencell/workflows/cl-term-request.md`, sourced from the
work item instead of a KB YAML graph.

## CL's own guides: read these first

The Cell Ontology's editors publish how terms must be named, defined and
requested. They are the authority for every request this skill drafts;
the steps below apply them. Where this skill and CL's guides disagree,
follow CL's guides and say so in "Additional notes".

| Guide | Covers |
|---|---|
| [Guidelines for CL editors](https://github.com/obophenotype/cell-ontology/blob/master/docs/editing_guidelines.md) | Labels, definitions (what to include and avoid), comments, synonyms, citing the literature |
| [Writing textual definitions (SOP)](https://github.com/obophenotype/cell-ontology/blob/master/docs/textual_definitions_SOP.md) | Genus, differentia and gloss; the extended description; transcriptomic types |
| [LLM prompt guidelines for CL definitions](https://github.com/obophenotype/cell-ontology/blob/master/docs/LLM_prompt_guidelines_for_CL_definitions.md) | CL's standard prompt: 80-120 words, species for every marker, references inline |
| [How to contribute to CL](https://github.com/obophenotype/cell-ontology/blob/master/docs/contributing.md) | Writing an issue: pick the issue category, keep the `[NTR]` tag in the title, one term per issue |

The same guides apply to an issue asking CL to change existing terms (a
`cl_change` work item): use the matching issue category on CL's issue form.

## Run parameters

```
ROW_ID   # required — e.g. 007_optic-nerve_fibro-dura
```

The row must have `action_route` of `github_issue` or `both` — `gen-ntr`
refuses otherwise.

## Step 0 — An atlas not on CAP: gather its Atlas-reporter evidence first

For a Human Reproductive System Cell Atlas work item (atlas
`reproductive-system`), run the `atlas-reporter` skill before drafting, unless
the dossier already has an Atlas-reporter section at the branch's current
commit. It gives the atlas labels behind the term, the authors' positive and
negative markers, which published cell types the same cells were, and where
they came from. Use them in Steps 4b-6; cite the commit.

## Step 1 — Generate the stub

```
just gen-ntr {ROW_ID}
```

Writes `reports/{atlas_slug}/cl_term_requests/{ROW_ID}_ntr.md` (mechanical
fields only: current CL mapping as parent, raw `proposed_cl_term`, evidence,
notes). The work item then shows as drafted: that's worked out from the draft existing. Read the
stub — every `[NEEDS CURATOR INPUT]` placeholder is yours to fill below.

If a draft already exists, `gen-ntr` refuses and leaves it alone. Skip this
step and work on the existing draft. Never pass `--force` unless the user
asks: it replaces the draft, and any curated text in it, with a blank stub.

## Step 2 — Resolve the parent term

If the stub shows `[parent term required — no current_cl_id/current_cl_term
on this row ...]`, look up a plausible parent on OLS4
(https://www.ebi.ac.uk/ols4/ontologies/cl, or `mcp__ols4__searchClasses` if
available) before drafting further. Never leave this placeholder in the
version you hand to the curator for posting — either fill it with a found
parent term, or explicitly flag in "Additional notes" that no good parent
was found and the curator needs to pick one.

## Step 3 — Clean the preferred label

The stub quotes the raw `proposed_cl_term` verbatim under "RAW proposed_cl_term
(needs cleanup)" because some proposed term names (many carried over from the
old spreadsheet) embed commentary, e.g.
`"dura fibroblast (new; CL:1000298 is mesothelial, not fibroblast)"` or
`"split into L (CL:0003048) + M (CL:0003049), or map to parent cone
photoreceptor cell"`. Extract the actual candidate label and write it as the
**Preferred term label**, following CL's editing guidelines ("Naming
terms"):
- A singular noun, lowercase except proper nouns or standard capitals
  (e.g. "B" in "Peyer's patch B cell").
- Only letters, digits, spaces, `-`, `/` and `'`.
- Clear on its own: people meet terms out of context, so prefer
  "peripheral nervous system neuron" over "peripheral neuron".
- Include anatomical/species context only when it distinguishes the term.
- No atlas-specific jargon, cluster IDs, or abbreviations.

## Step 4 — Search for real supporting literature (ASTA)

Do this *before* writing the definition — don't fall back to "no literature
available" without actually searching. Requires the `Asta_semanticscholar`
MCP server (`.mcp.json`, needs `ASTA_API_KEY` set and the server enabled via
`enabledMcpjsonServers` in `.claude/settings.local.json`).

1. Search by the candidate preferred label plus its key marker genes and
   tissue/organ context, e.g.:
   ```
   mcp__Asta_semanticscholar__search_papers_by_relevance(
       keyword="mid crypt colonocyte AQP8 LEFTY1 colon epithelium",
       fields="title,authors,year,venue,publicationDate,url,isOpenAccess,abstract",
       limit=10
   )
   ```
   Read the abstracts — only keep hits that actually support the specific
   claim you're about to make (marker-to-cell-type, or the maturation/
   positional claim), not just topically related papers.
2. Also search for the atlas's own source publication (e.g. "Human Gut Cell
   Atlas" + the project name from the row) as a baseline fallback reference
   — useful when no marker-specific paper turns up. CL's own `@ai4c-agent`
   reviewer uses exactly this pattern (citing the atlas paper itself) when a
   more specific citation isn't available, so it's an accepted minimum bar,
   not a cop-out.
3. Resolve every paper you intend to cite to a PMID/DOI via:
   ```
   mcp__Asta_semanticscholar__get_paper_batch(
       ids=["PMID:xxx", ...] or ["DOI:xxx", ...],
       fields="title,externalIds"
   )
   ```
4. **Required outcome — one of these two, never silently skipped:**
   - At least one genuine, resolved PMID/DOI citing a real search result, or
   - An explicit note in "Additional notes" that an ASTA search was run
     (quote the keyword used) and found nothing more specific than the atlas
     paper — this is a legitimate outcome, but it must be stated, not implied
     by omission.

**Never invent a PMID or DOI that didn't come from an actual ASTA result.**

### Step 4b — Establish the basis for every location and lineage claim

The definition's differentia (Step 5) rest on claims about *where* the cell
sits (e.g. "mid-crypt", "crypt top", "villus tip", "submucosa") and *where it
sits in its lineage* (e.g. "progenitor of", "differentiates into",
"intermediate between X and Y"). Atlas labels often encode these claims in
the cluster name alone. Before writing them into a definition, work out what
each one actually rests on.

1. List each location and lineage claim the label, `proposed_cl_term`,
   `rationale`, `evidence` or `notes` implies.
2. For each, search ASTA for **direct** evidence — combine the claim's markers
   with the method and the compartment, e.g.:
   ```
   keyword="spatial transcriptomics human colon crypt axis colonocyte AQP8 CA1"
   keyword="smFISH crypt villus zonation enterocyte APOA4 human small intestine"
   keyword="lineage tracing human colon crypt progenitor"
   ```
   Kinds of evidence, strongest first:
   | Rank | Evidence type | Examples |
   |---|---|---|
   | 1 | Spatial transcriptomics placing the population or its markers in the compartment | Visium, Xenium, MERFISH, CosMx, Slide-seq |
   | 1 | In situ marker mapping | smFISH/RNAscope, ISH, IHC/IF along the crypt–villus (or crypt) axis |
   | 1 | Lineage tracing (for lineage claims) | genetic lineage tracing (mouse), somatic/mtDNA mutation tracing (human), organoid differentiation |
   | 2 | Zonation by physical separation | laser-capture microdissection, sequential epithelial fractionation, bulk zonation atlases |
   | 3 | Computational inference | pseudotime, RNA velocity, trajectory analysis, label transfer, cluster adjacency |
   | 4 | Annotation only | the cluster name or the atlas authors' label, with no method behind it |
3. Read the abstract (and the atlas paper's methods/figures where available)
   to decide which rank each hit actually provides. A paper that only uses a
   marker as a *label* for a compartment is rank 4 for this purpose, not 1.
4. Note the **species** of each piece of evidence. Mouse zonation or lineage
   tracing is acceptable support for a human term only if stated as such.
   For the reproductive atlas, the Atlas-reporter digest's Organ_part shares
   and source-atlas matches are rank 4 by themselves; a source atlas's own
   spatial work (read in that paper) can raise a claim to rank 1.
5. Record the outcome per claim — claim, best evidence rank, method, species,
   reference — for the "Additional notes" block (Step 6). If the best you can
   find is rank 3–4, say so; that is a legitimate result, not a failure.

## Step 5 — Write the definition (80-120 words, single paragraph)

Follow CL's textual definitions SOP and editing guidelines (linked
above): genus, then differentia, then gloss. Two of their rules shape
everything below: avoid gene expression as the main differentia unless the
type is named for its markers, and never put doubt or the reasons for
believing a claim in the definition (those go in "Additional notes", which
becomes the term's comment). Written in this order:

1. **Genus** — open with the parent class (the resolved parent from Step 2),
   never the term being defined: "A [parent class] that …".
2. **Basic differentia — location, then lineage.** In the same opening
   sentence(s), state where the cell is found (organ → compartment, e.g.
   "located in the middle region of the colonic crypt") and its relationship
   to neighbouring lineage stages (e.g. "that arises from … and gives rise
   to …", or "intermediate between … and …").
   - Use the Step 4b outcome to set the wording. Rank 1–2 evidence → state it
     plainly with its citation. Rank 3 → CL's guidelines don't allow
     hedging in a definition, so leave it out of the definition and record
     it in "Additional notes" with its citation and how it was inferred
     (e.g. "predicted by trajectory analysis"). Rank 4 only → also leave it
     out and record it in "Additional notes" as the atlas annotation's
     claim.
3. **Then markers.** Only after genus and differentia, give the defining
   marker genes ("This cell type is characterised by expression of …"),
   specifying species. Mention markers only if they are defining.
4. Function or morphology last, and only if a cited source supports it.

Applies throughout:
- Ground every claim in the row's `evidence`/`notes`/`markers`/`rationale`
  fields *and* what Steps 4–4b found. Cite inline using CL's convention —
  `PMID:XXXXXX` or `doi:...`, preferring the PMID when a paper has both —
  for any claim a resolved paper actually
  supports; cite marker genes and `CAP project {project_id}` as provenance
  for claims only CAP's own rationale supports.
- 80-120 words.

Skeleton:
```
A [genus] that is located in [compartment of organ] [and lineage relationship].
[Optional second differentia sentence.] This cell type is characterised by
expression of [MARKER1], [MARKER2] and [MARKER3] in [species]. [Optional
function/morphology.] (PMID:…; doi:…)
```

## Step 6 — Synonyms, anatomy, and key references

Fill synonyms from `label`/`notes` if implied, and look up the anatomical
structure (UBERON) via OLS4 if the atlas/notes name one. If nothing is
available, write `[not available]` explicitly rather than guessing.

Fill in the **Key references** section (one entry per citation used in the
Definition or notes): `{citation} — {PMID or DOI} — evidence: {method}
({species}) — supports: {the specific claim it backs}`, where `{method}` is
the Step 4b evidence type (e.g. `Xenium spatial transcriptomics`, `RNAscope`,
`pseudotime`, `atlas annotation`). If Step 4 found nothing beyond the atlas
paper, that paper still goes here — this section should never be empty.

Add an **evidence basis** block to "Additional notes or concerns", one line
per location/lineage claim from Step 4b, so CL reviewers can see what each
differentia rests on:
```
Evidence basis for location/lineage claims:
- "{claim}" — {direct (rank 1–2) | inferred (rank 3) | annotation only (rank 4)}: {method}, {species} ({PMID/DOI or "atlas label only"})
```

## Step 7 — Overwrite and stop

Overwrite the same stub file in place with your filled-in version. Then
print the review summary and stop. This repo never posts to GitHub — do
**not** run `gh issue create`, `gh pr create`, `gh api` writes or any other
command that creates or edits anything on GitHub:

```
NTR draft ready: reports/{atlas_slug}/cl_term_requests/{ROW_ID}_ntr.md

Review the draft, then print paste-ready text:
  just preview-ntr reports/{atlas_slug}/cl_term_requests/{ROW_ID}_ntr.md
Post it by hand at https://github.com/obophenotype/cell-ontology/issues/new
(label: "new term request"), then tell me the issue URL.
```

## Step 8 — Record the CL issue and PR links

When the curator gives the issue URL (and a PR URL, if one exists yet —
the ai4c-agent bot usually opens one titled "... fixes #N"), record them:

```
just mark-ntr-filed {ROW_ID} https://github.com/obophenotype/cell-ontology/issues/N --who "<curator name>"
just mark-ntr-filed {ROW_ID} https://github.com/obophenotype/cell-ontology/issues/N https://github.com/obophenotype/cell-ontology/pull/M --who "<curator name>"
```

This records a `file_ntr` decision (who, when, the issue) and stores the
issue and, if given, the PR on the work item's `new_term_request`. Re-run it with the PR URL once a PR appears. Only record URLs
the curator gives or that a read-only lookup confirms; never guess an issue
or PR number. `just sync-tickets` (read-only) later refreshes
the issue's state and fills `closing_pr` from PRs GitHub links to the
issue; it keeps a hand-recorded PR when GitHub reports none.

## Quality rules

1. Definition follows CL's guides (linked at the top) exactly — genus
   (parent class) first, then location and lineage differentia, then
   markers; never self-naming; no doubt or hedging; 80-120 words.
2. Every location and lineage claim in the definition has a recorded
   evidence basis (Step 4b). A claim backed only by the cluster name never
   appears in the definition as fact.
3. Every fact is grounded in the row's own `evidence`/`notes` and/or a real
   ASTA search result. If something needed is missing, say so in the draft
   rather than inventing it.
4. **An ASTA literature search is mandatory, not optional** (Step 4) — a
   definition with zero citations and no documented search attempt is an
   incomplete draft, not a finished one. This was the single biggest gap in
   earlier drafts: CL's own reviewer agent consistently found real
   supporting papers that were never searched for.
5. A missing axiom/synonym/anatomy entry is fine; a wrong one is harmful. A
   fabricated PMID/DOI is never acceptable under any circumstance.
6. The markdown file is the deliverable — no JSON intermediate.
