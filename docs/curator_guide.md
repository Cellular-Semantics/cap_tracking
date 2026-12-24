# Curator guide

How to use cap_tracking day to day. You mostly ask Claude in plain words;
it runs the right command or skill for you. Every change is recorded with
your name and a reason.

## The idea in one line

**Pull → health check → triage → accept → mapping check → draft → do it by
hand on CAP or GitHub → record it.** A daily sync keeps everything current,
and the dashboard shows what's next.

## What's in the tracker

- A **work item** is one piece of work on one CAP label: a **CAP edit**
  (fix the mapping on CAP by hand), a **new term** (request one from the
  Cell Ontology), or a **CL change** (ask CL to fix existing terms, such as
  where they sit in the hierarchy).
- A **population** holds what CAP says about the label: its current term,
  markers, cell counts and community feedback.
- A **decision** records who did or decided what, when and why. Decisions
  are never edited or deleted.

## Start of a session

1. **Get the latest.** Pull from `main`. The dashboard shows a red warning if
   your copy is behind.
2. **Health check.** Ask Claude to *"process findings"*. It checks every
   record, refreshes filed CL issues from GitHub, and shows the status report.
3. **Open the dashboard** to see what's waiting.

## Find new work

4. **Sweep an atlas.** *"Triage the kidney atlas."* Claude checks every
   label using cheap evidence and writes a list of candidates: a TSV file
   in the reports folder, `reports/triage/<date>_<atlas>.candidates.tsv`.
   Nothing is added to the tracker yet.
5. **Choose what to work on.** Read the list, then *"accept T009 and T011"*.
   Claude shows what it would add; confirm with your name and a reason.
   Each candidate becomes a work item, with CAP's facts pulled live. Its
   number comes from your own range (Courtney 200–499, Maria 500–799), so
   two of you can't give out the same number. Still, commit and push new
   work items soon after accepting them.
   Anything already tracked is refused, with the existing row named.

## Do the work

**Take it first.** So the team can see who's on what, put your name on a
work item before you start: **Assign to me** in its Details on the
dashboard, *"assign 118 to me"* to Claude, or
`just assign 118_gut_tuft-cells --to Maria`. To hand it on, add who's
handing it over: `--to Courtney --who Maria`. To let it go:
`just assign 118_gut_tuft-cells --unassign --who Maria`. Each change is
recorded as a decision.

6. **Check the mapping.** *"Run a mapping check on 118."* Claude finds the
   best CL term with ontology tools and writes an evidence dossier. Most
   CAP edits stop here; a new-term request needs every evidence step.
7. **Draft.** *"Draft the CAP comment for 118"* gives a checklist for the
   edit. *"Draft the NTR for 125"* gives a request ready to post.
8. **Do it by hand.** Edit the mapping on CAP, or post the request at
   [cell-ontology issues](https://github.com/obophenotype/cell-ontology/issues/new).
   The repo never edits CAP or posts to GitHub itself.
9. **Record it.**
   - `just mark-cap-done 118 --who "Your name"`
   - `just mark-ntr-filed 125 <issue link> --who "Your name"`
   - A CL change: `just add-cl-change 055_kidney_vsmc-ren <issue link> --who "Your name" --reason "..."`

## What happens by itself

- **Every morning at 8am** the sync checks CAP and GitHub: new feedback,
  term changes, cell counts, republished datasets, closed issues. It never
  decides for you. When, say, CAP now shows your proposed term, it
  *suggests* marking the edit done. (This runs once the work is merged
  into `main`.)
- **Review its suggestions.** The morning sync saves them in the repo
  (`reports/cap_sync/`), so pull first. *"Review the sync proposals"*, then accept the
  ones that are right.
- **Every Monday** a scan checks every CL term in the tracker against
  OLS4, and keeps one GitHub issue (label `cl-scan`, assigned to Courtney
  and Maria) listing what a person should look at:
  - **our own proposals** with an old name, an obsolete id or two ids at
    once: fix them with `accept-proposal` or `reject-proposal`;
  - **released**: a term we were waiting for is now in a CL release, so a
    work item waiting for it (route `awaiting_release`) can move: set its
    route back and file the CAP edit;
  - **CAP uses an obsolete id**;
  - **CAP shows a different name from CL's**: CL renamed the term (sometimes
    narrowing it, as "colonocyte" became "crypt top colonocyte") or CAP
    holds another term's name. Check the label still fits.

  The issue is edited each week, gets a comment only when something new
  appears, and closes when nothing is left. Ticking it does nothing: record
  each review in the tracker, with who and why:

  ```sh
  just cl-review                      # what needs review now
  just cl-review CL:1000347 --who Courtney --outcome keep --reason "Crypt-top colonocytes; still fits"
  ```

  `--outcome` is `keep` (fine as it is), `fixed` (you've changed what
  needed changing) or `follow_up` (needs a work item or a CAP edit; say
  which). If CL renames the term again, it comes back for review.

## Measuring coverage

How many cell sets in the HCA atlases on CAP have an exact CL term. Run it
after a batch of CAP edits lands, or monthly:

1. *"Run the coverage sweep"*: `just coverage-sweep` reads every HCA
   dataset on CAP, keeps every judgement whose CAP term hasn't changed, and
   lists the rest in `reports/coverage/raw/<date>_to_judge.tsv`.
