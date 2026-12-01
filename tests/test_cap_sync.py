"""cap_sync tested against a fake Cap (no network): resolve()/snapshot()/
feedback() return canned data in the real shapes resolve_dataset.py and
cap-client produce, so sync_finding's branching is verified without
touching CAP."""

from datetime import date
from pathlib import Path

from cap_tracking import cap_sync, decisions, findings, findings_store, gh_sync

ROW = "055_kidney_vsmc-ren-vsmc-ren"


class FakeCap:
    def __init__(self, resolves: dict, snapshots: dict, feedbacks: dict | None = None):
        self._resolves, self._snapshots, self._feedbacks = resolves, snapshots, feedbacks or {}

    def resolve(self, project, dataset):
        return self._resolves[dataset]

    def snapshot(self, dataset):
        return self._snapshots[dataset]

    def feedback(self, project, dataset):
        return self._feedbacks.get(dataset, {})


def snap(labels: dict) -> dict:
    """labels: {(labelset, name): {"id": ..., "ontology_term_id": ..., "count": ...}}"""
    return {"labels": labels}


def finding_with(cap_links: list[dict], **extra) -> dict:
    return {"row_id": ROW, "atlas": "Kidney", "cap_links": cap_links, "created": "2026-11-27", **extra}


def write(tmp_path: Path, fields: dict) -> Path:
    findings_dir = tmp_path / "findings"
    findings.write(fields, findings_dir)
    return findings_dir


def test_current_cl_id_refreshes_when_the_term_changed(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links, current_cl_id="CL:OLD"))
    cap = FakeCap(
        resolves={"10": {"status": "current"}},
        snapshots={"10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:NEW", "count": 50}})},
    )
    result = cap_sync.sync_finding(cap, ROW, fd)
    assert result["refresh"]["current_cl_id"] == "CL:NEW"
    assert result["proposals"] == []
    assert result["flags"] == []


def test_disagreeing_links_are_flagged_not_guessed(tmp_path):
    links = [
        {"label_name": "A", "project_id": "1", "dataset_id": "10", "label_id": "100"},
        {"label_name": "B", "project_id": "1", "dataset_id": "11", "label_id": "101"},
    ]
    fd = write(tmp_path, finding_with(links))
    cap = FakeCap(
        resolves={"10": {"status": "current"}, "11": {"status": "current"}},
        snapshots={
            "10": snap({("author_cell_type", "A"): {"id": "100", "ontology_term_id": "CL:0001"}}),
            "11": snap({("author_cell_type", "B"): {"id": "101", "ontology_term_id": "CL:0002"}}),
        },
    )
    result = cap_sync.sync_finding(cap, ROW, fd)
    assert "current_cl_id" not in result["refresh"]
    assert any("disagree" in f for f in result["flags"])


def test_superseded_dataset_auto_relinks(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links))
    cap = FakeCap(
        resolves={"10": {"status": "superseded", "current_project": "2", "current_dataset": "20"}},
        snapshots={
            "10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:0001"}}),
            "20": snap({("author_cell_type", "L"): {"id": "200", "ontology_term_id": "CL:0001"}}),
        },
    )
    result = cap_sync.sync_finding(cap, ROW, fd)
    new_link = result["refresh"]["cap_links"][0]
    assert (new_link["project_id"], new_link["dataset_id"], new_link["label_id"]) == ("2", "20", "200")
    assert any("out of date" in f for f in result["flags"])


def test_superseded_with_no_matching_current_label_is_flagged_only(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links))
    cap = FakeCap(
        resolves={"10": {"status": "superseded", "current_project": "2", "current_dataset": "20"}},
        snapshots={
            "10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:0001"}}),
            "20": snap({}),  # no label named "L" in the current dataset
        },
    )
    result = cap_sync.sync_finding(cap, ROW, fd)
    assert "cap_links" not in result["refresh"]
    assert any("no matching label" in f or "no label named" in f for f in result["flags"])


def test_fully_applied_proposes_mark_cap_done(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links))
    dp = tmp_path / "decisions.jsonl"
    findings_store.append_decision({"row_id": ROW, "date": "2026-11-05", "who": "Courtney", "action": "set_route",
                                     "route": "cap_comment", "reason": "x"}, fd, dp)
    findings_store.append_decision({"row_id": ROW, "date": "2026-11-05", "who": "Courtney", "action": "accept_proposal",
                                     "proposed_cl_id": "CL:NEW", "reason": "x"}, fd, dp)
    cap = FakeCap(
        resolves={"10": {"status": "current"}},
        snapshots={"10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:NEW"}})},
    )
    result = cap_sync.sync_finding(cap, ROW, fd, dp)
    proposals = result["proposals"]
    assert len(proposals) == 1 and proposals[0]["action"] == "mark_cap_done"
    assert proposals[0]["row_id"] == ROW and "who" in proposals[0]


