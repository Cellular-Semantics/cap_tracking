# cap_tracking — ontology-edit tracker
# Recipe style mirrors ~/Documents/GitHub/evidencell/justfile's preview gate.

# Setup / data hygiene
# Claude Code plugins, pinned in plugins.toml (e.g. `just cs-plugin sync`).
cs-plugin *ARGS:
    uv run cs-plugin {{ARGS}}


# GitHub NTR pipeline (github_issue / both rows)
gen-ntr ROW_ID *ARGS:
    uv run python -m cap_tracking gen-ntr {{ROW_ID}} {{ARGS}}

preview-ntr NTR_FILE:
    uv run python -m cap_tracking preview-ntr {{NTR_FILE}}

# This repo never posts to GitHub. Copy the preview-ntr output into a new
# obophenotype/cell-ontology issue by hand, then record the issue URL (and the
# PR URL, once there is one) against the row.
#   just mark-ntr-filed ROW_ID ISSUE_URL [PR_URL] --who "Your name"
mark-ntr-filed *ARGS:
    uv run python -m cap_tracking mark-ntr-filed {{ARGS}}

# A CL issue (filed by hand) that changes existing terms a population needed:
#   just add-cl-change 055_kidney_vsmc-ren <issue link> [<PR link>] --who Courtney --reason "..."
add-cl-change *ARGS:
    uv run python -m cap_tracking add-cl-change {{ARGS}}

# A label already tracked as a mapping fix needs a new CL term too: add a new_term item on its population:
#   just add-new-term 131_ocular-surface_epi-tac --who Maria --reason "..." [--assign Maria]
add-new-term *ARGS:
    uv run python -m cap_tracking add-new-term {{ARGS}}

# How a work item is acted on, when its kind's default is wrong:
#   just set-route 023_ocular-surface_limbus-epi github_issue --who Maria --reason "..."
#   (routes: cap_comment, github_issue, both, skip, blocked)
set-route *ARGS:
    uv run python -m cap_tracking set-route {{ARGS}}

# Withdraw a work item's proposed CL term (e.g. a stale one from the spreadsheet):
#   just reject-proposal 023_ocular-surface_limbus-epi --who Maria --reason "..."
reject-proposal *ARGS:
    uv run python -m cap_tracking reject-proposal {{ARGS}}

# Record a proposed CL term for a work item (e.g. from its mapping-check); the name comes from OLS4:
#   just accept-proposal 022_ocular-surface_epi-pmc CL:0000575 --who Maria --reason "..."
accept-proposal *ARGS:
    uv run python -m cap_tracking accept-proposal {{ARGS}}

# Retire a work item that needs no further action and has no replacement
# (to replace it with new items, use `accept ... --replaces` instead):
#   just retire 022_ocular-surface_epi-tdc-pmc-new-term --who Maria --reason "..."
retire *ARGS:
    uv run python -m cap_tracking retire {{ARGS}}

# Who is working on a work item (shown on the dashboard):
#   just assign 118_gut_tuft-cells --to Maria            # taking it yourself
#   just assign 118_gut_tuft-cells --to Maria --who Courtney   # handing it on
#   just assign 118_gut_tuft-cells --unassign --who Maria
assign *ARGS:
    uv run python -m cap_tracking assign {{ARGS}}

# Ranking the to-do list (src/cap_tracking/ranking.py):
#   just set-priority 118_gut_tuft-cells high --who Courtney --reason "..."
#   just focus list
#   just focus add fibroblast --cl CL:0000057 --who Courtney --reason "..."
#   just focus add kidney --atlas kidney --who Courtney --reason "..."
#   just focus remove kidney --who Courtney
#   just set-organoid heoca-lung-organoid yes
set-priority *ARGS:
    uv run python -m cap_tracking set-priority {{ARGS}}

focus *ARGS:
    uv run python -m cap_tracking focus {{ARGS}}

set-organoid *ARGS:
    uv run python -m cap_tracking set-organoid {{ARGS}}

# CAP manual-edit pipeline (cap_comment / both rows)
gen-cap-note ROW_ID *ARGS:
    uv run python -m cap_tracking gen-cap-note {{ROW_ID}} {{ARGS}}

#   just mark-cap-done ROW_ID --who "Your name"
mark-cap-done *ARGS:
    uv run python -m cap_tracking mark-cap-done {{ARGS}}

