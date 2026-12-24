# Developing cap_tracking

**Development mode**: how the code, schemas, checks and hooks fit
together, and how to change them safely. For people and for Claude.

`CLAUDE.md` covers curator mode (using the tracker) and the rules for both
modes. This file is for changing the code, schemas, skills, hooks, tests or
CI. Claude gets a reminder to read it from `.claude/rules/development.md`,
which loads when it opens one of those files. Setup is in the README.

## The one rule: schema first

The LinkML schemas in `src/cap_tracking/schemas/` are the only place a
field, an allowed value or a rule is defined. Everything else is derived
from them, so nothing can quietly disagree:

```
schemas/*.yaml ──just generate──▶ generated/vocab.py         (allowed values, subsets, CL-id slots)
                                  generated/models_*.py      (Pydantic classes)
                                  generated/jsonschema/*.json (for editors and outside tools)
                                  GENERATED blocks in skills  (e.g. mapping-check's class table)
```

- Never retype a list of allowed values in code, a skill or a doc. Import
  it from `cap_tracking.generated.vocab`, or give the values a subset in
  the schema (`in_subset`) and put a generated block in the skill.
- Never edit `src/cap_tracking/generated/` or a `<!-- BEGIN GENERATED -->`
  block by hand. Change the schema and run `just generate`.
- A rule like "route is required when action is set_route" is a LinkML
  `rules:` entry on the class, not an `if` in Python.

## Where things live

| Path | What |
|---|---|
| `src/cap_tracking/schemas/` | LinkML schemas: `population.yaml` (atlases, populations), `work_item.yaml`, `decision.yaml`, `evidence_verdict.yaml` (dossier verdicts and the shared `Problem` list), `coverage.yaml` (coverage sweep records and snapshots). `examples/` are hand-converted records, validated by a test. |
| `src/cap_tracking/generate.py` | Builds everything in `generated/` and the skill blocks; `--check` fails on drift. |
| `src/cap_tracking/verify.py` | Fact checks (anti-hallucination): CL ids in OLS4, verdict data paths. |
| `src/cap_tracking/cl_review.py` | The CL scan's review list: CL changes touching current records, minus those a person reviewed (`review_cl_change` decisions, whose row_id is the CL id); the weekly issue's text. |
| `src/cap_tracking/checks.py` | The one entry point for every check, used everywhere checks run (below). |
| `src/cap_tracking/records.py` | Reads, validates and writes work items, populations and atlases. |
| `src/cap_tracking/findings_store.py` | A work item joined with its population, atlas and decisions, as one row (what the dashboard and CLI read). |
| `src/cap_tracking/accept.py`, `cap_sync.py` | New work items from triage; refreshing records from CAP and GitHub. |
| `src/cap_tracking/coverage.py` | The coverage sweep: cell sets from every HCA dataset on CAP, judgements kept or cleared, counts and snapshots. Schema: `coverage.yaml`. |
| `.claude/hooks/check_written_file.py` | Runs `checks` on each file Claude edits. |
| `.claude/hooks/check_bash_changes.py` | Runs `checks` on tracker files a Bash command of Claude's changed (including the `just` CLI). |
| `.claude/hooks/guard_outbound.py`, `outbound.py` | Before a Bash command: a push, a PR, a GitHub comment or issue, or a write to a web service needs a person's yes (below). |
| `.githooks/pre-commit` | Runs `generate --check` and `checks` on staged files. |
| `.githooks/py` | The Python both hooks run: `uv run` on the Mac, `.venv-sandbox` in the sandbox. |
| `.github/workflows/` | `test.yml` (every PR), `cl-scan.yml` (weekly CL scan), `sync-cap.yml` (daily CAP sync). |
| `data/` | The tracker's records. Changed only through the CLI, never by hand or ad hoc scripts. |
| `reports/{atlas}/evidence/` | Evidence dossiers, named after a work item id. |

## Checks: one module, run in several places