def test_partial_application_is_flagged_not_proposed(tmp_path):
    links = [
        {"label_name": "A", "project_id": "1", "dataset_id": "10", "label_id": "100"},
        {"label_name": "B", "project_id": "1", "dataset_id": "11", "label_id": "101"},
    ]
    fd = write(tmp_path, finding_with(links))
    dp = tmp_path / "decisions.jsonl"
    findings_store.append_decision({"row_id": ROW, "date": "2026-11-05", "who": "Courtney", "action": "set_route",
                                     "route": "cap_comment", "reason": "x"}, fd, dp)
    findings_store.append_decision({"row_id": ROW, "date": "2026-11-05", "who": "Courtney", "action": "accept_proposal",
                                     "proposed_cl_id": "CL:NEW", "reason": "x"}, fd, dp)
    cap = FakeCap(
        resolves={"10": {"status": "current"}, "11": {"status": "current"}},
        snapshots={
            "10": snap({("author_cell_type", "A"): {"id": "100", "ontology_term_id": "CL:NEW"}}),
            "11": snap({("author_cell_type", "B"): {"id": "101", "ontology_term_id": "CL:OLD"}}),
        },
    )
    result = cap_sync.sync_finding(cap, ROW, fd, dp)
    assert result["proposals"] == []
    assert any("applied on 1 of 2" in f for f in result["flags"])


def test_error_status_is_flagged(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links))
    cap = FakeCap(resolves={"10": {"status": "error", "note": "boom"}}, snapshots={})
    result = cap_sync.sync_finding(cap, ROW, fd)
    assert result["refresh"] == {} and result["proposals"] == []
    assert any("boom" in f for f in result["flags"])


def test_feedback_is_refreshed_onto_the_cap_link(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links))
    cap = FakeCap(
        resolves={"10": {"status": "current"}},
        snapshots={"10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:0001"}})},
        feedbacks={"10": {"100": [{"type": "refine", "created_at": "2026-11-05", "user": {"displayName": "Maria"},
                                   "changes": [{"attribute": "ontologyTermId", "to": "CL:9999"}], "comment": ""}]}},
    )
    result = cap_sync.sync_finding(cap, ROW, fd)
    new_link = result["refresh"]["cap_links"][0]
    assert new_link["feedback"] == [{"fb_type": "refine", "fb_date": "2026-11-05", "fb_author": "Maria",
                                     "fb_to_term_ids": ["CL:9999"], "fb_comment": ""}]


def test_feedback_proposing_something_else_is_flagged(tmp_path):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links))
    dp = tmp_path / "decisions.jsonl"
    findings_store.append_decision({"row_id": ROW, "date": "2026-11-05", "who": "Courtney", "action": "set_route",
                                     "route": "cap_comment", "reason": "x"}, fd, dp)
    findings_store.append_decision({"row_id": ROW, "date": "2026-11-05", "who": "Courtney", "action": "accept_proposal",
                                     "proposed_cl_id": "CL:OURS", "reason": "x"}, fd, dp)
    cap = FakeCap(
        resolves={"10": {"status": "current"}},
        snapshots={"10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:OLD"}})},
        feedbacks={"10": {"100": [{"type": "refine", "created_at": "2026-11-05", "user": {"displayName": "Maria"},
                                   "changes": [{"attribute": "ontologyTermId", "to": "CL:DIFFERENT"}], "comment": ""}]}},
    )
    result = cap_sync.sync_finding(cap, ROW, fd, dp)
    assert any("CL:DIFFERENT" in f and "not the current proposal" in f for f in result["flags"])


def test_run_writes_proposals_file_and_report(tmp_path, monkeypatch):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links, current_cl_id="CL:OLD"))
    cap = FakeCap(
        resolves={"10": {"status": "current"}},
        snapshots={"10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:NEW"}})},
    )
    monkeypatch.setattr(cap_sync, "load_resolver", lambda: None)
    monkeypatch.setattr(cap_sync, "Cap", lambda rd: cap)
    results = cap_sync.run(findings_dir=fd)
    assert results[ROW]["refresh"]["current_cl_id"] == "CL:NEW"
    f = findings.parse(findings.finding_path(ROW, fd).read_text())
    assert f.fields["current_cl_id"] == "CL:NEW"  # actually written, not just returned

    report = cap_sync.render_report(results)
    assert "1 findings checked" in report and "1 refreshed" in report
    out = cap_sync.write_proposals(results, tmp_path / "reports")
    assert out.exists()


