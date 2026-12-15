"""cap_sync against a fake CAP (no network): resolve()/snapshot()/feedback()
return canned data in the real shapes resolve_dataset.py produces, so the
refresh, proposal and flag logic is checked without touching CAP."""

import json
from pathlib import Path

import yaml

from cap_tracking import cap_sync, decisions, gh_sync, records

WI = "200_kidney_vsmc-ren"
LABEL = {"project_id": "1", "dataset_id": "10", "labelset_name": "author_cell_type", "label_id": "100",
         "label_name": "L", "current_cl_id": "CL:0000359", "cells": 50}


class FakeCap:
    def __init__(self, resolves, snapshots, feedbacks=None):
        self._resolves, self._snapshots, self._feedbacks = resolves, snapshots, feedbacks or {}

    def resolve(self, project, dataset):
        return self._resolves[dataset]

    def snapshot(self, dataset):
        return {"labels": self._snapshots[dataset]}

    def feedback(self, project, dataset):
        return self._feedbacks.get(dataset, {})


def lab(id_, name="L", term="CL:0000359", count=50, **kw):
    return {"id": id_, "name": name, "ontology_term_id": term, "count": count, **kw}


def make(tmp_path, labels=None, **item) -> Path:
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "kidney", "atlas_name": "Kidney"}, data)
    records.write("population", {"population_id": "pop-200", "atlas_id": "kidney", "labels": labels or [LABEL]}, data)
    records.write("work_item", {"work_item_id": WI, "population_id": "pop-200", "kind": "mapping_fix",
                                "created": "2026-12-03", **item}, data)
    (data / "decisions.jsonl").touch()
    return data


def pop(data):
    return yaml.safe_load(records.path_for("population", "pop-200", data).read_text())


def test_cap_facts_are_refreshed_onto_the_label(tmp_path):
    data = make(tmp_path)
    cap = FakeCap({"10": {"status": "current"}},
                  {"10": {("author_cell_type", "L"): lab("100", term="CL:0000648", count=60,
                                                         marker_genes=["REN"], canonical_marker_genes=["unknown"])}})
    res = cap_sync.run(data_dir=data, cap=cap)["pop-200"]
    [label] = pop(data)["labels"]
    assert (label["current_cl_id"], label["cells"], label["evidence_markers"]) == ("CL:0000648", 60, ["REN"])
    assert "canonical_markers" not in label  # CAP's "unknown" stores nothing
    assert any("cells: 50 -> 60" in c for c in res["refresh"])
    assert pop(data)["last_synced"]


def test_a_superseded_dataset_is_relinked_by_name_and_flagged(tmp_path):
    data = make(tmp_path)
    cap = FakeCap({"10": {"status": "superseded", "current_project": "2", "current_dataset": "20"}},
                  {"10": {("author_cell_type", "L"): lab("100")}, "20": {("author_cell_type", "L"): lab("200")}})
    res = cap_sync.run(data_dir=data, cap=cap)["pop-200"]
    [label] = pop(data)["labels"]
    assert (label["project_id"], label["dataset_id"], label["label_id"]) == ("2", "20", "200")
    assert any("out of date" in f for f in res["flags"])


def test_superseded_with_no_matching_current_label_is_flagged_only(tmp_path):
    data = make(tmp_path)
    cap = FakeCap({"10": {"status": "superseded", "current_project": "2", "current_dataset": "20"}},
                  {"10": {("author_cell_type", "L"): lab("100")}, "20": {}})
    res = cap_sync.run(data_dir=data, cap=cap)["pop-200"]
    assert pop(data)["labels"][0]["dataset_id"] == "10"
    assert any("no label named" in f for f in res["flags"])


def test_a_label_id_that_now_names_another_label_is_flagged_not_applied(tmp_path):
    data = make(tmp_path)
    cap = FakeCap({"10": {"status": "current"}}, {"10": {("author_cell_type", "M"): lab("100", name="M", count=9)}})
    res = cap_sync.run(data_dir=data, cap=cap)["pop-200"]
    assert pop(data)["labels"][0]["cells"] == 50
    assert any("CAP now calls label 100" in f for f in res["flags"])


