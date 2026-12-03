# Curator guide

How to use cap_tracking day to day. You mostly ask Claude in plain words;
it runs the right command or skill for you. Every change is recorded with
your name and a reason.

## The idea in one line

**Pull → health check → triage → accept → mapping check → draft → do it by
hand on CAP or GitHub → record it.** A daily sync keeps everything current,
and the dashboard shows what's next.

## What's in the tracker

- A **work item** is one piece of work on one CAP label: either a **CAP
  edit** (fix the mapping on CAP by hand) or a **new term** (request one
  from the Cell Ontology).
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
   in the reports folder, `reports/triage/<date>_<atlas>.candidates.tsv`
   (e.g. `reports/triage/2026-11-18_hgca.candidates.tsv`). Each row is one
   label, with an id (`T001`, `T002`, …), its current and proposed CL term,
   what kind of problem it looks like, how urgent, and a short note on why.
   Labels already tracked or ruled out are listed too, so you can see they
   were checked. Nothing is added to the tracker yet. Open the file in
   Excel or any spreadsheet program to read it.
5. **Choose what to work on.** Read the list, then *"accept T009 and T011"*.
   Claude shows what it would add; confirm with your name and a reason.
   Each candidate becomes a work item, with CAP's facts pulled live.
   Anything already tracked is refused, with the existing row named.

## Do the work

6. **Check the mapping.** *"Run a mapping check on 118."* Claude finds the
   best CL term with ontology tools and writes an evidence dossier. Most
   CAP edits stop here; a new-term request needs every evidence step.
7. **Draft.** *"Draft the CAP comment for 118"* gives a checklist for the
   edit. *"Draft the NTR for 125"* gives a request ready to post.
8. **Do it by hand.** Edit the mapping on CAP, or post the request at
   [cell-ontology issues](https://github.com/obophenotype/cell-ontology/issues/new).
   The repo never edits CAP or posts to GitHub itself.
9. **Record it.**
   - `just mark-cap-done 118 "Your name"`
   - `just mark-ntr-filed 125 <issue link> "Your name"`

## What happens by itself

- **Every morning at 8am** the sync checks CAP and GitHub: new feedback,
  term changes, cell counts, republished datasets, closed issues. It never
  decides for you. When, say, CAP now shows your proposed term, it
  *suggests* marking the edit done. (This runs once the work is merged
  into `main`.)
- **Review its suggestions.** *"Review the sync proposals"*, then accept the
  ones that are right.
- **Every Monday** a scan reports any CL term in the tracker that CL has
  renamed or made obsolete.

## Reading the dashboard

- **To do** tab. Pick a status at the top, and filter by atlas, by issue
  type (CAP or CL) or sort easiest first.
  - **To do** has two parts. *Needs a decision by curator*: a person must
    decide (blocked work, feedback from outside the team, a check that
    disagrees with the tracker). *Ready to draft*: Claude can prepare the
    CAP note or NTR; you review it before anything goes out.
  - **Waiting**: filed; nothing to do until the CL maintainers act.
  - **Done**: posted, merged, or decided not needed.
- **Details** on any row shows its CAP labels, community feedback (with a
  link to the CAP feedback page), decisions and dossier.
- **Progress** tab: how far each atlas has got.
- The dashboard only reads. To change anything, use the steps above.

## Safety checks you don't need to run

Checks run automatically on every edit Claude makes, every commit and every
pull request. They stop a made-up or mistyped CL term, a broken record, or
a change to a past decision. If one blocks you, it says what to fix. See
"Hooks and checks" in the README.

## If something looks wrong

Don't edit files under `data/` by hand. Ask Claude what happened, or record
a decision that corrects it. Every past decision stays in the log.