`cap_tracking.checks` decides what kind of file something is by where it
lives, then runs:

- **format**: work items, populations, atlases, decisions, dossiers and
  drafts against their schemas; everything generated is current; every
  decision points at a work item, a row a work item `continues`, a row
  with a `retire` decision (`just retire`, `accept --replaces`), or one
  listed in `RETIRED_FINDINGS`;
- **facts** (`verify.py`): every `CL:nnnnnnn` exists in OLS4 (or, if not
  yet released, in CL's development file on GitHub: a warning); a term we
  propose isn't obsolete and carries its current name; a verdict's `data:`
  path exists (a gitignored raw path that isn't on this copy: a warning);
- **append-only**: `data/decisions.jsonl` only ever grows, and a merge
  keeps every line from both sides. A commit adds lines at the end. With
  `--since` (CI), the baseline is where the branch split off (`git
  merge-base`); every baseline line must still be there, unchanged and in
  order, but the branch's new lines may sit between them, as git's union
  merge leaves them when a branch merges main in. Only new lines get fact
  checks. `just update-branch` (`update_branch.py`) merges main in with
  main's lines first, and is what to run when GitHub reports a conflict on
  the log.

| Where | Files | Blocks on |
|---|---|---|
| Claude Code edit hook | the file just edited (decisions: last line) | problems; warnings shown |
| Claude Code Bash hook | tracker files the command changed (decisions: append-only, new lines) | problems; warnings shown, and a change to `data/` outside the CLI |
| Claude Code outbound guard | the command itself, before it runs | anything leaving the repo the user hasn't asked for (below) |
| pre-commit | staged files (a file with unstaged edits too is stopped: stage or stash them) | problems |
| CI, every PR | format: everything; facts: files the PR changed | problems |
| `sync-cap.yml`, daily | files the sync changed, before it commits | problems (nothing is pushed) |
| `cl-scan.yml`, Mondays | every CL id in the repo; then `cl-review --issue` keeps one `cl-scan` issue of changes for a person to review | nothing; posts only that issue |

How strictly a CL id is checked comes from its schema slot's `cl_check`
annotation: `claim` (we assert it: must exist, not obsolete, right name),
`cap_copy` (copied from CAP: warn only, since an old term can be the
finding), `pending` (not released yet: warn only). Free text in dossiers
and drafts: the id must exist. Decisions by `migration` (copied from the
retired spreadsheet, `MIGRATION_WHO` in `checks.py`) only warn. If OLS4
can't be reached, checks warn and never block. Lookups are cached in
`.cache/` for 7 days. CL's development file is cached for a day, but an id
missing from a copy over an hour old is looked up again in a fresh
download, so a term CL added today (often from one of our own requests)
isn't reported as "not a CL term".

## The outbound guard

`guard_outbound.py` runs before every Bash command Claude runs. A push, a
PR, a GitHub comment, issue, edit or merge, a `gh api` write, a GraphQL
mutation, or a `curl`/`wget` that sends data (not to localhost) can't be
undone, so it needs a person's yes. Reads (`gh pr view`, `gh api` GETs,
GraphQL queries, downloads) always go through. `outbound.py` decides which
commands count, and is where to add one.

- **Permission prompts on**: the hook answers `ask`, and Claude Code shows
  the user the command.
- **Prompts off** (`bypassPermissions`, `dontAsk`, `auto`), where an `ask`
  may never reach anyone: it runs only if the user's latest message asks
  for that kind of action, by phrase (`outbound.ASKED`: "push", "open a
  PR", "post"...; "check PR 3947" or "draft a comment" don't count).
  Otherwise it's denied and Claude must ask. A yes in the user's next
  message then allows what was denied, once. A merge always needs that
  yes. If the transcript can't be read, it denies.

It only sees shell commands: code that sends from inside a script, or an
MCP tool, isn't checked. Tests: `tests/test_outbound_hook.py`.

## Common changes

**Let someone accept work items, or give them more numbers.** Add or
change `id_numbers: FIRST-LAST` on their TeamMember value in
`schemas/decision.yaml` and run `just generate`. Ranges lie within
200–999 and must not overlap; `generate` refuses otherwise.

**Add a field or an allowed value.** Edit the schema. Run `just generate`.
Use the value from `vocab` in code. Run `just check` and `uv run pytest`.

**Give a skill a list of values.** Tag the values `in_subset: [name]` in
the schema, declare the subset, and put this in the skill where the table
goes, with your subset's name in place of `<name>`; `just generate` fills
it from each value's description:

```
<!-- BEGIN GENERATED subset=<name> header="Value|Meaning" -->
<!-- END GENERATED -->
```

**Add a slot that holds CL term ids.** Annotate it, or the fact checks
won't see it:

```yaml
  my_cl_id:
    annotations:
      cl_check: claim            # or cap_copy, pending
      cl_label_slot: my_cl_term  # the slot with the term's name, if any
```

**Add a fact check.** Write it in `verify.py` returning a `Result`
(problems block, warnings don't). Call it from `checks.check_file` for the
file kinds it applies to. Test it offline with a fake OLS4
(`tests/test_verify.py` shows how). Never let a network error block.

**Record a correction to a decision.** Append a new decision. Never edit or
delete a line of `decisions.jsonl`; CI and pre-commit reject it.

## Before you commit

```sh
just generate      # if you touched a schema
just check         # format + facts on every tracker file (--no-facts: offline)
uv run pytest -q
```

Enable the pre-commit hook once per clone: `just install-hooks`.

## Working rules in development mode

The rules for both modes (never push unasked, never post to GitHub or edit
CAP, never a CL id from memory) are in `CLAUDE.md`. In addition:

- **Work on a new branch from `main`.** Don't keep building on a branch
  after its PR merges: a squash merge (as with #28) leaves it sharing no
  recent history with `main`.
- **Two virtual environments.** The Mac uses `.venv`; the sandbox uses
  `.venv-sandbox`. The sandbox shares the Mac's folder, so a `uv run` there
  without `UV_PROJECT_ENVIRONMENT=.venv-sandbox` rebuilds the Mac's `.venv`
  for Linux and breaks it. Don't rely on that variable being set: the hooks
  go through `.githooks/py`, which picks the right Python, and in the
  sandbox you run `.githooks/py -m pytest -q` rather than `uv run`. Add
  dependencies with `uv add` on the Mac; never `uv sync --active`.
- **Tests never write into `data/`.** Use `tmp_path`, fakes for OLS4
  (`tests/test_verify.py`) and CAP (`FakeCap` in `tests/test_cap_sync.py`),
  and leave the real files byte-for-byte unchanged.
- **CI runs on Python 3.12 from a fresh clone.** Generated files must not
  hold anything machine-specific (such as an absolute path), or the drift
  check fails there.

## How the tracker got here

Until 2026-12-03 the tracker was a spreadsheet, then one YAML file per
finding (`data/findings/`). Both are retired: the spreadsheet's last copy
is in `data/archive/`, and nothing reads it. The move followed
`docs/tracking_spec.md` section 7 (decisions in
`docs/population_schema_open_questions.md`):

- The one-time migration (`migrate_populations.py`, in git history at
  commit `0221f9e` on the `step8-population-schema` branch; PR #28 was
  squash-merged, so that branch holds the step-by-step history) read the old findings, pulled every label's facts live
  from CAP, applied the person-made decisions from the reviewed dry runs,
  and wrote today's records.
- Where an old row became a work item with a new id (a bundle split into
  one population per CAP label, or a route-`both` row split into a mapping
  fix and a new term), the work item lists the old id in `continues`. Its
  decisions in `decisions.jsonl` and its evidence dossier (e.g.
  `055_kidney_vsmc-ren-vsmc-ren.md`) apply to the new work item.
- A guard test fails if any code mentions the old spreadsheet again.
