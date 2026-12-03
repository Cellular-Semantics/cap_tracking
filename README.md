# cap_tracking

Improves the Cell Ontology (CL) annotation of Human Cell Atlas datasets on CAP
(the Cell Annotation Platform, [celltype.info](https://celltype.info)). It
covers three linked activities:

1. **Analyse CL annotations in CAP datasets to find improvements.**
   The aim is to find the low-hanging fruit first, using simple, cheap checks,
   and to spend effort on detailed investigation only where it is needed.
   Each finding moves up a ladder of investigation, and stops as soon as the
   evidence is enough to act on:

   | Step | Question | What it uses | Typical result |
   |---|---|---|---|
   | **1. Triage** | Across a whole project or consortium: what looks wrong, and how much does it matter? | CAP's OLS report, CAS JSON export and community feedback; ontology hierarchy. No expression data. | A prioritised list of candidate findings, each with a class and a planned path |
   | **2. Mapping check** | Assuming the annotation is right, is this the best CL term? | Ontology search and graph queries only | Stale or over-general mapping on a sound label → CAP edit. Stop here. |
   | **3. Annotation check** | Is the label what it says it is? | Dataset context (tissue, stage, donor), differential expression against sibling labels, per-gene detection rates | Label confirmed, marker defects found, or misannotation |
   | **4. Literature check** | Can every claim that will leave this repo be cited? | Literature search, the atlas paper and its references, full-text quotes | Evidence ready for a new-term request or a disputed correction |

   Most mapping fixes should finish at step 2. New-term requests go through
   all four steps, because CL needs discriminating markers and citations.
   Suspected misannotations start at step 3, since a mapping can't be better
   than the annotation under it.

   Each investigated row gets an evidence file,
   `reports/{atlas}/evidence/{row_id}.md`, with one section per step
   (see [`docs/evidence_dossiers.md`](docs/evidence_dossiers.md)). New to
   the repo? [`docs/process_walkthrough.md`](docs/process_walkthrough.md)
   follows four real rows through every step. Step 2 is
   the `mapping-check` skill and step 1 the `triage` skill; steps 3 and 4 are
   still to be built. See
   [`docs/reconciliation_plan.md`](docs/reconciliation_plan.md).

2. **Post suggested improvements to CL mappings on CAP.** CAP has no API for
   this, so the repo drafts an edit checklist and a curator makes the change by
   hand, then records it.

3. **Add new terms to CL.** The repo drafts New Term Requests for
   [obophenotype/cell-ontology](https://github.com/obophenotype/cell-ontology),
   grounded in the evidence gathered above. A curator posts them by hand and
   the tracker follows the issue and its PR to completion.

`data/findings_tracker.xlsx` is still the tracker everyone uses today. A
typed, schema-validated replacement (`data/findings/*.yaml` +
`data/decisions.jsonl`) is being built alongside it — see
[`docs/findings_and_decisions.md`](docs/findings_and_decisions.md) for the
design, and `just import-findings` / `just findings ROW_ID` to try it. It
doesn't change how the xlsx is used yet. A read-only web dashboard over this
new store — a live work queue plus a progress view — is a prototype in
[`dashboard/`](dashboard/README.md); see that file to launch it.

## Setup

Needs [`uv`](https://docs.astral.sh/uv/), `git` and Claude Code.

1. **Install the project's Claude Code plugins** with
   [cs-plugin](https://github.com/ubyndr/cs-plugin). It installs the plugins
   pinned in `plugins.toml` at project scope, so other projects on your machine
   are not affected. cs-plugin is a dev dependency of this repo, so there is
   nothing to install first:

   ```sh
   uv run cs-plugin sync
   ```

   Then restart Claude Code in the project. Run `uv run cs-plugin sync` again after
   pulling a change to `plugins.toml`, and after moving or renaming your
   checkout (project-scope installs are tied to the path).

2. **Turn on the MCP servers** declared in `.mcp.json` (OLS4 for ontology
   lookups, ASTA for literature), and set the ASTA key, in
   `.claude/settings.local.json` (gitignored):

   ```json
   {
     "enabledMcpjsonServers": ["ols4", "Asta_semanticscholar"],
     "env": { "ASTA_API_KEY": "..." }
   }
   ```

   See [Literature search (ASTA)](#literature-search-asta) for getting a key.

3. **If you'll change code, schemas or checks**, run `just install-hooks` once
   and read [docs/development.md](docs/development.md).

## The tracker

Each finding needs exactly one of:
- a **manual edit on the CAP website** (no API exists for this — tracked by
  hand), or
- a **New Term Request (NTR) issue** filed against
  [obophenotype/cell-ontology](https://github.com/obophenotype/cell-ontology), or
- **both**, or
- **no action** (already correct, or blocked pending a decision).

`data/findings_tracker.xlsx` is the single source of truth — the CLI reads
and writes it directly (via `src/cap_tracking/xlsx_store.py`), rebuilding its
formatting (table, frozen header, color-coded rows) on every save. Everything
else in this repo is tooling around it: a CLI for the mechanical parts
(drafting, previewing, status), and Claude Code skills for the judgment-call
parts (writing a CL-style definition, cleaning up a proposed label).

`data/findings.tsv` is the raw upstream export each finding originates from.
There's no automated ingestion from it into the tracker yet — new tsv rows
need to be added to `findings_tracker.xlsx` by hand (or ask Claude to do it)
before the rest of the pipeline can act on them.

**Note:** `data/findings.tsv` and `data/findings_tracker.xlsx` are tracked in
git — they're the two files this repo actually needs. `data/archive/` holds
older local artifacts (`hca_ontology_findings.md`, `2026_01_09_ols_report.csv`,
and a retired CSV version of the tracker) that are gitignored and no longer
read by any CLI command or skill.

## Quickstart

```sh
uv run python -m cap_tracking status      # or: just status
```

Prints every row in exactly one bucket — DONE, OUTSTANDING, NO ACTION
(skip), or NEEDS DECISION (blocked) — so nothing silently falls through the
cracks.

[`just`](https://github.com/casey/just) is optional — it's only a thin
wrapper. Every `just X` recipe below is one line of
`uv run python -m cap_tracking X`; if you don't have `just` installed, call
the `uv run` form directly.

## The spreadsheet

21 original columns, plus one added by this repo:

- **`row_id`** — stable per-row id, `{seq}_{atlas-slug}_{label-slug}` (e.g.
  `001_trabecular-meshwork_beama`). Assigned once by `assign-ids` and never
  reassigned, so generated filenames under `reports/` never go stale. Run
  `just assign-ids` any time new rows are appended — it only fills blank
  `row_id` cells.
- **`action_route`** — one of `cap_comment`, `github_issue`, `both`, `skip`,
  `blocked`. Drives everything else.
- **`github_issue_status`** — `""` → `not_started` → `drafted` → `filed`
  (only meaningful for `github_issue`/`both` rows).
- **`comment_status`** — `""` → `not_started` → `drafted` → `done` (only
  meaningful for `cap_comment`/`both` rows).
- **`github_ticket`** — the CL issue URL, recorded with `just mark-ntr-filed`
  after the curator posts the NTR by hand.
- **`github_issue_state`** / **`closing_pr`** — GitHub's own issue state
  (`open`/`closed`) and the CL PR for the issue. `closing_pr` can be recorded
  with `mark-ntr-filed`; `just sync-tickets` (read-only — never posts
  anything) refreshes the state and fills `closing_pr` from PRs GitHub links
  to the issue, keeping a hand-recorded PR when GitHub reports none.

`dataset_ids`, `n_cells`, and `label` are always treated as opaque display
strings — several rows have irregular delimiters or describe a group of
underlying CAP labels (e.g. `"11 fibroblast labels (...)"`) — never parse or
split them.

`feedback_filed` / `feedback_scope` are read-only historical context from a
separate, pre-existing feedback channel. They're surfaced in `status` output
but never drive the `comment_status`/`github_issue_status` lifecycle.

## Workflows

### GitHub NTR issues (`github_issue` / `both` rows)

```sh
just gen-ntr ROW_ID        # draft a stub under reports/{atlas}/cl_term_requests/
# → fill in the draft (see the draft-github-issue skill below) →
just preview-ntr PATH      # prints paste-ready title/body, no network call
# → post it by hand at https://github.com/obophenotype/cell-ontology/issues/new
#   (label: "new term request") →
just mark-ntr-filed ROW_ID ISSUE_URL [PR_URL]
                           # github_ticket, github_issue_status=filed, closing_pr
```

This repo never posts to GitHub; there is no command that creates issues or
PRs. Re-run `mark-ntr-filed` with the PR URL once a CL PR appears (the
ai4c-agent bot usually opens one titled "... fixes #N").

`preview-ntr` runs the draft body through
`ntr_preview.unwrap_paragraphs()` first — GitHub renders a bare `\n` inside an
issue as a literal `<br>`, so a paragraph hard-wrapped across multiple lines
in the source `.md` (for editor readability) would otherwise render as a
choppy forced-line-break column instead of flowing text. This reflows prose
back into one line per paragraph while leaving bold field labels, bullet
lists, and the closing `---` rule on their own lines. What you see in
`preview-ntr`'s terminal output is exactly what to paste into the issue.

### CAP website edits (`cap_comment` / `both` rows)

```sh
just gen-cap-note ROW_ID   # draft a checklist under reports/{atlas}/cap_edit_notes/
# → edit CAP by hand →
just mark-cap-done ROW_ID  # comment_status -> done
```

### Triage (analysis, step 1)

```sh
just triage-labels <CAP dataset URL> ...   # label table with cheap signals
```

Writes `reports/triage/raw/<date>_<ids>.labels.tsv` (gitignored). CAP's CAS
JSON is cached under `reports/triage/raw/cas/`; a re-run uses the cache and
prints its date, and `--refresh` downloads it again. The
`triage` skill judges it into `reports/triage/<date>_<atlas>.candidates.tsv`.
Neither writes the tracker.

### Evidence files (analysis)

```sh
just gen-evidence ROW_ID   # start reports/{atlas}/evidence/{ROW_ID}.md from the row
just evidence [ROW_ID]     # latest verdict and next step (all rows, or one in full)
just evidence --check      # validate the verdict blocks
```

Neither command writes the tracker.

### Everything else

```sh
just status                # full audit, all rows accounted for
just status-outstanding    # only what's still actionable
just sync-tickets [ROW_ID] # check filed issues' real GitHub state + closing PR
```

## Claude Code skills (`.claude/skills/`)

- **`process-findings`** — run first each session: assigns ids, validates the
  CSV, shows current status.
- **`draft-github-issue`** — turns a `gen-ntr` stub into a posting-ready NTR
  (resolves the parent term, cleans the label, searches ASTA/Semantic
  Scholar for real supporting literature, writes an 80–120 word definition
  citing it). Never posts — the curator posts by hand, then the skill
  records the issue and PR links with `mark-ntr-filed`.
- **`draft-cap-comment`** — polishes a `gen-cap-note` checklist. Never marks
  it done itself — only the curator can confirm the CAP edit actually
  happened.
- **`triage`** — step 1 of the analysis ladder: sweeps every label in an
  atlas using CAP's export, one batched CL name search and CAP feedback, and
  writes a prioritised candidates file to `reports/triage/`. Also spots
  tracked new-term requests that CL has since added. Never touches the tracker.
- **`mapping-check`** — step 2 of the analysis ladder: is the row mapped to
  the best CL term, taking the annotation at face value? Ontology queries
  only, via `onto-mapping` (plus OLS4 semantic search if loaded). Writes to
  the row's evidence file; never touches the tracker.
- **`cap-current-dataset`** — run before pulling any data from a CAP link:
  checks it points at the current published version, since CAP republishes
  atlases under new ids and old links keep working silently.

**Always post from `preview-ntr`'s output, not the raw `.md`.** Posting is a
one-way action against a public, third-party repo, and only the curator does it.

## Plugins (`cs-plugin`)

The CAP and atlas skills aren't in this repo. They come from plugins in
[Cellular-Semantics/cap_skills](https://github.com/Cellular-Semantics/cap_skills)
and [Cellular-Semantics/atlas-skills](https://github.com/Cellular-Semantics/atlas-skills),
each pinned to a release so everyone working in this repo gets the same
versions:

| Plugin | Skills | Used for |
|---|---|---|
| `cap-tools` | `cap-datasets`, `cap-degs`, `cap-feedback`, `cap-gene-expression` | Pulling data from CAP |
| `remote-h5ad-obs` | `remote-h5ad-obs` | Reading the per-cell `obs` table from a remote `.h5ad` |
| `onto-mapping` | `map-to-ontology` | Finding the right ontology term for a cell type |
| `paper-access` | paper retrieval, supplements | Getting full-text papers as evidence |

All of them are managed by [cs-plugin](https://github.com/ubyndr/cs-plugin):

- **`plugins.toml`**: the list of plugins and their pinned versions. The only
  file you edit.
- **`.claude/cs-plugin/`**: a local plugin marketplace (`cap-tracking-plugins`)
  generated from `plugins.toml`. Don't edit it by hand. It points each plugin
  at its release tag and adds `cap-tracking-set`, a bundle with no skills of
  its own that installs every pinned plugin.
- **`.claude/settings.json`**: registers that marketplace with Claude Code
  and enables the plugins for this project. Don't add plugins here by hand,
  or from `/plugin`: they would be unpinned and shared across projects.

Run these with `uv run` (or `just cs-plugin ...`):

```sh
cs-plugin list -l                  # what is available, with descriptions
cs-plugin outdated                 # pins with a newer release
cs-plugin add / remove / upgrade   # change a pin; regenerates .claude/cs-plugin/
cs-plugin generate                 # regenerate after editing plugins.toml by hand
cs-plugin sync                     # install what plugins.toml pins
```

After any change, run `uv run cs-plugin sync`, restart Claude Code, and commit
`plugins.toml` and `.claude/`.

Raw outputs from the CAP skills (DE tables, expression cross-tabs, feedback
dumps) go under `reports/{atlas}/raw/{row_id}/`, which is gitignored — kept
locally as the record behind a finding, not committed.

## Literature search (ASTA)

The `draft-github-issue` skill searches Ai2's Asta (Semantic Scholar) API for
real supporting literature before writing a definition — mirroring the
sibling `evidencell` repo's integration exactly. Setup:

1. Request an `ASTA_API_KEY` from the Allen Institute.
2. Add it to `.claude/settings.local.json` (gitignored), as in
   [Setup](#setup) step 2.
3. `.mcp.json` (already in this repo) declares the server; the
   `enabledMcpjsonServers` entry is what actually turns it on for the
   session — without it the `mcp__Asta_semanticscholar__*` tools won't exist.

This exists because early NTR drafts shipped with zero supporting citations
— CL's own review agent (`@ai4c-agent`) consistently found real papers that
were never searched for. Every definition should now either cite a real,
resolved PMID/DOI or explicitly document that a search was run and found
nothing more specific than the atlas's own source publication.

## Running Claude Code in a sandbox (`sbx`)

`sbx` is the Docker Sandboxes CLI. It runs Claude Code inside an isolated
sandbox VM instead of directly on your machine, so an agent working in this
repo can't reach your files, credentials or network beyond what you allow.
All `sbx` commands are run **on the host**, not inside the sandbox. Things
that behave differently from a normal terminal:

- **Your repo is mounted, not copied** (the default "direct" mode). Edits,
  commits and branches made in the sandbox appear in your host checkout
  immediately — you can push from the host if the sandbox can't.
- **Outbound network is firewalled.** A blocked request returns HTTP 403 with
  the reason. Domains this repo needs: `celltype.info` (CAP skills),
  `github.com` (plugins, `gh`), `asta-tools.allen.ai` (ASTA) and
  `www.ebi.ac.uk` (OLS, for CL term lookups).
  ```sh
  sbx policy approval ls                                     # pending approvals
  sbx policy approval respond <approval-id> --option <id>    # approve one
  sbx policy allow network <domain>                          # allow a domain outright
  sbx policy log                                             # recent blocks and why
  ```
- **GitHub credentials are injected by the sandbox's proxy**, not stored in
  the sandbox. `gh auth status` says "not logged in" — that's expected. Until
  a token is set, `git push` fails with
  `could not read Username for 'https://github.com'`:
  ```sh
  sbx secret set github --sandbox <sandbox-name> -t "$(gh auth token)"
  ```
  `<sandbox-name>` is `$SANDBOX_NAME` inside the sandbox (type
  `! echo $SANDBOX_NAME` in Claude Code). Use a fine-grained token scoped to
  this repo only; it can't write to `obophenotype/cell-ontology`, and
  `sync-tickets` only needs it to read public issues.
- **Tools installed in the sandbox** persist via `/etc/sandbox-persistent.sh`;
  `uvx` isn't installed by default there, but `uv tool run` is equivalent.

## Where this pattern comes from

The NTR preview (`src/cap_tracking/ntr_preview.py`) is adapted from the
sibling repo `evidencell`'s `cl_post.py` + `cl-term-request.md` workflow,
which targets the same `obophenotype/cell-ontology` repo. The deliberate
difference: this repo keeps only the preview stage and never posts; the
curator posts by hand and records the links with `mark-ntr-filed`.

## Layout

```
data/findings.tsv                # raw upstream export (no tooling reads this yet)
data/findings_tracker.xlsx       # source of truth (tracked in git)
dashboard/                       # Streamlit work-queue/progress dashboard prototype (see dashboard/README.md)
src/cap_tracking/                # CLI + renderers (see cli.py for commands)
  xlsx_store.py                    # load/save the tracker workbook in place
  xlsx_export.py                   # the formatted-workbook renderer xlsx_store writes through
  ntr_preview.py                   # drafts -> paste-ready issue text, paragraph reflow
  gh_sync.py                       # read-only: real issue state + closing PR, via gh api graphql
  evidence.py                      # evidence dossiers: header from a row, verdict-block parser
  triage.py                        # triage: CAS JSON -> label table, CL name search, signals
  schemas/evidence_verdict.yaml    # LinkML schema for dossier verdict blocks
tests/                           # pytest; run in CI (.github/workflows/test.yml)
reports/{atlas}/
  cl_term_requests/{row_id}_ntr.md       # generated NTR drafts
  cap_edit_notes/{row_id}_cap_note.md    # generated CAP edit checklists
  evidence/{row_id}.md                   # evidence dossier, one section per step
reports/triage/
  {date}_{atlas}.candidates.tsv          # triage results, judged (committed)
  raw/                                   # label tables and CAS JSON cache (gitignored)
  raw/{row_id}/                          # raw CAP skill outputs (gitignored)
.claude/skills/                  # the repo's own skills (above)
.claude/settings.json            # project plugin marketplaces + enabled plugins
.claude/cs-plugin/               # generated by cs-plugin from plugins.toml (don't edit)
plugins.toml                     # pinned plugin versions
.mcp.json                        # MCP servers: OLS4, ASTA
docs/                            # plans and design notes
justfile                         # thin wrapper over `uv run python -m cap_tracking ...`
```
