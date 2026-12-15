# Plan: one repo for CAP annotation analysis and CL fixes

Status: draft for discussion, 2026-11-06.
Scope: bring the analysis work in `cap-report-hacking_too` into `cap_tracking`,
which is where the team works, without bringing in its "analyse everything in
depth" default.

---

## 1. Background

There are two repos for one job.

| | `cap-report-hacking_too` | `cap_tracking` |
|---|---|---|
| Stage | Find and diagnose problems | Act on findings and track them |
| Source of truth | `analysis/findings.tsv` (schema-validated) | `data/findings_tracker.xlsx` |
| Strength | Evidence method, ontology tooling, full-corpus data access | Workflow CLI, NTR and CAP-edit drafting, team use |
| Weakness | Single author; its `CLAUDE.md` runs the full analysis on everything | No analysis guidance; `CLAUDE.md` is about the HMBA ASTA tracker |

What links them: `cap_tracking/data/findings.tsv` is identical to
`cap-report-hacking_too/analysis/findings.tsv` (63 findings). It was turned into
tracker rows by hand. 35 more rows came from a separate source
(`cl_new_term_candidates.tsv`, reproductive atlas). The tracker has 96 rows.

### How the tracker is edited today

Agents/CLI and people in Excel both edit it (from the `docProps` of each committed version):

| Commit | Saved by | Change |
|---|---|---|
| `1fd43ee` 10-06 | openpyxl (CLI) | created, 61 rows |
| `957b22d` 10-28 | Excel (Courtney) | 12 columns added and filled |
| `de9b113` 10-29 | openpyxl (agent) | 35 reproductive-atlas rows imported |
| `8b20b00` 11-02 | openpyxl (CLI) | 1 NTR `drafted` |
| `b18af60` 11-05 | Excel (Maria) | 6 retina CAP edits marked `done`, with no `gen-cap-note` notes |

This works because the CLI reads only cell values and rebuilds the formatting
on save. But:

- anything Excel-only (comments, extra sheets, filters) is lost on the next CLI save;
- the file is binary in git, so it can't be diffed or merged;
- nothing records what was actually changed on CAP when a row is marked done in Excel.

The plan below changes how the xlsx is managed, so it **stops for discussion
with Courtney and Maria** before any of those changes (see §5).

---

## 2. Goals (for the README)

Proposed text for the top of `README.md`:

