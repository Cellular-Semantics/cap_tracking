# cap_tracking — ontology-edit tracker
# Recipe style mirrors ~/Documents/GitHub/evidencell/justfile's preview gate.

# Setup / data hygiene
# Claude Code plugins, pinned in plugins.toml (e.g. `just cs-plugin sync`).
cs-plugin *ARGS:
    uv run cs-plugin {{ARGS}}

assign-ids:
    uv run python -m cap_tracking assign-ids

# GitHub NTR pipeline (github_issue / both rows)
gen-ntr ROW_ID:
    uv run python -m cap_tracking gen-ntr {{ROW_ID}}

preview-ntr NTR_FILE:
    uv run python -m cap_tracking preview-ntr {{NTR_FILE}}

# This repo never posts to GitHub. Copy the preview-ntr output into a new
# obophenotype/cell-ontology issue by hand, then record the issue URL (and the
# PR URL, once there is one) against the row.
mark-ntr-filed ROW_ID ISSUE_URL PR_URL="" WHO="":
    uv run python -m cap_tracking mark-ntr-filed {{ROW_ID}} {{ISSUE_URL}} {{PR_URL}} --who "{{WHO}}"

# CAP manual-edit pipeline (cap_comment / both rows)
gen-cap-note ROW_ID:
    uv run python -m cap_tracking gen-cap-note {{ROW_ID}}

mark-cap-done ROW_ID WHO="":
    uv run python -m cap_tracking mark-cap-done {{ROW_ID}} --who "{{WHO}}"

# Check filed issues' real GitHub state (open/closed) and any closing PR.
# Read-only. Omit ROW_ID to check every row with a github_ticket set.
sync-tickets ROW_ID="":
    uv run python -m cap_tracking sync-tickets {{ROW_ID}}

# Generate a formatted .xlsx review copy: Excel Table, bold frozen header,
# columns sized to content, rows font-colored by completion status
# (green=done, amber=in progress, red=untouched, grey=skip/blocked).
export-xlsx OUT="data/findings_tracker.xlsx":
    uv run python -m cap_tracking export-xlsx {{OUT}}

# Migrate the tracker into data/findings/*.yaml + data/decisions.jsonl. Reads
# the xlsx, never writes it; never overwrites an existing finding file.
import-findings:
    uv run python -m cap_tracking import-findings

# Dry run of the move to Population/WorkItem files: writes OUT (never data/)
# plus OUT/report.md of held-back rows and differences. --live reads CAP.
migrate-populations OUT="reports/population_migration" *ARGS:
    uv run python -m cap_tracking migrate-populations {{OUT}} {{ARGS}}

# Read-only: list every finding, or print one row's assembled current state
# (data/findings/{row_id}.yaml combined with its decisions.jsonl history).
findings ROW_ID="":
    uv run python -m cap_tracking findings {{ROW_ID}}

# Check findings against live CAP/GitHub. Refreshes cached facts straight
# away; writes reports/cap_sync/{date}_proposals.jsonl for anything needing
# a person. Live network reads, paced -- don't run two at once.
sync-cap *ROW_IDS:
    uv run python -m cap_tracking sync-cap {{ROW_IDS}}

# List the latest sync-cap proposals, or accept named ones:
#   just review-proposals                            # list
#   just review-proposals 055_kidney_... --who Courtney
review-proposals *ARGS:
    uv run python -m cap_tracking review-proposals {{ARGS}}

# Evidence dossiers (reports/{atlas}/evidence/{row_id}.md). Neither touches the tracker.
gen-evidence ROW_ID:
    uv run python -m cap_tracking gen-evidence {{ROW_ID}}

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

# One-off per clone: use the repo's git hooks (.githooks/), e.g. the drift check before each commit.
install-hooks:
    git config core.hooksPath .githooks

# Audit
status:
    uv run python -m cap_tracking status

status-outstanding:
    uv run python -m cap_tracking status --outstanding-only
