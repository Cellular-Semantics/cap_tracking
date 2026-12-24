"""The audit report: which bucket each row lands in (src/cap_tracking/status.py)."""

from cap_tracking import status


def rowdict(**fields) -> dict:
    return {"row_id": "200_kidney_vsmc-ren", "action_route": "github_issue",
            "github_issue_status": "not_started", "comment_status": "not_started", **fields}


def classify(**fields) -> tuple[str, list[str]]:
    warnings: list[str] = []
    return status.classify(rowdict(**fields), warnings), warnings


TICKET = "https://github.com/obophenotype/cell-ontology/issues/1"


def test_a_merged_ntr_is_done_not_outstanding():
    # get_row reports a closed issue as "done", not "filed".
    assert classify(github_issue_status="done", github_ticket=TICKET) == ("done", [])


def test_an_open_ntr_is_done_too_because_filing_ends_our_work():
    assert classify(github_issue_status="filed", github_ticket=TICKET) == ("done", [])


def test_an_undrafted_ntr_is_outstanding():
    assert classify()[0] == "outstanding"


def test_a_filed_ntr_without_a_ticket_is_flagged():
    bucket, warnings = classify(github_issue_status="done")
    assert bucket == "outstanding" and "github_ticket is empty" in warnings[0]


def test_a_both_row_needs_the_cap_edit_as_well_as_the_ntr():
    assert classify(action_route="both", github_issue_status="done",
                    github_ticket=TICKET)[0] == "outstanding"
    assert classify(action_route="both", github_issue_status="done",
                    github_ticket=TICKET, comment_status="done")[0] == "done"


def test_the_route_state_line_names_the_merged_issue():
    line = status._route_state(rowdict(github_issue_status="done", github_ticket=TICKET,
                                       github_issue_state="closed", closing_pr="pr"))
    assert "status=done" in line and "[github:closed]" in line and "closed_by=pr" in line


def test_a_request_cl_closed_without_adding_the_term_needs_a_decision():
    rejected = dict(github_issue_status="filed", github_ticket=TICKET, github_issue_state="closed",
                    github_issue_close_reason="not_planned")
    assert classify(**rejected) == ("needs_decision", [])
    assert classify(**{**rejected, "github_issue_close_reason": "completed",
                       "github_issue_status": "done"}) == ("done", [])


def test_waiting_for_a_cl_release_is_not_a_decision_to_make():
    assert classify(action_route="awaiting_release") == ("awaiting_release", [])
    assert classify(action_route="blocked") == ("needs_decision", [])
