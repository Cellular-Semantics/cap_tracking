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
(drafting, posting, status), and Claude Code skills for the judgment-call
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
- **`github_ticket`** — filled automatically with the created issue's URL
  once `post-ntr` succeeds.
- **`github_issue_state`** / **`closing_pr`** — GitHub's own issue state
  (`open`/`closed`) and, once resolved, the PR that closed it. Kept up to
  date by `just sync-tickets` (read-only — never posts anything).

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
just preview-ntr PATH      # renders title/body, no network call
just post-ntr PATH         # posts via `gh issue create`, requires CAP_TRACKING_GH_TOKEN
                            # → writes the issue URL back into github_ticket automatically
```

Both `preview-ntr` and `post-ntr` run the draft body through
`gh_post.unwrap_paragraphs()` first — GitHub renders a bare `\n` inside an
issue as a literal `<br>`, so a paragraph hard-wrapped across multiple lines
in the source `.md` (for editor readability) would otherwise render as a
choppy forced-line-break column instead of flowing text. This reflows prose
back into one line per paragraph while leaving bold field labels, bullet
lists, and the closing `---` rule on their own lines. What you see in
`preview-ntr`'s terminal output is exactly what gets posted.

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
  citing it). Never posts — that stays a separate, explicit human step.
- **`draft-cap-comment`** — polishes a `gen-cap-note` checklist. Never marks
  it done itself — only the curator can confirm the CAP edit actually
  happened.


**Always `preview-ntr` before `post-ntr`.** Posting is a one-way action
against a public, third-party repo.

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

## Where this pattern comes from

The GitHub-issue-filing mechanism (`src/cap_tracking/gh_post.py`) is adapted
from the sibling repo `evidencell`'s `cl_post.py` + `cl-term-request.md`
workflow, which uses the same two-stage preview/confirm gate against the
same `obophenotype/cell-ontology` repo. The one deliberate difference: this
repo's `post-ntr` captures the created issue's URL and writes it back into
`github_ticket` automatically, which evidencell's version doesn't do.

## Layout

```
data/findings.tsv                # raw upstream export (no tooling reads this yet)
data/findings_tracker.xlsx       # source of truth (gitignored, local-only)
src/cap_tracking/                # CLI + renderers (see cli.py for commands)
  xlsx_store.py                    # load/save the tracker workbook in place
  xlsx_export.py                   # the formatted-workbook renderer xlsx_store writes through
  gh_post.py                       # drafts -> gh issue create, URL capture, paragraph reflow
  gh_sync.py                       # read-only: real issue state + closing PR, via gh api graphql
reports/{atlas}/
  cl_term_requests/{row_id}_ntr.md       # generated NTR drafts
  cap_edit_notes/{row_id}_cap_note.md    # generated CAP edit checklists
.claude/skills/                  # the three skills above
justfile                         # thin wrapper over `uv run python -m cap_tracking ...`
```
