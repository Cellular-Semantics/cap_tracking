"""The flat row shape findings_store.get_row() returns, and the route groups."""

from __future__ import annotations

from cap_tracking.generated import vocab

FIELDNAMES = [
    "row_id",
    "atlas",
    "project_id",
    "dataset_ids",
    "label",
    "n_cells",
    "current_cl_id",
    "current_cl_term",
    "proposed_cl_id",
    "proposed_cl_term",
    "class",
    "action_route",
    "issue_template",
    "github_issue_status",
    "comment_status",
    "evidence",
    "markers",
    "canonical_markers",
    "marker_source",
    "rationale",
    "synonyms",
    "ontology_assessment",
    "labelset_name",
    "dataset_name",
    "project_name",
    "project_version",
    "publication_date",
    "cap_url",
    "source_tags",
    "feedback_filed",
    "feedback_scope",
    "section_ref",
    "notes",
    "github_ticket",
    "github_issue_state",
    "closing_pr",
    "assigned_to",
    "assigned_since",
    "atlas_id",
    "kind",
    "created",
    "n_labels",
    "priority",
]

# Allowed values come from the LinkML schemas via generated/vocab.py; edit the
# schema and run `just generate`, never these lines.

# action_route values that require a GitHub NTR issue
GITHUB_ROUTES = set(vocab.NEEDS_GITHUB_ISSUE)
# action_route values that require a manual CAP-website edit
CAP_ROUTES = set(vocab.NEEDS_CAP_EDIT)
