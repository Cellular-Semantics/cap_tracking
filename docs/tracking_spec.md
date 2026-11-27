# Tracking findings: functional spec and user stories

**Status: draft for discussion.** This replaces nothing yet. It is the basis
for deciding what should take over from `data/findings_tracker.xlsx`.

## 1. Why

The spreadsheet has worked as a first tracker, and it shows what editors have
needed to store so far. Its history (October–November 2026) also shows its
limits:

- Most hand edits record a fact that another system already holds: feedback
  filed on CAP, or a CL issue opened, closed or fixed by a PR.
- About 250 cells were copied by hand from CAP (markers, rationale, links,
  versions). They go stale when CAP republishes.
- Excel has damaged data. Dataset ids `1241,1242` became `12,411,242`.
- Two edits to the same `.xlsx` cannot be merged (PR #12 against `main`).
- Who changed what, and why, is not recorded. Git only sees a binary file.
- The CLI's checks are skipped, because people work in Excel.

The aim is to **automate as much as possible**. People should record only
decisions. Everything else should be generated.

## 2. Scope: four kinds of work on a CAP label

The tracker began with mapping fixes. It now has to cover four kinds of work,
and one CAP label can be the subject of several of them:

| Work | Question | Output | Goes to |
|---|---|---|---|
| **Mapping fix** | Is the label mapped to the best CL term? | Feedback on CAP | CAP (by hand) |
| **New term** | Does CL need a term for this label? | New-term request | CL issue tracker (by hand) |
| **Marker review** | Are the label's curated CAP markers supported by this dataset's data and the literature? | Marker additions to CL; corrections to the CAP marker list | A ROBOT template in the CL repo, via PR; feedback on CAP |
| **Reference link** | Is the label an exact match for a CL term, in an official HCA dataset? | A link from the CL term to the CAP label | `src/templates/cap_links.tsv` in the CL repo ([CL PR #3877](https://github.com/obophenotype/cell-ontology/pull/3877)), via PR |

The kinds of work feed each other. In the gut marker review
([`hgca-markers`](https://github.com/Cellular-Semantics/cap_tracking/tree/hgca-markers/reports/gut/marker_evidence)),
checking markers turned up four mappings that need fixing: three made wrong
by ids being renamed in CL v2026-11-13, and one copy error. A mapping check
that finds an exact match makes the label a candidate for a reference link.
A new term, once it is in CL, makes a mapping fix possible.

## 3. Principles

1. **Generate what can be generated.** Status, CAP metadata and investigation
   results come from their sources: CAP, GitHub, CL (OLS4) and the evidence
   dossiers. Nobody types them.
2. **People record decisions, with a reason.** Choosing a route, accepting or
   rejecting a proposal, overriding an agent. Each decision says who made it,
   when and why.
3. **Tables for review, dossiers for drill-down.** A table is the fastest way
   to scan and decide on many findings. The dossier holds the detail for one.
4. **Agents propose, people dispose.** Agents may suggest decisions and
   changes. A person accepts them, row by row or in a batch.
5. **Every stored item is justified by a story below.** If no story needs it,
   it isn't stored.

## 4. Who

| Role | Who today | Wants |
|---|---|---|
| **Editor** | Courtney, Maria, David | Find problems, decide what to do, make the fix on CAP or in CL, with as little bookkeeping as possible |
| **Planner** | David now; other team members at times | An overview across atlases and kinds of work: set priorities and strategy, report to HCA and funders |
| **Agent** | Claude, via skills | Triage atlases, run checks, draft edits and requests, keep state in sync |
| **Outside readers** | Atlas authors, HCA, CAP team, CL editors | Don't edit the tracker. They receive what it produces (CAP feedback, CL issues, template PRs to the CL repo) and read summaries of it (stories J) |

## 5. User stories

Each story lists what must be recorded to support it, and where that comes
from:

- **auto**: generated from a source, with no typing;
- **agent**: written by an agent, and a person reviews it;
- **decision**: a person's choice.

"Seen today" says whether the current sheet supports the story, and how.

### A. Finding problems

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| A1 | As an editor, I want a sweep of a whole atlas to list likely problems, so that I don't hunt by hand. | The label's identity: project, dataset, labelset, label, CAP link, CAP version. The current mapping. Triage signals. | auto (CAP, OLS4) | `triage` (PR #16). Before that, by hand or by script import. |
| A2 | As an editor, I want to add a finding I came across myself (a paper, CAP feedback, a curators' term list), so that it's tracked with the rest. | Same identity as A1. Where it came from, and a short reason. | decision; identity auto | `source_tags`, `section_ref`, `notes` |
| A3 | As an editor, I want a label that appears in several datasets or CAP versions to be one finding, so that I don't fix it twice or lose track. | A link from the finding to every dataset and version it covers. Labels matched by labelset and name, never by label id. | auto | `dataset_ids`, `cap_url`, often blank or damaged |
| A4 | As an editor, I want to know when CAP republishes an atlas, so that findings point at the current version. | The CAP version each finding was checked against. | auto | `project_version`, hand-filled for 25 of 96 rows |

### B. Deciding what to do

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| B1 | As an editor, I want to see the problem class, the proposed term and how strong the evidence is, so that I can decide quickly. | Class, proposed term, latest verdict and confidence, how far up the ladder the finding has gone. | agent (from dossiers) | `class`, `proposed_cl_*`, `evidence`. Class has 15 values, some combined. |
| B2 | As an editor, I want to accept, reject or defer a candidate and choose a route (CAP edit, new term, both, skip, blocked), so that work goes to the right place. | The decision, the route, who, when, why. | decision (agent may propose) | `action_route`; who and why are not recorded |
| B3 | As a planner, I want to set priorities, so that the most useful fixes are done first. | Priority, and its basis (cells affected, atlas importance, community feedback). | decision; inputs auto | Not recorded. The plan proposes `priority`. |
| B4 | As an editor, I want to override an agent's verdict with my reason, so that my judgement counts and is visible. | Override, reason, who, when. | decision | Not recorded |

### C. Investigating

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| C1 | As an editor, I want to see each finding's latest step, verdict and next step, so that I know what to run or read next. | Per step: verdict, confidence, next step, date. | auto (dossier) | Dossiers (PR #13); not in the sheet |
| C2 | As an editor, I want to open the full evidence for one finding, so that I can check the agent's reasoning. | Link to the dossier and raw data. | auto | Dossier path |
| C3 | As an editor, I want markers, rationale and synonyms in front of me while I investigate, so that I don't have to switch to CAP. | The author's markers, rationale and synonyms, as published. | auto (CAP) | Hand-copied for about half the rows |

### D. Fixing on CAP

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| D1 | As an editor, I want a checklist of the edit to make on CAP, so that I make it correctly. | The draft edit. | agent | `gen-cap-note` |
| D2 | As an editor, I want the tracker to know, without me saying so, that I filed feedback on CAP, and on which datasets, so that I don't do bookkeeping. | Feedback filed: which datasets, what it proposed, when. | auto (CAP feedback API) | `comment_status`, `feedback_filed`, `feedback_scope`. These are **the most common hand edits.** |
| D3 | As an editor, I want to see when the atlas authors applied, rejected or ignored our feedback, so that I can follow up. | Outcome of the feedback: the mapping CAP now shows, and any reply. | auto (CAP) | Not recorded |

### E. New terms in CL

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| E1 | As an editor, I want a draft new-term request built from the evidence, so that I only review and post it. | The draft. | agent | `gen-ntr` |
| E2 | As an editor, I want the request's issue and PR followed for me, so that I see when the term exists. | Issue link, its state, closing PR. | auto (GitHub), once I give the issue link or the agent finds it | `github_ticket`, `github_issue_state`, `closing_pr`, partly hand-entered |
| E3 | As an editor, I want to be told when a requested term appears in a CL release, so that I can then fix the CAP mapping. | Term id, the release it first appears in. | auto (OLS4) | By hand. The kidney row was moved from `cap_comment` to `both`. |

### F. Reviewing and managing

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| F1 | As an editor, I want one table of findings, with filters for atlas, status, route and next step, so that I can review many at once. | All of the above, flattened. | generated view | The sheet itself |
| F2 | As an editor, I want to review a batch of agent proposals and accept only some, so that I stay in control without retyping. | Proposal, accept or reject, who, when. | decision on agent output | Not supported |
| F3 | As a planner, I want counts by atlas and status (found, decided, filed, done), so that I can report progress. | Status history. | generated | `status` command |
| F4 | As a planner or editor, I want to see what changed since a date, so that I can catch up. | A log of changes and decisions. | generated | Git history of a binary file; not readable |
| F5 | As anyone, I want to know who decided something and why, so that decisions can be checked later. | Attribution on every decision. | decision record | Not recorded |

### G. Making changes

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| G1 | As an editor, I want to tell an agent what changed, e.g. "rows 39–44 were filed on CAP today", and have it recorded correctly. | As for the decision. | decision, via an agent | Claude edited the sheet with a script (PR #12) |
| G2 | As an editor, I want to edit a table directly, and have bad values rejected with a reason while good rows are taken, so that I can work fast. | As for the decision, plus a validation report. | decision | Excel, with no checks |
| G3 | As an editor, I want to work at the same time as colleagues without losing anyone's changes. | Changes that can be merged. | — | Not possible with xlsx |

### H. Marker review

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| H1 | As an editor, I want every curated CAP marker for a label checked against this dataset's DE and detection, so that I know which markers the data actually support. | Per label and gene: DE rank and score, fraction of cells detecting it here and in sibling labels, dataset and CAP version. | auto (CAP) | `marker_evidence_summary.tsv` and one report per label, on the `hgca-markers` branch |
| H2 | As an editor, I want literature support found for each marker, preferring the references cited on CAP when they can be reached, so that every marker added to CL is cited. | Per label and gene: support level (direct, indirect, none, contradicts), species, citations with quotes. | agent (ASTA, papers) | The same reports. The literature column has four values. |
| H3 | As an editor, I want marker problems to come back as CAP feedback, e.g. copy errors, duplicate gene names (LRMP and IRAG2), markers to drop, so that the CAP marker list improves. | The proposed correction, and whether it was filed. | agent proposes; filing auto (CAP feedback) | In report prose only |
| H4 | As an editor, I want accepted markers turned into rows for the CL marker template, so that I only review the PR. | Per marker: CL term, gene, evidence and citations, whether accepted, which CL PR. | decision on agent output; PR state auto (GitHub) | Not yet. The CL marker template is under construction. |
| H5 | As an editor, I want problems found during a marker review (wrong mapping, copy error, renamed CL id) raised as findings of their own, so that they aren't lost in a report. | A link from the new finding to the review that found it. | agent | By hand. Four mapping problems in the gut review sit in the README. |
| H6 | As an editor, I want a marker verdict to say which CL release and CAP version it was checked against, so that I know when to recheck. | CL release, CAP version, date. | auto | Partly, in report headers |

### I. Reference links from CL to CAP

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| I1 | As an editor, I want the labels that exactly match a CL term in official HCA datasets listed, so that they can be linked from CL. | The match, how it was confirmed (e.g. a mapping-check verdict), and that the dataset is official HCA. | agent; confirmation decision | Not recorded. The CL side has `cap_datasets.yaml` and a population script. |
| I2 | As an editor, I want confirmed matches turned into rows for `cap_links.tsv`, so that I only review the PR. | Per link: CL term, CAP label URL, dataset title, whether accepted, which CL PR, released or not. | decision on agent output; PR state auto (GitHub) | CL PR #3877 built the template and its checks. No pilot rows yet. |
| I3 | As an editor, I want to be told when CAP republishes a dataset that CL links to, so that links don't point at an old version. | Per link: CAP version and label id linked; the current ones. | auto (CAP) | Not recorded. CAP label ids change on republication. |
| I4 | As an editor, I want a link withdrawn or changed when a later check finds the match was not exact, so that CL's reference data stays right. | Link status (proposed, in CL, withdrawn), with a reason. | decision | Not recorded |

### J. Summaries for outside readers

| # | Story | Must record | Source | Seen today |
|---|---|---|---|---|
| J1 | As a planner, I want to send an atlas's authors one page summarising our work on their atlas: mapping fixes proposed and applied, new terms requested and added, marker review results, so that they can see what changed and act on what is left. | Nothing new. Everything above, by atlas. | generated | Not available. Built by hand (e.g. the gut marker README). |
| J2 | As a planner, I want to show HCA how much of each atlas is exactly matched to CL, and how that changed with our work, so that the value of the work is visible. | Per atlas: labels, cells, exact matches, links in CL, all over time. | generated | Not available |
| J3 | As a planner, I want these summaries to stay current without anyone rewriting them, so that a link sent once stays useful. | A published page, rebuilt from the data. | generated | — |
| J4 | As a planner, I want to choose what outside readers see, so that internal notes and unreviewed agent output stay internal. | Which items are public: reviewed decisions and filed outputs only. | decision (rule, set once) | — |

## 6. What this implies

Sorting the stories by source:

- **Generated (most of it).** Label identity and CAP metadata (A1, A3, A4,
  C3); verdicts and next steps (B1, C1); feedback filed and its outcome (D2,
  D3); issue and PR state (E2); new terms in CL (E3); every view and report
  (F1, F3, F4).
- **Decisions (a small, steady stream).** New findings added by hand (A2);
  accept, reject or defer, and route (B2); priority (B3); overrides (B4);
  accepting agent proposals (F2).
- **Agent drafts (reviewed by people).** CAP edit notes (D1), new-term
  requests (E1), marker evidence (H2), template rows for the CL repo (H4, I2),
  and proposed decisions (B2, F2).

So the core stored data is small: **findings, decisions and links to
dossiers.** The large table people review is a view, rebuilt from the
sources.

Stories H and I add three things to the model:

- **The CAP label is the hub.** Mapping fixes, new terms, marker reviews and
  reference links all attach to a label in a dataset and CAP version. One
  label can have several at once. Labels are matched across versions by
  labelset and name.
- **Some records are finer than one per label.** Marker verdicts are one per
  label and gene. Reference links are one per CL term and CAP label.
- **Outputs to the CL repo are rows in ROBOT templates**, sent as PRs. Each
  row needs a status (proposed, accepted, in a PR, merged, released) as well
  as the evidence behind it. Rows that point at CAP must be rechecked when
  CAP republishes.

Non-functional needs that come out of the stories:

- Fast review of many rows in a table (F1, F2).
- Changes that can be merged and attributed (G3, F5).
- Values checked when entered, whatever the way in (G1, G2).
- Works the same for people and agents.

How to store this, and the editing interface, are left open on purpose. The
options include TSV or YAML in the repo with a validating import, a synced
Google Sheet, and edits made only through an agent. They should be judged
against these stories once the stories are agreed.

## 7. Identity: what is a record, and what is its key

### What CAP can give us

CAP has no identifier that survives republication. Project, dataset and label
ids all change when an atlas is republished (gut: project 1030 → 1070,
dataset 3400 → 3548, label 895707 → 952181). Old links keep working. Dataset
titles can change ("Stromal Lineage" became "Stroma"), and so can label
names. The `cap-current-dataset` skill links versions by title plus label
overlap, and labels by labelset and name. Where that fails, it asks a person.

So CAP gives us a **locator** for each version (project, dataset and label
ids, labelset, label name, version), but not a **key**. A key built from CAP
values (atlas title + labelset + label name) is unique in today's 96 rows,
but it breaks on any rename, and nearly three-quarters of rows have no
labelset recorded.

### What we must keep that CAP doesn't

1. **Continuity across versions.** Which label in v5.0 is the same population
   as a label in v4.0. CAP doesn't record this. When names match, it can be
   worked out again; when they don't, a person's link is the only record.
2. **One population across datasets.** The same label in several datasets of
   one atlas (retina 1153, 1154 and 1156; kidney scRNA 1242 and snRNA 1241)
   is one piece of work (A3).
3. **Several labels in one finding.** Eight rows today name more than one
   label, e.g. `VSMC_REN / VSMC_REN+`, `ON-SAC / OFF-SAC`, and
   `HAC* (10 labels …)`.
4. **Findings not yet located on CAP.** The 35 reproductive-atlas rows came
   from a curators' term list and have no project or dataset id.
5. **Our history.** Decisions, dossiers, drafts, and what we filed where,
   each tied to the version it was made against.

### Proposal

Three kinds of record, each with a local key that never changes and carries
no meaning. Anything readable (atlas name, label name) is a generated
column next to it, so renames don't touch keys or file names.

| Record | Key | Holds | Locators from CAP |
|---|---|---|---|
| **Atlas** | short id set once, e.g. `gut` | display name (generated from CAP's title) | project and dataset ids per version |
| **Population** (a CAP label, or several treated as one) | local id | the label names it covers, per dataset | label id, labelset and name, per dataset and version |
| **Work item** (one kind of work on one population) | local id | kind (mapping fix, new term, marker review, reference link), decisions, outputs, dossier | none of its own |

One population can have several work items (a mapping fix and a reference
link). Finer records hang off a work item: one marker verdict per gene (H),
one template row per CL term and label (I).

When CAP republishes, an agent adds the new locators to each population,
matching by labelset and name. Anything it can't match goes to a person.
Nothing else changes, because nothing else is keyed on CAP ids.

Existing `row_id`s become work-item keys. They stay as they are, because
dossiers and drafts are named after them, but nothing should read meaning
from the atlas and label slugs inside them: these go stale on renames (issue
#17). New ids drop the slugs.

## 8. Fields, starting from the stories

Each field below is needed by at least one story. "Where" says where it
lives:

- **table**: a column in the review table;
- **dossier**: detail for one work item, linked from the table;
- **record**: stored, but shown only in its own view or log.

The last column shows which of today's columns it replaces, if any.

### Atlas and population

| Field | Stories | Source | Where | Replaces |
|---|---|---|---|---|
| `atlas` (key) and `atlas_name` | F1, J1, J2 | set once; name generated | table | `atlas`, `project_name` |
| `cap_versions`: project id, dataset ids, version, date for each | A3, A4, I3 | generated | record | `project_id`, `dataset_ids`, `project_version`, `publication_date`, `dataset_name` |
| `population` (key) | all | set once | table | — |
| `labels`: labelset and name per dataset | A1, A3 | generated; a person links them when names change | table (names only) | `label`, `labelset_name` |
| `cap_link`: the current label URL | A1, C2 | generated | table | `cap_url` |
| `cells` | A1, B3, J2 | generated | table | `n_cells` |
| `cap_term`: the CL term CAP shows now, id and label | A1, D3, J2 | generated (CAP, OLS4) | table | `current_cl_id`, `current_cl_term` |
| `author_markers`, `author_rationale`, `author_synonyms` | C3, H1 | generated (CAP) | dossier | `markers`, `canonical_markers`, `rationale`, `synonyms`, `ontology_assessment` |

### Work item

| Field | Stories | Source | Where | Replaces |
|---|---|---|---|---|
| `id` (key) | all | set once | table | `row_id` |
| `kind`: mapping fix, new term, marker review, reference link | §2, F1 | set when created | table | — (today implied by `class`) |
| `found_by`: triage, marker review, CAP feedback, curators' list, paper, by hand | A2, H5 | set when created | table | `source_tags` |
| `found_note`: free text on where it came from | A2 | person | dossier | `section_ref`, part of `notes` |
| `problem`: one value from an agreed list | B1 | agent proposes, person confirms | table | `class` (see below) |
| `proposed_term`: id and label | B1 | from the latest verdict; a person can override | table | `proposed_cl_id`, `proposed_cl_term` |
| `step`, `verdict`, `confidence`, `next` (latest) | B1, C1 | generated from the dossier | table | `evidence` (short form) |
| evidence, reasoning, citations | B1, C2, E1 | agent | dossier | `evidence`, part of `notes` |
| `action`: fix on CAP, new term, both, none, blocked | B2 | decision | table | `action_route` |
| `priority` | B3 | decision | table | — |
| decision log: what, who, when, why | B2, B4, F2, F4, F5 | decision | record (latest reason shown in the table) | `notes` (in part) |
| `public`: may outside readers see it | J4 | rule | record | — |

`class` mixes two things: where the finding came from
(`new-term-requested-by-curators`, `new-term-found-here`) and what is wrong
(`mis-mapping`, `under-specific`, `annotation-defect`). These belong in
`found_by` and `problem`. `kind` and `action` then say what is done about
it.

### Outputs

Each output is its own small record, linked to a work item, with a status
that is generated wherever possible.

| Output | Fields | Stories | Status from | Replaces |
|---|---|---|---|---|
| CAP feedback | datasets, what it proposed, date, outcome | D1–D3, H3 | CAP feedback and the mapping CAP shows | `comment_status`, `feedback_filed`, `feedback_scope` |
| CL new-term request | issue link, state, closing PR, new term id, release | E1–E3 | GitHub, OLS4 | `github_issue_status`, `github_ticket`, `github_issue_state`, `closing_pr`, `issue_template` |
| Marker template row | gene, CL term, support, citations, accepted, PR | H2, H4, H6 | decision; PR state from GitHub | — |
| Reference-link row | CL term, CAP label URL, version linked, accepted, PR, released, withdrawn | I1–I4 | decision; PR and release from GitHub and OLS4 | — |

A draft (CAP edit note, new-term request) is a file. Its existence is the
"drafted" status, so nobody records it.

### Not carried over

| Column | Why |
|---|---|
| `marker_source` | Never filled |
| `issue_template` | One value in use; follows from the kind of work |
| `feedback_scope` | Free-text form of the CAP feedback record's dataset list |
| `dataset_ids` as typed text | Excel has turned 4 of 9 values into numbers (`12,411,242` was 1241,1242). Ids are generated, never typed. |

### The review table

Put together, the table for F1 has about a dozen columns: `id`, `atlas_name`,
`labels`, `cells`, `kind`, `problem`, `cap_term`, `proposed_term`, `step`,
`verdict`, `confidence`, `next`, `action`, `priority`, and the status of each
output. All but `action` and `priority` are generated. Everything else is
one click away in the dossier or the output records.

## 9. Questions for the team

1. **Outside summaries (J).** What should an atlas summary for authors
   contain, and what should HCA see? Is per-atlas coverage of exact matches
   the right measure for HCA?
2. **Missing stories.** What do you do with the sheet that isn't here?
3. **Feedback outcome (D3).** How do you find out today whether authors acted
   on feedback?
4. **Priority (B3).** What makes one finding more urgent than another?
5. **Batch review (F2).** In what form would you like to review agent
   proposals: a table to tick, a list in chat, a pull request?
6. **`section_ref`.** What do its numbers (e.g. `1;3;6a`) refer to? Is it
   still needed?
7. **Marker template (H4).** It is under construction in CL. What must each
   row carry (gene id, evidence code, citation, species), so that the marker
   review records it?
8. **Exact or closest (I1).** CL PR #3877 allows broader mappings ("closest
   match wins"). Should we propose only exact matches, as planned here?
9. **Who opens CL PRs?** This repo doesn't post to GitHub. For template rows,
   does a curator open the PR, or the CL repo's own agent (as in #3877)?
10. **The 13 old dataset-level CAP links in CL** (dataset 544/1157). Do we
    track their move to label-level links here?
11. **Problem values (§8).** If `class` is split into `found_by` and
    `problem`, what should the list of problems be? Today there are 15
    values, some combined.
12. **Several labels in one finding (§7).** Should `VSMC_REN / VSMC_REN+`
    stay one population, or become two populations sharing one new-term
    request?