> **cap_tracking** improves the Cell Ontology (CL) annotation of Human Cell Atlas
> datasets on CAP (celltype.info). It covers three linked activities:
>
> 1. **Analyse CL annotations in CAP datasets to find improvements.**
>    The aim is to find the low-hanging fruit first, using simple, cheap checks,
>    and to spend effort on detailed investigation only where it is needed.
>    Each finding moves up a ladder of investigation, and stops as soon as the
>    evidence is enough to act on:
>
>    | Step | Question | What it uses | Typical result |
>    |---|---|---|---|
>    | **1. Triage** | Across a whole project or consortium: what looks wrong, and how much does it matter? | CAP's OLS report, CAS JSON export and community feedback; ontology hierarchy. No expression data. | A prioritised list of candidate findings, each with a class and a planned path |
>    | **2. Mapping check** | Assuming the annotation is right, is this the best CL term? | Ontology search and graph queries only | Stale or over-general mapping on a sound label → CAP edit. Stop here. |
>    | **3. Annotation check** | Is the label what it says it is? | Dataset context (tissue, stage, donor), differential expression against sibling labels, per-gene detection rates | Label confirmed, marker defects found, or misannotation |
>    | **4. Literature check** | Can every claim that will leave this repo be cited? | Literature search, the atlas paper and its references, full-text quotes | Evidence ready for a new-term request or a disputed correction |
>
>    Most mapping fixes should finish at step 2. New-term requests go through
>    all four steps, because CL needs discriminating markers and citations.
>    Suspected misannotations start at step 3, since a mapping can't be better
>    than the annotation under it.
>
> 2. **Post suggested improvements to CL mappings on CAP.** CAP has no API for
>    this, so the repo drafts an edit checklist and a curator makes the change by
>    hand, then records it.
>
> 3. **Add new terms to CL.** The repo drafts New Term Requests for
>    [obophenotype/cell-ontology](https://github.com/obophenotype/cell-ontology),
>    grounded in the evidence gathered above. A curator posts them by hand and
>    the tracker follows the issue and its PR to completion.
>
> Each finding is a row in `data/findings_tracker.xlsx`, and its evidence is in
> a per-row file under `reports/{atlas}/evidence/`.

The setup section is in §4, step 0.

---

## 3. Design

### 3.1 The investigation ladder as separate skills

One skill per step, not one "deep review" skill. Each skill:

- answers one question at a known cost;
- carries only the evidence rules that apply to its step (moved from
  `cap-report-hacking_too/CLAUDE.md`, e.g. the DE comparator rules go in
  `annotation-check`, search hygiene in `literature-check`);
- ends with a decision: **stop**, or **go to the next step, and why**.

| Skill | Builds on | Notes |
|---|---|---|
| `triage` | `cap-tools`, `cap-client` | Cheap checks: obsolete terms; mapping to a parent when a specific child exists; label wording vs the term's ancestors (possible wrong branch); retired gene symbols; `ontologyAssessment` entries that are already NTRs; corrections already in CAP feedback; datasets missing from the OLS report. Priority from cells affected × error severity × effort. |
| `mapping-check` | `onto-mapping` (atlas-skills), OLS4 MCP | Adds the CAP-specific classification (correct / under-specific / wrong branch / stale / no term). Records "annotation taken at face value" so a later step can overturn it. `onto-mapping` covers lexical and graph queries; the OLS4 MCP adds semantic (embedding) search, which finds terms named differently from the label. If the MCP isn't loaded, skip that and say so in the dossier. |
| `annotation-check` | `cap-tools`, `remote-h5ad-obs` | Context, then expression. Kept as one skill because the comparator check needs the obs context. |
| `literature-check` | `paper-access`, ASTA | Quotes cached as JATS. |

Routing goes by finding class, and starts from each skill's `next:` line. No
orchestrator skill to begin with:

- stale or too-general mapping, sound label: mapping-check → stop
- wrong branch: mapping-check → annotation-check
- suspected misannotation: annotation-check → mapping-check
- new-term request: all four steps

### 3.2 Per-row evidence dossier

`reports/{atlas}/evidence/{row_id}.md`: one section per step. Each section ends
with a fixed block that the CLI can parse:

```
verdict:      <conclusion of this step>
confidence:   <low | med | high> — <why>
assumptions:  <e.g. annotation taken at face value>
next:         stop | <skill> — <reason>
data:         <paths to raw outputs under reports/{atlas}/raw/{row_id}/>
versions:     <plugin / package versions that produced the data>
```

Existing deep reviews in `cap-report-hacking_too/analysis/` (mural, tuft,
pericyte) are linked from the matching dossiers, not rewritten.

### 3.3 Getting findings in

One `import-findings` CLI command, reading the `annotation-findings` schema
(from hacking), with dedup on finding id. Triage output, the hacking findings
and one-off sources like the reproductive TSV all come in the same way.

### 3.4 Plugins via cs-plugin

All plugins are pinned in `plugins.toml` and installed with
[cs-plugin](https://github.com/ubyndr/cs-plugin), with no hand-added
marketplaces. New skills start as local skills in `.claude/skills/` and move to a
plugin repo once their interface settles:

| Destination | What |
|---|---|
| `cap_skills` | `cap-current-dataset`; CAP data gathering for triage (CAS JSON fetch, report flattening, feedback), with code in `cap-client` |
| `atlas-skills` | `annotation-findings` schema and tool; `cl-ubergraph-query` (possibly into `onto-mapping`) |
| local | `process-findings`, `draft-github-issue`, `draft-cap-comment`, the step skills until they settle |

Every step skill begins with a precondition: if the plugin skills it needs
aren't available, stop and tell the user to run `cs-plugin sync`. Don't fall
back to raw GraphQL or another method.

---

## 4. Steps

Ordered so that everything not affecting xlsx management comes before the
first pause. Steps 2 and 3 only read the tracker, so they can run alongside
Courtney's work on it (branch `9-automated-review-of-cap-feedback-to-update-tracker`).

### Step 0: Plugin cleanup and README (no xlsx impact) — done, #10

1. `plugins.toml`: upgrade `cap-tools` to 0.4.1; add `remote-h5ad-obs` (0.3.3),
   `onto-mapping` (0.5.0), `paper-access` (0.3.2). Run `cs-plugin generate`.
2. `.claude/settings.json`: remove the hand-added `cap-tools@cap_skills`,
   `remote-h5ad-obs@atlas-skills` and the `atlas-skills` marketplace entry.
   These currently give two copies of `cap-tools` at different versions.
3. `.mcp.json`: add OLS4 alongside ASTA.
4. Locally: remove the stale project-scope installs registered against the old
   `CAP_reports_hacking` path, run `cs-plugin sync`, restart, and confirm the
   skills load.
5. `README.md`: the goals text from §2, and a new setup section:
   - cs-plugin is a dev dependency (pinned to its release tag in
     `pyproject.toml`, since it is not on PyPI yet), so setup is
     `uv run cs-plugin sync`, then restart Claude Code;
   - re-run `cs-plugin sync` after moving or renaming the repo;
   - `ASTA_API_KEY` setup (as now);
   - which domains a sandbox (`sbx`) must allow (as now, plus OLS4).

### Step 1: `CLAUDE.md` (no xlsx impact; HMBA part needs Courtney) — done, #11

1. Rewrite `CLAUDE.md` around the tracker: goals, the ladder, "check the CAP
   link is current before any pull", and where outputs go. Short, with the
   method in the skills, not here.
2. The HMBA ASTA instructions move to `docs/hmba_asta_tracker.md` and stay
   linked from `CLAUDE.md`. **⏸ Check with Courtney** before moving HMBA files
   or splitting them into a separate repo. Until then, just the doc move.
   **Settled 2026-12-15 (Courtney):** the HMBA work is archived in this repo,
   under `data/archive/`.

### Step 2: Dossier format and `mapping-check` (no xlsx impact)

1. Write the dossier convention (§3.2) and a small read-only parser in the CLI
   (`cap_tracking evidence ROW_ID` prints the latest verdict and next step).
2. Write the `mapping-check` skill on top of `onto-mapping`, with the
   classification and the "annotation assumed" flag.
3. Try it on 3–5 existing rows of different classes (one gut under-specific
   row, one wrong-branch row, one reproductive NTR row). It writes dossiers
   only and does not touch the xlsx.

### Step 3: `triage` (no xlsx impact)

1. Move the CAP data scripts from hacking (`fetch_cap_json`, `flatten_report`,
   `fetch_cap_feedback`, `sync_finding_datasets`, `verify_cap_json`) into a
   `packages/` directory in `cap_tracking`, or upstream into `cap-client`
   (**⏸ decide with the cap_skills maintainers**). Feedback probably moves to
   the `cap-feedback` skill in `cap-tools` 0.4.x instead. **Agree with
   Courtney** how triage's "already in CAP feedback" check uses her automated
   feedback review (branch 9), so it isn't built twice.
2. Write the `triage` skill. Output: a candidates file in the
   `annotation-findings` format under `reports/triage/`, **not** written into
   the tracker yet.
3. Run it on one project already covered by hacking (e.g. the gut atlas) and
   compare its candidates with hacking's findings as a sanity check.

---

### ⏸ PAUSE 1: discuss xlsx management with Courtney and Maria

Nothing after this point is started until it is agreed. Questions:

1. **Who edits the xlsx, and how?** Is editing in Excel a normal way to work
   (it looks like it is), and for which columns? Should the CLI treat some
   columns as Excel-only, or the other way round?
2. **A diff-able copy.** Proposal: every CLI save also writes
   `data/findings_tracker.tsv`, plus a pre-commit hook that does the same for
   Excel saves, so changes show in git diffs and PR review. The alternative is
   making TSV the source of truth with xlsx generated from it. That is cleaner,
   but it changes how they work now.
3. **Concurrent edits.** The xlsx can't be merged. Do we need a convention
   (e.g. one person edits the tracker per branch, or tracker changes go in
   their own small PRs)?
4. **Recording CAP edits made in Excel.** When a row goes to `done` with no
   edit note (as with the 6 retina rows), should `status` flag it so an agent
   can write the record afterwards? Or should `done` be set only through
   `mark-cap-done`? Do the 6 retina rows need notes written now?
5. **New columns.** `evidence_level` (`triage` / `mapping` / `annotation` /
   `literature`), `next_step`, and maybe `priority`. Are they useful to them,
   and where should they go in the sheet?
6. **Importing findings.** How should `import-findings` handle rows that were
   merged by hand (e.g. DB4a/DB4b), and should triage candidates go into the
   tracker straight away (marked `triage`), or only after someone reviews them?
7. **Losing Excel-only content.** Is anyone using comments, extra sheets or
   filters? The next CLI save will remove them.

### Step 4: Tracker changes (after Pause 1)

Depends on what is agreed. Probably:

1. Schema: add `evidence_level`, `next_step`, `priority` to `schema.py`;
   `process-findings` validates them.
2. The TSV snapshot on save, and the hook if agreed.
3. `import-findings`, with the agreed dedup and merge rules; check which
   hacking findings are not yet rows (63 findings vs 61 rows; some were merged
   by hand, so the gap is not simply 2 missing) and backfill them with
   dossier links.
4. `status`: show `evidence_level` / `next_step`, and flag done rows with no
   record, if agreed.
5. `draft-github-issue`: warn when drafting from a row whose evidence is below
   `literature`.

### Step 5: `annotation-check` and `literature-check`

Move the hacking evidence rules into the two skills; test on a gut row that
already has a deep review, so the result can be compared.

### ⏸ PAUSE 2: what moves to plugin repos

Once the step skills have been used on real rows, decide with the cap_skills /
atlas-skills maintainers which move upstream, and then pin them in
`plugins.toml`. Also:

- publish cs-plugin to PyPI (owner: ubyndr), so the git source in
  `pyproject.toml` can become an ordinary version pin;
- add semantic (embedding) search to `onto-query` upstream, so
  `mapping-check` no longer needs the OLS4 MCP and every step works through
  pinned CLIs.

### Step 6: Retire `cap-report-hacking_too`

**⏸ Decide (David):** archive, or keep as a personal sandbox that exports via
`import-findings`. Before either, settle the items its README raises: rotate
the credentials in `settings.local.json`, decide on `data/cap/feedback/` (names
20 commenters), remove the tracked `__pycache__/`, add a LICENSE.

---

## 5. Summary of pause points

| Pause | Before | Who | About |
|---|---|---|---|
| Step 1.2 | moving HMBA files | Courtney | HMBA's home: doc in this repo, or its own repo. Settled 2026-12-15: archived under `data/archive/` |
| Step 3.1 | moving CAP scripts | cap_skills maintainers | `cap-client` upstream vs local `packages/` |
| **Pause 1** | **any tracker/xlsx change** | **Courtney, Maria** | **editing practice, diff-able copy, concurrency, recording CAP edits, new columns, import rules** |
| Pause 2 | moving skills upstream | plugin maintainers, ubyndr | what moves to which plugin repo; cs-plugin on PyPI |
| Step 6 | retiring hacking | David | archive vs sandbox; credentials and personal data |

Steps 0–3 can go ahead now, in that order, each as its own PR.
