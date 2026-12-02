# Two questions to settle before migrating to Population/WorkItem

**Status: both resolved.** This was a pre-read for the team on the two
questions from `docs/tracking_spec.md` section 9 (Q11, Q12) that blocked
writing a one-time migration of `data/findings/*.yaml` into the new
`population.yaml`/`work_item.yaml` schemas. Both are now decided and
reflected in the schemas themselves; the options below are kept as the
record of why, not as still-open choices. Everything else in section 9
remains open but doesn't block the migration.

## Q11: What should the `problem` enum's values be?

**Decision: full split (option 2).** `problem` now carries only the seven
genuinely problem-shaped values; the five status-shaped ones moved to a
new `WorkItemStatus` enum, kept as a separate `status` slot on `WorkItem`.
Reflected in `schemas/work_item.yaml`'s `Problem`/`WorkItemStatus` enums.

Today's `class` field (`FindingClass`, in `schemas/finding.yaml`) has 14
permissible values that mix two different things: *where a finding came
from* (now `found_by` in the new schema) and *what's actually wrong* (now
`problem`). The new schema currently carries all 14 over unsplit, as a
placeholder, which doesn't actually fix anything yet. Sorting them:

| Value | What it really is |
|---|---|
| `new-term-requested-by-curators` | origin → `found_by: curators_term_list` |
| `new-term-found-here` | origin → `found_by` (triage / paper / by_hand, depending on the row) |
| `under-specific` | a real problem |
| `mis-mapping` | a real problem |
| `annotation-defect` | a real problem |
| `internal-inconsistency` | a real problem |
| `needs-disambiguation` | a real problem |
| `new-term-needed` | a real problem |
| `correct-mapping-but-annotation-defect` | a *compound* of two problems at once |
| `needs-resolution-before-mapping` | reads more like a **status** than a problem |
| `unresolved` | reads more like a **status** |
| `interim-mapping-available` | reads more like a **status** |
| `new-term-proposal-needs-work` | reads more like a **status** of an in-flight work item |
| `new-term-rejected` | this is a **decision outcome**, not a problem with the mapping at all |

That last group (five values) is the real question. If they stay in
`problem`, the new schema keeps exactly the same kind of mixing
`tracking_spec.md` is trying to get away from — just moved into a
different enum. The alternative is that some of these become states a
`WorkItem` or a `Decision` can be in, not a type of problem.

**Options:**
1. **Minimal split** — move only the two clear origin values to
   `found_by`, keep all 12 others in `problem` as-is. Fastest, but leaves
   the status-shaped values sitting where they don't belong.
2. **Full split** — `problem` keeps only genuinely problem-shaped values
   (`under-specific`, `mis-mapping`, `annotation-defect`,
   `internal-inconsistency`, `needs-disambiguation`, `new-term-needed`,
   and the compound one, however it's represented); the status-shaped
   ones become a work item **status** field instead (open / in-progress /
   proposal-needs-work / rejected / resolved-interim), separate from both
   `found_by` and `problem`. Matches the model more cleanly, but is a
   three-way split instead of two, and needs one more enum built.
3. Something between the two, decided case by case.

No recommendation forced here — this is a content decision about what the
team actually means by these words, not a structural one.

## Q12: One population per distinct label, or bundled by judgment call?

**Decision: option 2.** One population per distinct `label_name` by
default; bundling several into one population is now the deliberate
exception, and requires a `bundle_reason` on `Population` (checked in
code, the same way `Decision`'s conditionally-required fields already
are -- see `schemas/population.yaml`).

This is the one directly tied to the DB4a/DB4b and ON-SAC/OFF-SAC fix
from this week. Two real, opposite precedents already exist in the data:

- `VSMC_REN / VSMC_REN+` (kidney) — two labels, kept as one finding,
  apparently correctly (they're the same underlying population, split
  only by a technical/annotation nuance).
- `DB4a` / `DB4b` and `ON-SAC` / `OFF-SAC` (retina) — two labels, bundled
  into one finding, **incorrectly** — two genuinely distinct clusters
  that needed two separate new-term requests, caught only by chance
  cross-referencing the original `findings.tsv` export.

Nothing in today's schema — or in the new `population.yaml` as currently
written — tells these two cases apart. A `PopulationLabel` list with two
different `label_name`s looks identical whether the bundling is right or
wrong.

**Options:**
1. **Keep bundling as a judgment call** (what's built today) — a
   population's `labels` can name more than one distinct label_name, full
   stop, same as now. Cheapest, but repeats the exact failure mode that
   produced this week's bug; a future wrong bundle is caught the same
   way this one was — by chance.
2. **Default to one population per distinct `label_name`.** A population
   bundling several labels becomes the deliberate exception, recorded as
   an explicit decision (e.g. a `merge_populations` action, mirroring how
   `decisions.jsonl` already requires a reason for everything else), not
   the silent default. This is what the DB4a/DB4b fix amounts to in
   practice: four labels, four populations. Matches this week's real
   precedent most directly.
3. **Hybrid** — bundle only when CAP's own labelset metadata already
   groups the labels (not just similar names), otherwise one population
   per label.

**My read:** option 2 matches what we already did by hand this week, and
turns "is this really one population or two" into a question the schema
asks explicitly (a decision with a reason) rather than something nobody
notices until someone cross-references an old TSV. But this is a product
call about how populations should work day to day, not purely a technical
one — worth the team's own view before it's locked into a migration
script.

## What happens next

With both decided, the next step is a one-time migration script: read
`data/findings/*.yaml` + `data/decisions.jsonl`, write out
`Population`/`WorkItem` instances in the new shape -- splitting any
bundled finding into separate populations unless a real `bundle_reason`
applies, and sorting each old `class` value into `problem` or `status`
per the split above -- reviewed before anything downstream (the CLI, the
dashboard, `cap_sync.py`) is pointed at it. See `docs/tracking_spec.md`
section 9 for the rest of the open questions, which don't block this
migration.
