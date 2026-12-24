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

The tracker is a set of small, schema-checked records under `data/`: one
**work item** per piece of work, one **population** per CAP label (with
CAP's own facts, per dataset), the **atlases**, and an append-only
**decisions** log. They replaced the old spreadsheet on 2026-12-03 (a
retired copy is in `data/archive/`, read by nothing). A read-only web
dashboard over them, a live work queue plus a progress view, is in
[`dashboard/`](dashboard/README.md). How it all fits together, and how to
change it, is in [`docs/development.md`](docs/development.md).

## For curators

The day-to-day workflow, in short:

> **Pull → health check → triage → accept → mapping check → draft → do it by
> hand on CAP or GitHub → record it.** A daily sync keeps everything
> current, and the dashboard shows what's next.

You mostly ask Claude in plain words ("triage the kidney atlas", "accept
T009", "draft the CAP comment for 118"); it runs the right command. The
step-by-step version, including how to read the dashboard, is the
[curator guide](docs/curator_guide.md). The dashboard shows the same guide
in its "Curator guide" panel.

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

Each **work item** is one piece of work on one population of CAP labels:
- a **mapping fix**: a manual edit on the CAP website (no API exists for
  this, so a curator does it by hand), or
- a **new term**: a New Term Request (NTR) issue filed against
  [obophenotype/cell-ontology](https://github.com/obophenotype/cell-ontology), or
- a **CL change**: an issue asking CL to change existing terms (a
  definition, a name, or where terms sit in the hierarchy).

One population can have several work items (e.g. a CAP edit now and a new
term later). The records:

```
data/work_items/<id>.yaml    what we're doing: kind, problem, proposed term, what was filed
data/populations/<id>.yaml   what CAP says about the cells: per label and dataset, refreshed by sync-cap
data/atlases/<id>.yaml       each atlas and its CAP versions
data/decisions.jsonl         who decided what, when and why (append-only)
reports/{atlas}/evidence/    the evidence dossier for each work item
```

New work items come from triage (`just accept`). Everything else changes
only through the CLI, so every change is checked and every decision is
recorded with a name and a reason. Everything else in this repo is tooling
around these records: a CLI for the mechanical parts (drafting, previewing,
syncing, status) and Claude Code skills for the judgment-call parts.

## Quickstart

```sh
uv run python -m cap_tracking status      # or: just status
```

Prints every work item in exactly one bucket — DONE, OUTSTANDING, NO ACTION
(skip), NEEDS DECISION (blocked), or WAITING FOR A CL RELEASE
(awaiting_release) — so nothing silently falls through the cracks.

[`just`](https://github.com/casey/just) is optional — it's only a thin
wrapper. Every `just X` recipe below is one line of
`uv run python -m cap_tracking X`; if you don't have `just` installed, call
the `uv run` form directly.

## Work item ids and routes

- **Work item id**: `{number}_{atlas}_{label}`, e.g. `039_retina_db5`. Given
  once (by `accept`, or by the 2026-12-03 migration) and never reused, so
  drafts and dossiers named after it never go stale. A work item that
  carries on an old tracker row under a new id lists it in `continues`;
  that row's decisions and dossier still apply.
- **Numbers by person**: `accept` numbers new work items from the
  accepting person's own range, so two people accepting on separate copies
  of the repo can't pick the same number. Courtney 200–499, Maria 500–799
  (set in `schemas/decision.yaml`, TeamMember `id_numbers`). Numbers below
  200 were handed out before, in one shared sequence. A decision accepting
  a number outside its accepter's range fails the checks.
- **Route**: `cap_comment` for a mapping fix, `github_issue` for a new term
  or a CL change, unless a decision sets `blocked`, `awaiting_release`
  (waiting for a CL term to be released) or `skip`.
- **Status** (CAP edit or NTR) is worked out, never typed: drafted once a
  draft exists, done or filed once a decision records it, merged once
  GitHub says the issue is closed.

## Workflows

### GitHub NTR issues (`github_issue` / `both` rows)

```sh
just gen-ntr ROW_ID        # draft a stub under reports/{atlas}/cl_term_requests/
# → fill in the draft (see the draft-github-issue skill below) →
just preview-ntr PATH      # prints paste-ready title/body, no network call
# → post it by hand at https://github.com/obophenotype/cell-ontology/issues/new
#   (label: "new term request") →
just mark-ntr-filed ROW_ID ISSUE_URL [PR_URL] --who NAME
                           # records a file_ntr decision; issue + PR on the work item
```

A CL change issue, filed by hand, is recorded the same way but as its own
work item, on the population that needed it:

```sh
just add-cl-change WORK_ITEM_ID ISSUE_URL [PR_URL] --who NAME --reason "..."
```

When a label already tracked as a mapping fix turns out to need a new CL
term as well, add a new-term work item on the same population (`accept`
refuses a label that is already tracked). It gets the id
`WORK_ITEM_ID-new-term` (or `WORK_ITEM_ID-SUFFIX` with `--suffix`) and an
`add_finding` decision. An id used before, such as a retired item's, is
refused, so its old decisions can't attach to the new item:

```sh
just add-new-term WORK_ITEM_ID --who NAME --reason "..." [--assign NAME] [--suffix SUFFIX]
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
just mark-cap-done ROW_ID --who NAME   # records a mark_cap_done decision
```

### Triage (analysis, step 1)

```sh
just triage-labels <CAP dataset URL> ...   # label table with cheap signals
```

Writes `reports/triage/raw/<date>_<ids>.labels.tsv` (gitignored). CAP's CAS
JSON is cached under `reports/triage/raw/cas/`; a re-run uses the cache and
prints its date, and `--refresh` downloads it again. The
`triage` skill judges it into `reports/triage/<date>_<atlas>.candidates.tsv`.
Neither writes the tracker. A curator then accepts the candidates worth
working on:

```sh
just accept reports/triage/<date>_<atlas>.candidates.tsv T009 T011 --who NAME   # dry run
just accept reports/triage/<date>_<atlas>.candidates.tsv T009 --yes --who NAME --reason "..."
```

`--who` is needed for the dry run too: new work items are numbered from that
person's own range (see "Work item ids and routes").

Each becomes a population and a work item, with CAP's facts pulled live.

When an existing work item is wrong in a way only new ones can fix (for
example, one item for two CAP labels, with no CAP ids), accept the
candidates for the real labels in its place:

```sh
just accept reports/triage/<date>_<atlas>.candidates.tsv T011 T012 --replaces OLD_ID --yes --who NAME --reason "..."
```

The new work items continue the old one (`continues`), so its decisions,
assignment and dossier carry over. The old work item is removed, with its
population if nothing else uses it, and a `retire` decision is recorded. If
any candidate is refused, nothing is written.

When a work item needs no further action and nothing replaces it (for
example, a new-term item folded into another request), retire it on its own:

```sh
just retire WORK_ITEM_ID --who NAME --reason "..."
```

Its record (and its population, if nothing else uses it) is removed and a
`retire` decision is recorded. Its earlier decisions and dossier stay.

### Coverage sweep (how many HCA cell sets have an exact CL term)

```sh
just coverage-sweep                     # every HCA atlas on CAP; --new-atlas PROJECT=ID names a new one
just coverage-judge reports/coverage/raw/<date>_to_judge.tsv --who Claude
```

The sweep writes `data/coverage/<atlas>.yaml` (every cell set and its
judgement) and `data/coverage_snapshots/<date>.yaml` (the counts), which the
dashboard's Progress tab shows. The `coverage-judge` skill fills in the
to-judge list. See the curator guide.

### Evidence files (analysis)

```sh
just gen-evidence ROW_ID   # start reports/{atlas}/evidence/{ROW_ID}.md from the work item
just evidence [ROW_ID]     # latest verdict and next step (all rows, or one in full)
just evidence --check      # validate the verdict blocks
```

Neither command writes the tracker.

### Everything else

```sh
just status                # full audit, every work item accounted for
just check                 # format + fact checks (CL ids in OLS4) on every record
just sync-cap              # refresh populations from CAP; propose decisions
just status-outstanding    # only what's still actionable
just sync-tickets [ROW_ID] # refresh filed issues' real GitHub state + closing PR
```

## Hooks and checks

A **hook** is a small script that runs by itself at a set moment, so a
mistake is caught when it's made, not weeks later. They exist mainly to
stop invented or out-of-date facts (a CL term id from memory, a wrong term
name, a broken record) from reaching the tracker. All of them run the same
checks (`src/cap_tracking/checks.py`), so a pass in one place means a pass
in the next.

| When | What runs | What it checks | If it fails |
|---|---|---|---|
| Claude edits or writes a file | Claude Code hook, `.claude/hooks/check_written_file.py` (set in `.claude/settings.json`) | The file just written: its format against the schema, and its facts (below) | Claude is blocked and told what to fix |
| Anyone commits | Git pre-commit hook, `.githooks/pre-commit` | Generated files are up to date with the schemas; staged files' format and facts; `decisions.jsonl` was only added to | The commit stops, with the reason |
| A pull request is opened | CI, `.github/workflows/test.yml` | Every test; every record's format; the facts in files the PR changed; decisions only added to | The PR shows a failed check and notes on the files |
| Every Monday | `.github/workflows/cl-scan.yml` | Every CL term in the repo against the newest CL release | Nothing fails: it reports renamed or obsolete terms |

**The fact checks** look up every `CL:nnnnnnn` in OLS4, which carries the
newest CL release:
- a term we propose must exist, must not be obsolete, and must be written
  with its current name;
- any CL id in a dossier or draft must exist;
- a term copied from CAP that CL has since renamed or made obsolete is
  only a warning, since that can be the problem being recorded;
- a term not yet in a CL release is looked up in CL's development version
  on GitHub instead; if it's there, that's a warning, not a block;
- a dossier verdict's `data:` path must exist (raw outputs, which git never
  keeps, only get a warning).

If OLS4 can't be reached, the checks warn and carry on rather than block
work. Answers are cached for 7 days.

**Turning the commit hook on.** Git hooks don't travel with a clone, so run
this once per clone:

```sh
just install-hooks
```

The Claude Code hook needs nothing: it's on for everyone who opens the repo
in Claude Code. Run every check yourself at any time with `just check`
(add `--no-facts` to skip the OLS4 lookups). How to add a check is in
[`docs/development.md`](docs/development.md).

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
data/work_items/, data/populations/, data/atlases/   # the tracker's records (see "The tracker")
data/decisions.jsonl             # append-only decisions log
data/archive/                    # retired files (old spreadsheet, exports); read by nothing
dashboard/                       # Streamlit work-queue/progress dashboard prototype (see dashboard/README.md)
src/cap_tracking/                # CLI + renderers (see cli.py for commands)
  records.py                       # read, validate and write work items, populations, atlases
  findings_store.py                # a work item + population + decisions as one row
  accept.py                        # triage candidate -> population + work item
  cap_sync.py                      # refresh populations and work items from CAP and GitHub
  checks.py, verify.py             # format and fact checks (hooks, pre-commit, CI)
  ntr_preview.py                   # drafts -> paste-ready issue text, paragraph reflow
  gh_sync.py                       # read-only: real issue state + closing PR, via gh api graphql
  evidence.py                      # evidence dossiers: header from a row, verdict-block parser
  triage.py                        # triage: CAS JSON -> label table, CL name search, signals
  schemas/                         # LinkML schemas: the single source of every field and value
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