# Check filed issues' real GitHub state (open/closed) and any closing PR.
# Updates the work item's new_term_request. Omit ROW_ID to check every filed issue.
sync-tickets ROW_ID="":
    uv run python -m cap_tracking sync-tickets {{ROW_ID}}



# Read-only: list every finding, or print one row's assembled current state
# (its work item, population and atlas, combined with its decisions.jsonl history).
findings ROW_ID="":
    uv run python -m cap_tracking findings {{ROW_ID}}

# Check populations and work items against live CAP/GitHub. Refreshes cached
# facts straight away; writes reports/cap_sync/{date}_proposals.jsonl for anything needing
# a person. Live network reads, paced -- don't run two at once.
sync-cap *ROW_IDS:
    uv run python -m cap_tracking sync-cap {{ROW_IDS}}

# Changes in CL a person should review (what the weekly CL scan's issue lists):
#   just cl-review                                   # list
#   just cl-review CL:1000347 --who Courtney --outcome keep --reason "..."
cl-review *ARGS:
    uv run python -m cap_tracking cl-review {{ARGS}}

# List the latest sync-cap proposals, or accept named ones:
#   just review-proposals                            # list
#   just review-proposals 055_kidney_... --who Courtney
review-proposals *ARGS:
    uv run python -m cap_tracking review-proposals {{ARGS}}

# Evidence dossiers (reports/{atlas}/evidence/{row_id}.md). Neither touches the tracker.
gen-evidence ROW_ID:
    uv run python -m cap_tracking gen-evidence {{ROW_ID}}

# Evidence from the Atlas-reporter project, for an atlas not on CAP (the reproductive atlas):
#   just atlas-reporter 078_human-reproductive-system-cell-atlas_glandular-epithelial-cell-of-endometrial
#   just atlas-reporter ROW_ID --commit 52cb43d   # repeat a pull at an earlier commit
atlas-reporter *ARGS:
    uv run python -m cap_tracking atlas-reporter {{ARGS}}

evidence *ARGS:
    uv run python -m cap_tracking evidence {{ARGS}}

# Accept triage candidates: each becomes a population and a work item, with
# CAP's facts pulled live. Without --yes it only shows what it would write.
#   just accept reports/triage/2026-11-18_hgca.candidates.tsv T009 T011
#   just accept reports/triage/2026-11-18_hgca.candidates.tsv T009 --yes --who Courtney --reason "..."
accept *ARGS:
    uv run python -m cap_tracking accept {{ARGS}}

# Triage (step 1): labels of CAP datasets with cheap signals. Never touches the tracker.
triage-labels *ARGS:
    uv run python -m cap_tracking triage-labels {{ARGS}}

# Coverage sweep: how many HCA cell sets on CAP have an exact CL term
# (src/cap_tracking/coverage.py; the coverage-judge skill does the judging).
#   just coverage-sweep                       # every HCA atlas
#   just coverage-sweep --new-atlas 1035=breast
#   just coverage-judge reports/coverage/raw/<date>_to_judge.tsv --who Claude
coverage-sweep *ARGS:
    uv run python -m cap_tracking coverage-sweep {{ARGS}}

coverage-judge *ARGS:
    uv run python -m cap_tracking coverage-judge {{ARGS}}

# Schema-derived files: Pydantic models, JSON Schema, vocab.py and the
# generated tables in skill files. Run after any change to src/cap_tracking/schemas/.
generate:
    uv run python -m cap_tracking generate

# Fail if anything generated is out of date (the pre-commit hook and CI run this).
generate-check:
    uv run python -m cap_tracking generate --check

# Format and fact checks (schemas; CL ids in OLS4; decisions append-only).
#   just check                      # every tracker file
#   just check --since origin/main  # what this branch changed (what CI runs)
#   just check --no-facts           # format only, no network
check *ARGS:
    uv run python -m cap_tracking check {{ARGS}}

# GitHub says your pull request has conflicts (usually decisions.jsonl, when
# someone else's decisions reached main first): bring main in, keep every
# decision from both sides, commit the merge, run CI's checks. Never pushes;
# any other conflicting file is left to you.
#   just update-branch
update-branch *ARGS:
    uv run python -m cap_tracking update-branch {{ARGS}}

# One-off per clone: use the repo's git hooks (.githooks/), e.g. the drift check before each commit.
install-hooks:
    git config core.hooksPath .githooks

# Audit
status:
    uv run python -m cap_tracking status

status-outstanding:
    uv run python -m cap_tracking status --outstanding-only