def test_an_unresolvable_dataset_is_flagged(tmp_path):
    data = make(tmp_path)
    res = cap_sync.run(data_dir=data, cap=FakeCap({"10": {"status": "error", "note": "boom"}}, {}))["pop-200"]
    assert any("boom" in f for f in res["flags"])


def test_feedback_is_refreshed_with_its_author(tmp_path):
    data = make(tmp_path)
    fb = {"100": [{"type": "refine", "created_at": "2026-11-20T09:00", "user": {"displayName": "Maria Keays"},
                   "comment": "c", "changes": [{"attribute": "ontologyTermId", "to": "CL:0000648"}]}]}
    cap = FakeCap({"10": {"status": "current"}}, {"10": {("author_cell_type", "L"): lab("100")}}, {"10": fb})
    cap_sync.run(data_dir=data, cap=cap)
    [entry] = pop(data)["labels"][0]["feedback"]
    assert (entry["fb_author"], entry["fb_to_term_ids"]) == ("Maria Keays", ["CL:0000648"])


def test_a_proposed_term_on_every_label_proposes_mark_cap_done(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648")
    cap = FakeCap({"10": {"status": "current"}}, {"10": {("author_cell_type", "L"): lab("100", term="CL:0000648")}})
    [p] = cap_sync.run(data_dir=data, cap=cap)["pop-200"]["proposals"]
    assert (p["row_id"], p["action"]) == (WI, "mark_cap_done")


def test_a_proposed_term_on_only_some_labels_is_flagged(tmp_path):
    other = {**LABEL, "dataset_id": "11", "label_id": "101"}
    data = make(tmp_path, [LABEL, other], proposed_cl_id="CL:0000648")
    cap = FakeCap({"10": {"status": "current"}, "11": {"status": "current"}},
                  {"10": {("author_cell_type", "L"): lab("100", term="CL:0000648")},
                   "11": {("author_cell_type", "L"): lab("101")}})
    res = cap_sync.run(data_dir=data, cap=cap)["pop-200"]
    assert res["proposals"] == [] and any("1 of 2" in f for f in res["flags"])


def test_feedback_proposing_something_else_is_flagged(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648")
    fb = {"100": [{"type": "refine", "created_at": "2026-11-21T10:00", "user": {"displayName": "X"},
                   "changes": [{"attribute": "ontologyTermId", "to": "CL:0019004"}]}]}
    cap = FakeCap({"10": {"status": "current"}}, {"10": {("author_cell_type", "L"): lab("100")}}, {"10": fb})
    res = cap_sync.run(data_dir=data, cap=cap)["pop-200"]
    assert any("proposes CL:0019004" in f for f in res["flags"])


def test_a_filed_issue_is_refreshed_from_github(tmp_path, monkeypatch):
    data = make(tmp_path, [{"label_name": "L"}], kind="new_term")
    decisions.append({"row_id": WI, "date": "2026-12-03", "who": "C", "action": "file_ntr", "reason": "r",
                      "issue_url": "https://github.com/obophenotype/cell-ontology/issues/1"}, data / "decisions.jsonl")
    monkeypatch.setattr(cap_sync, "GH_DELAY", 0)
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda t: {
        "github_issue_state": "closed", "closing_pr": "https://github.com/obophenotype/cell-ontology/pull/2"})
    res = cap_sync.run(data_dir=data, cap=FakeCap({}, {}))["pop-200"]
    item = yaml.safe_load(records.path_for("work_item", WI, data).read_text())
    assert item["new_term_request"]["github_issue_state"] == "closed"
    assert any("was out of date" in f for f in res["flags"])


def test_a_sibling_that_shares_the_ntr_through_continues_is_left_alone(tmp_path, monkeypatch):
    # A split pair shares one ticket through `continues`, but only the NTR half
    # owns the issue: the mapping-fix half must not gain a new_term_request.
    data = make(tmp_path, [{"label_name": "L"}], kind="mapping_fix", continues=["055_kidney_vsmc-ren"])
    decisions.append({"row_id": "055_kidney_vsmc-ren", "date": "2026-12-03", "who": "C", "action": "file_ntr",
                      "reason": "r", "issue_url": "https://github.com/obophenotype/cell-ontology/issues/1"},
                     data / "decisions.jsonl")
    monkeypatch.setattr(cap_sync, "GH_DELAY", 0)
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda t: {
        "github_issue_state": "closed", "closing_pr": "https://github.com/obophenotype/cell-ontology/pull/2"})
    cap_sync.run(data_dir=data, cap=FakeCap({}, {}))
    item = yaml.safe_load(records.path_for("work_item", WI, data).read_text())
    assert "new_term_request" not in item