2. *"Judge the coverage list"*: the `coverage-judge` skill judges each new
   or changed cell set (exact, better term exists, needs a new term, or
   not a single type), then records them with `just coverage-judge`.
3. Commit `data/coverage/` and `data/coverage_snapshots/`. The dashboard
   shows the new counts and the trend.

Judgements are step 2 (labels taken at face value) and say who made them.
Every *better term exists* is a cheap mapping fix: a candidate for `just
accept`.

## Reading the dashboard

- **To do** tab. Pick a status at the top, and filter by atlas, by issue
  type (CAP or CL), or by **who it's assigned to** (or *Nobody*). An
  orange name badge shows who has taken a work item.
  - **To do** has two parts. *Needs a decision by curator*: a person must
    decide (blocked work, feedback from outside the team, a check that
    disagrees with the tracker). *Ready to draft*: Claude can prepare the
    CAP note or NTR; you review it before anything goes out.
  - **Waiting**: filed; nothing to do until the CL maintainers act. Also
    work items waiting for a CL release (below).
  - **Done**: posted, merged, or decided not needed. A new-term request
    counts as done only when CL closes it as completed. If CL closes it
    as *not planned* or as a *duplicate*, it moves to *Needs a decision*:
    read why on the issue, then revise and refile, follow the other
    issue, change the proposed term, or skip it.
- **Priority** sort (the default) puts quickest wins first:
  - **Tier A** is every CAP edit; **Tier B** is requests to CL (new terms,
    CL changes).
  - Within a tier: your own priority (`just set-priority <id> high --who
    "Name" --reason "..."`), then **focus areas**, then a term already
    proposed, then fewest labels to edit, then oldest.
  - Focus areas are atlases or CL cell types (with everything under them).
    Now: gut, kidney, ocular surface and fibroblasts. See them with
    `just focus list`; change them with `just focus add` / `remove`.
  - Not ranked, shown last: blocked or skipped items, and organoid atlases.
- **Blocked or waiting?** Use `blocked` only when something must be
  decided or found out first. When our part is done and the next step (a
  CAP edit, usually) needs a CL term that is merged but not yet in a CL
  release, use `awaiting_release` and name the term:
  `just set-route <id> awaiting_release --waiting-for CL:nnnnnnn --who
  "Name" --reason "..."` (the CL issue or PR URL if the term has no id
  yet). It shows under **Waiting**, not *Needs a decision*, and counts as
  *fix filed* on the progress bars. The Monday CL scan lists it as
  **released** once the term is in a release.
  - Each card says why it's where it is, e.g. *A · CAP edit · focus: Gut ·
    term ready · 1 label*. Cell counts and community feedback don't count.
- **Details** on any row shows its CAP labels, community feedback (with a
  link to the CAP feedback page), decisions and dossier.
- **Progress** tab: how far each atlas has got, and **CL coverage of HCA
  atlases on CAP**: the share of cell sets with an exact CL term, per
  atlas, from the latest coverage sweep (see below). Proposed terms count
  as soon as a work item proposes them. Organoid atlases are left out
  unless you switch the toggle off.
- The dashboard only reads, except for who is working on what: in a
  row's **Details**, pick your name, then **Assign to me**, **Hand to**
  someone, or **Unassign**. That's saved in your copy, so commit and push
  `data/decisions.jsonl` for the team to see it. To change anything else,
  use the steps above.

## Safety checks you don't need to run

Claude can sound sure about something that isn't true, for example a CL
term id written from memory. Two **anti-hallucination hooks** check every
fact that can be looked up before it reaches the tracker. You don't run
them; they run by themselves.

1. **The edit hook** runs every time Claude writes or changes a file. If
   the file holds something false, Claude is stopped straight away and
   told what to fix.
2. **The commit hook** runs every time anyone, person or Claude, saves
   work to git. It catches the same problems in files edited by hand.
   (Turn it on once per copy of the repo with `just install-hooks`.)

Both check the same things:
- **Every CL term id** (`CL:nnnnnnn`) is looked up in OLS4, which has the
  newest Cell Ontology. A made-up or mistyped id is stopped.
- **A term we propose** must not be obsolete, and its name must be the
  real one: "CL:0000057 smooth muscle cell" is stopped, because that id is
  "fibroblast".
- **A term copied from CAP** that CL has since renamed or made obsolete is
  only a warning, not a block: CAP being out of date can be the very
  problem we're recording.
- **A dossier** that points to its raw data must point to a file that exists.
- **Every record** must be well formed, and **past decisions** can't be
  changed or deleted.

The same checks run again on every pull request, and every Monday a scan
re-checks every CL term against the newest release. If OLS4 is down, the
checks warn rather than block, so work isn't held up.

What they can't do: they check facts, not judgement. Whether a term really
fits a label is still for the mapping check and for you.

## If GitHub says your pull request has conflicts

It is usually `data/decisions.jsonl`: someone else's decisions reached
`main` first, and both of you added lines at its end. Nothing clashes, but
GitHub can't tell. On your branch, run:

```sh
just update-branch
```

(or ask Claude to *"update my branch"*). It brings `main` in, keeps every
decision from both sides (main's first), commits the merge and runs the
same checks as the pull request. Then `git push`. It never pushes for you,
and if any other file conflicts it stops, changes nothing and names the
files, so a real conflict is never hidden.

## If something looks wrong

Don't edit files under `data/` by hand. Ask Claude what happened, or record
a decision that corrects it. Every past decision stays in the log.