def test_last_synced_is_written_every_check_but_not_counted_as_refreshed(tmp_path, monkeypatch):
    links = [{"label_name": "L", "project_id": "1", "dataset_id": "10", "label_id": "100"}]
    fd = write(tmp_path, finding_with(links, current_cl_id="CL:SAME"))
    cap = FakeCap(
        resolves={"10": {"status": "current"}},
        snapshots={"10": snap({("author_cell_type", "L"): {"id": "100", "ontology_term_id": "CL:SAME"}})},
    )
    monkeypatch.setattr(cap_sync, "load_resolver", lambda: None)
    monkeypatch.setattr(cap_sync, "Cap", lambda rd: cap)
    dp = tmp_path / "decisions.jsonl"
    results = cap_sync.run(findings_dir=fd, decisions_path=dp)
    assert results[ROW]["refresh"] == {"last_synced": date.today().isoformat()}
    report = cap_sync.render_report(results)
    assert "1 findings checked" in report and "0 refreshed" in report
    f = findings.parse(findings.finding_path(ROW, fd).read_text())
    assert f.fields["last_synced"] == date.today().isoformat()


def test_run_skips_findings_with_no_resolved_cap_link(tmp_path, monkeypatch):
    no_link = write(tmp_path, {"row_id": "x_1", "atlas": "A", "cap_links": [{"label_name": "L"}], "created": "2026-11-27"})
    monkeypatch.setattr(cap_sync, "load_resolver", lambda: None)
    monkeypatch.setattr(cap_sync, "Cap", lambda rd: FakeCap(resolves={}, snapshots={}))
    results = cap_sync.run(findings_dir=no_link)
    assert results == {}


ISSUE_URL = "https://github.com/obophenotype/cell-ontology/issues/9999"


def file_ntr(fd, dp, row_id=ROW, issue_url=ISSUE_URL):
    """github_ticket isn't a Finding field -- it comes from the latest
    file_ntr decision's issue_url (findings_store.get_row)."""
    findings_store.append_decision({"row_id": row_id, "date": "2026-11-05", "who": "Courtney",
                                     "action": "file_ntr", "issue_url": issue_url, "reason": "x"}, fd, dp)


def test_sync_github_issue_refreshes_when_github_disagrees(tmp_path, monkeypatch):
    fd = write(tmp_path, finding_with([{"label_name": "L"}], github_issue_state="open"))
    dp = tmp_path / "decisions.jsonl"
    file_ntr(fd, dp)
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda ticket: {"github_issue_state": "closed", "closing_pr": "https://github.com/obophenotype/cell-ontology/pull/10000"})
    result = cap_sync.sync_github_issue(ROW, fd, dp)
    assert result["refresh"] == {"github_issue_state": "closed",
                                  "closing_pr": "https://github.com/obophenotype/cell-ontology/pull/10000"}
    assert any("was cached as 'open'" in f for f in result["flags"])


def test_sync_github_issue_no_change_when_already_matches(tmp_path, monkeypatch):
    fd = write(tmp_path, finding_with([{"label_name": "L"}], github_issue_state="closed"))
    dp = tmp_path / "decisions.jsonl"
    file_ntr(fd, dp)
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda ticket: {"github_issue_state": "closed", "closing_pr": ""})
    result = cap_sync.sync_github_issue(ROW, fd, dp)
    assert result == {"refresh": {}, "proposals": [], "flags": []}


def test_sync_github_issue_skips_findings_with_no_ticket(tmp_path):
    fd = write(tmp_path, finding_with([{"label_name": "L"}]))
    dp = tmp_path / "decisions.jsonl"
    result = cap_sync.sync_github_issue(ROW, fd, dp)
    assert result == {"refresh": {}, "proposals": [], "flags": []}


def test_sync_github_issue_flags_a_failed_check(tmp_path, monkeypatch):
    fd = write(tmp_path, finding_with([{"label_name": "L"}], github_issue_state="open"))
    dp = tmp_path / "decisions.jsonl"
    file_ntr(fd, dp)
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda ticket: {})
    result = cap_sync.sync_github_issue(ROW, fd, dp)
    assert result["refresh"] == {}
    assert any("GitHub check failed" in f for f in result["flags"])


def test_run_also_refreshes_github_issue_state_for_findings_with_no_cap_link(tmp_path, monkeypatch):
    fd = write(tmp_path, {"row_id": ROW, "atlas": "Kidney", "cap_links": [{"label_name": "L"}],
                          "github_issue_state": "open", "created": "2026-11-27"})
    dp = tmp_path / "decisions.jsonl"
    file_ntr(fd, dp)
    monkeypatch.setattr(cap_sync, "load_resolver", lambda: None)
    monkeypatch.setattr(cap_sync, "Cap", lambda rd: FakeCap(resolves={}, snapshots={}))
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda ticket: {"github_issue_state": "closed", "closing_pr": ""})
    results = cap_sync.run(findings_dir=fd, decisions_path=dp)
    refresh = results[ROW]["refresh"]
    assert refresh["github_issue_state"] == "closed"
    assert refresh["last_synced"] == date.today().isoformat()
    f = findings.parse(findings.finding_path(ROW, fd).read_text())
    assert f.fields["github_issue_state"] == "closed"
    assert f.fields["last_synced"] == date.today().isoformat()