def test_a_name_only_population_with_no_work_to_check_is_skipped(tmp_path):
    data = make(tmp_path, [{"label_name": "stromal cell"}])
    records.path_for("work_item", WI, data).unlink()
    assert cap_sync.run(data_dir=data, cap=FakeCap({}, {})) == {}


def test_report_counts_and_proposals_file(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648")
    cap = FakeCap({"10": {"status": "current"}}, {"10": {("author_cell_type", "L"): lab("100", term="CL:0000648")}})
    results = cap_sync.run(data_dir=data, cap=cap)
    report = cap_sync.render_report(results)
    assert "1 populations checked" in report and "mark_cap_done" in report
    path = cap_sync.write_proposals(results, tmp_path / "out")
    assert '"action": "mark_cap_done"' in path.read_text()


def test_a_second_sync_the_same_day_keeps_the_earlier_proposals(tmp_path):
    def results(*rows):
        return {r: {"proposals": [{"row_id": r, "action": "mark_cap_done", "reason": f"run for {r}"}]} for r in rows}
    out = tmp_path / "out"
    cap_sync.write_proposals(results("001_a_b", "002_a_c"), out)
    path = cap_sync.write_proposals(results("002_a_c"), out)
    lines = [json.loads(line) for line in path.read_text().splitlines()]
    assert sorted(p["row_id"] for p in lines) == ["001_a_b", "002_a_c"]


def test_the_sync_records_why_github_closed_an_issue(tmp_path, monkeypatch):
    data = make(tmp_path, [{"label_name": "L"}], kind="new_term")
    decisions.append({"row_id": WI, "date": "2026-12-03", "who": "C", "action": "file_ntr", "reason": "r",
                      "issue_url": "https://github.com/obophenotype/cell-ontology/issues/1"}, data / "decisions.jsonl")
    monkeypatch.setattr(cap_sync, "GH_DELAY", 0)
    monkeypatch.setattr(gh_sync, "fetch_issue_state", lambda t: {
        "github_issue_state": "closed", "github_issue_close_reason": "not_planned", "closing_pr": ""})
    res = cap_sync.run(data_dir=data, cap=FakeCap({}, {}))["pop-200"]
    item = yaml.safe_load(records.path_for("work_item", WI, data).read_text())
    assert item["new_term_request"]["github_issue_close_reason"] == "not_planned"
    assert any("(not_planned)" in f for f in res["flags"])


def test_github_close_reasons_are_read_from_the_issue(monkeypatch):
    import subprocess
    issue = "https://github.com/obophenotype/cell-ontology/issues/1"

    def answer(state, reason):
        out = json.dumps({"data": {"repository": {"issue": {
            "state": state, "stateReason": reason, "closedByPullRequestsReferences": {"nodes": []}}}}})
        return lambda *a, **k: subprocess.CompletedProcess(a, 0, out, "")

    for state, reason, want in (("CLOSED", "NOT_PLANNED", "not_planned"), ("CLOSED", "COMPLETED", "completed"),
                                ("CLOSED", "DUPLICATE", "duplicate"), ("OPEN", "REOPENED", ""), ("CLOSED", None, "")):
        monkeypatch.setattr(gh_sync.subprocess, "run", answer(state, reason))
        assert gh_sync.fetch_issue_state(issue)["github_issue_close_reason"] == want
