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
mark-ntr-filed ROW_ID ISSUE_URL PR_URL="":
    uv run python -m cap_tracking mark-ntr-filed {{ROW_ID}} {{ISSUE_URL}} {{PR_URL}}

# CAP manual-edit pipeline (cap_comment / both rows)
gen-cap-note ROW_ID:
    uv run python -m cap_tracking gen-cap-note {{ROW_ID}}

mark-cap-done ROW_ID:
    uv run python -m cap_tracking mark-cap-done {{ROW_ID}}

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

# Read-only: list every finding, or print one row's assembled current state
# (data/findings/{row_id}.yaml combined with its decisions.jsonl history).
findings ROW_ID="":
    uv run python -m cap_tracking findings {{ROW_ID}}

# Evidence dossiers (reports/{atlas}/evidence/{row_id}.md). Neither touches the tracker.
gen-evidence ROW_ID:
    uv run python -m cap_tracking gen-evidence {{ROW_ID}}

evidence *ARGS:
    uv run python -m cap_tracking evidence {{ARGS}}

# Triage (step 1): labels of CAP datasets with cheap signals. Never touches the tracker.
triage-labels *ARGS:
    uv run python -m cap_tracking triage-labels {{ARGS}}

# Audit
status:
    uv run python -m cap_tracking status

status-outstanding:
    uv run python -m cap_tracking status --outstanding-only
