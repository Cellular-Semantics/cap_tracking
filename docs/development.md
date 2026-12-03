# Developing cap_tracking

How the code, schemas, checks and hooks fit together, and how to change
them safely. For people and for Claude: `CLAUDE.md` imports this file, so
Claude reads it every session. Setup for using the tracker is in the README.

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
| `src/cap_tracking/schemas/` | LinkML schemas: `population.yaml` (atlases, populations), `work_item.yaml`, `decision.yaml`, `evidence_verdict.yaml` (dossier verdicts and the shared `Problem` list). `examples/` are hand-converted records, validated by a test. |
| `src/cap_tracking/generate.py` | Builds everything in `generated/` and the skill blocks; `--check` fails on drift. |
| `src/cap_tracking/verify.py` | Fact checks (anti-hallucination): CL ids in OLS4, verdict data paths. |
| `src/cap_tracking/checks.py` | The one entry point for every check, used by all four places below. |
| `src/cap_tracking/records.py` | Reads, validates and writes work items, populations and atlases. |
| `src/cap_tracking/findings_store.py` | A work item joined with its population, atlas and decisions, as one row (what the dashboard and CLI read). |
| `src/cap_tracking/accept.py`, `cap_sync.py` | New work items from triage; refreshing records from CAP and GitHub. |
| `.claude/hooks/check_written_file.py` | Runs `checks` on each file Claude edits. |
| `.githooks/pre-commit` | Runs `generate --check` and `checks` on staged files. |
| `.github/workflows/` | `test.yml` (every PR), `cl-scan.yml` (weekly CL scan), `sync-cap.yml` (daily CAP sync). |
| `data/` | The tracker's records. Changed only through the CLI, never by hand or ad hoc scripts. |
| `reports/{atlas}/evidence/` | Evidence dossiers, named after a work item id. |

## Checks: one module, four places

`cap_tracking.checks` decides what kind of file something is by where it
lives, then runs:

- **format**: findings, decisions, dossiers and drafts against their
  schemas; everything generated is current; every decision points at a
  finding (or one listed in `RETIRED_FINDINGS`);
- **facts** (`verify.py`): every `CL:nnnnnnn` exists in OLS4; a term we
  propose isn't obsolete and carries its current name; a verdict's `data:`
  path exists;
- **append-only**: `data/decisions.jsonl` only ever grows.

| Where | Files | Blocks on |
|---|---|---|
| Claude Code edit hook | the file just edited (decisions: last line) | problems; warnings shown |
| pre-commit | staged files (a file with unstaged edits too is stopped: stage or stash them) | problems |
| CI, every PR | format: everything; facts: files the PR changed | problems |
| `cl-scan.yml`, Mondays | every CL id in the repo | nothing; report only |

How strictly a CL id is checked comes from its schema slot's `cl_check`
annotation: `claim` (we assert it: must exist, not obsolete, right name),
`cap_copy` (copied from CAP: warn only, since an old term can be the
finding), `pending` (not released yet: warn only). Free text in dossiers
and drafts: the id must exist. If OLS4 can't be reached, checks warn and
never block. Lookups are cached in `.cache/` for 7 days.

## Common changes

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

## Working rules for Claude

- **Never push** (including a new branch), and never open a PR, unless the
  user's current message asks for it. Commit locally and say what's
  unpushed. A plan that mentions pushing is not permission.
- **Never post to GitHub or edit CAP.** Draft; a curator posts.
- **Never state a CL term id from memory.** Look it up with OLS4; the
  checks will catch it if you don't.
- **CAP pulls:** run `cap-current-dataset` first; report superseded links,
  don't switch versions silently (see `CLAUDE.md`).
- **Two virtual environments.** The Mac uses `.venv`; the sandbox uses
  `.venv-sandbox` (via `UV_PROJECT_ENVIRONMENT`). Run Python with `uv run`;
  add dependencies with `uv add`; never `uv sync --active`.
- **Tests never write into `data/`.** Use `tmp_path`, fakes for OLS4 and
  CAP (`FakeCap` in `tests/test_migrate_populations.py`), and leave the real
  files byte-for-byte unchanged.

## How the tracker got here

Until 2026-12-03 the tracker was a spreadsheet, then one YAML file per
finding (`data/findings/`). Both are retired: the spreadsheet's last copy
is in `data/archive/`, and nothing reads it. The move followed
`docs/tracking_spec.md` section 7 (decisions in
`docs/population_schema_open_questions.md`):

- The one-time migration (`migrate_populations.py`, in git history at
  commit `0221f9e`) read the old findings, pulled every label's facts live
  from CAP, applied the person-made decisions from the reviewed dry runs,
  and wrote today's records.
- Where an old row became a work item with a new id (a bundle split into
  one population per CAP label, or a route-`both` row split into a mapping
  fix and a new term), the work item lists the old id in `continues`. Its
  decisions in `decisions.jsonl` and its evidence dossier (e.g.
  `055_kidney_vsmc-ren-vsmc-ren.md`) apply to the new work item.
- A guard test fails if any code mentions the old spreadsheet again.
