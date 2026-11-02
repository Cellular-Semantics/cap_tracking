# cap_tracking

Tracks the edits needed to fix cell-type ontology mappings across HCA (Human
Cell Atlas) datasets reviewed on CAP (Cell Annotation Platform). 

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


**Always post from `preview-ntr`'s output, not the raw `.md`.** Posting is a
one-way action against a public, third-party repo, and only the curator does it.

## Plugins (`cs-plugin`)

The CAP investigation skills (`cap-datasets`, `cap-degs`, `cap-feedback`,
`cap-gene-expression`) aren't in this repo — they come from the `cap-tools`
plugin in [Cellular-Semantics/cap_skills](https://github.com/Cellular-Semantics/cap_skills).
`cs-plugin` pins that plugin to a release so everyone working in this repo
gets the same version:

- **`plugins.toml`** — the list of plugins and their pinned versions (e.g.
  `cap-tools = "0.4.0"`). The only file you edit.
- **`.claude/cs-plugin/`** — a local plugin marketplace (`cap-tracking-plugins`)
  generated from `plugins.toml`. Don't edit it by hand. It points `cap-tools`
  at the matching git tag (`cap-tools--v0.4.0`) and adds `cap-tracking-set`,
  a bundle with no skills of its own that installs every pinned plugin.
- **`.claude/settings.json`** — registers that marketplace with Claude Code
  and enables the plugins for this project.

```sh
cs-plugin add / remove / upgrade   # change a pin; regenerates .claude/cs-plugin/
cs-plugin generate                 # regenerate after editing plugins.toml by hand
cs-plugin sync                     # after cloning: install what plugins.toml pins
```

`.claude/settings.json` also registers the
[atlas-skills](https://github.com/Cellular-Semantics/atlas-skills)
marketplace, with `remote-h5ad-obs` (read the per-cell `obs` table from a
remote `.h5ad`) installed at project scope. That one is **not** pinned through
`plugins.toml` — it tracks atlas-skills' default branch until it's added with
`cs-plugin`.

Raw outputs from the CAP skills (DE tables, expression cross-tabs, feedback
dumps) go under `reports/{atlas}/raw/{row_id}/`, which is gitignored — kept
locally as the record behind a finding, not committed.

## Literature search (ASTA)

The `draft-github-issue` skill searches Ai2's Asta (Semantic Scholar) API for
real supporting literature before writing a definition — mirroring the
sibling `evidencell` repo's integration exactly. Setup:

1. Request an `ASTA_API_KEY` from the Allen Institute.
2. Add it to `.claude/settings.local.json` (gitignored) alongside the GitHub
   token:
   ```json
   {
     "enabledMcpjsonServers": ["Asta_semanticscholar"],
     "env": { "ASTA_API_KEY": "..." }
   }
   ```
3. `.mcp.json` (already in this repo) declares the server; the
   `enabledMcpjsonServers` entry above is what actually turns it on for the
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
src/cap_tracking/                # CLI + renderers (see cli.py for commands)
  xlsx_store.py                    # load/save the tracker workbook in place
  xlsx_export.py                   # the formatted-workbook renderer xlsx_store writes through
  ntr_preview.py                   # drafts -> paste-ready issue text, paragraph reflow
  gh_sync.py                       # read-only: real issue state + closing PR, via gh api graphql
reports/{atlas}/
  cl_term_requests/{row_id}_ntr.md       # generated NTR drafts
  cap_edit_notes/{row_id}_cap_note.md    # generated CAP edit checklists
  raw/{row_id}/                          # raw CAP skill outputs (gitignored)
.claude/skills/                  # the three skills above
.claude/settings.json            # project plugin marketplaces + enabled plugins
.claude/cs-plugin/               # generated by cs-plugin from plugins.toml (don't edit)
plugins.toml                     # pinned plugin versions
justfile                         # thin wrapper over `uv run python -m cap_tracking ...`
```
