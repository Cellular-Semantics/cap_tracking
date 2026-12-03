"""add-cl-change: a CL issue filed by hand that changes existing terms
becomes a cl_change work item on the same population, with a decision."""

import json

from cap_tracking import cli, findings_store, records

ISSUE = "https://github.com/obophenotype/cell-ontology/issues/3763"
PR = "https://github.com/obophenotype/cell-ontology/pull/3774"


def make(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "kidney", "atlas_name": "Kidney atlas"}, data)
    records.write("population", {"population_id": "pop-055", "atlas_id": "kidney",
                                 "labels": [{"project_id": "1073", "dataset_id": "3565", "labelset_name": "coarse_annotation",
                                             "label_id": "982137", "label_name": "VSMC_REN"}]}, data)
    records.write("work_item", {"work_item_id": "055_kidney_vsmc-ren", "population_id": "pop-055",
                                "kind": "mapping_fix", "created": "2026-11-27"}, data)
    (data / "decisions.jsonl").touch()
    return data


def run(*argv):
    return cli.main(["add-cl-change", *argv])


def test_it_adds_a_cl_change_work_item_and_a_decision(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert run("055_kidney_vsmc-ren", ISSUE, PR, "--who", "Courtney", "--reason", "Hierarchy fix.") == 0
    item = records.load_all("work_item", data)["055_kidney_vsmc-ren-cl-change"]
    assert (item["kind"], item["population_id"]) == ("cl_change", "pop-055")
    assert item["new_term_request"] == {"issue_url": ISSUE, "closing_pr": PR}
    [dec] = [json.loads(line) for line in (data / "decisions.jsonl").read_text().splitlines()]
    assert (dec["row_id"], dec["action"], dec["who"]) == ("055_kidney_vsmc-ren-cl-change", "file_ntr", "Courtney")
    row = findings_store.get_row("055_kidney_vsmc-ren-cl-change", data, reports_dir=tmp_path / "reports")
    assert (row["action_route"], row["github_issue_status"]) == ("github_issue", "filed")


def test_it_refuses_without_who_or_reason_or_a_real_link(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert run("055_kidney_vsmc-ren", ISSUE, "--reason", "r") == 1
    assert run("055_kidney_vsmc-ren", ISSUE, "--who", "C") == 1
    assert run("055_kidney_vsmc-ren", "https://example.org/1", "--who", "C", "--reason", "r") == 1
    assert run("999_x_y", ISSUE, "--who", "C", "--reason", "r") == 1
    assert "055_kidney_vsmc-ren-cl-change" not in findings_store.work_item_ids(data)
    assert (data / "decisions.jsonl").read_text() == ""


def test_it_refuses_a_second_time(tmp_path, monkeypatch):
    make(tmp_path, monkeypatch)
    assert run("055_kidney_vsmc-ren", ISSUE, "--who", "C", "--reason", "r") == 0
    assert run("055_kidney_vsmc-ren", ISSUE, "--who", "C", "--reason", "r") == 1


def test_a_decision_that_fails_validation_leaves_nothing_behind(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    monkeypatch.setattr(cli.decisions, "validate", lambda fields: ["a schema rule says no"])
    assert run("055_kidney_vsmc-ren", ISSUE, "--who", "C", "--reason", "r") == 1
    assert "055_kidney_vsmc-ren-cl-change" not in findings_store.work_item_ids(data)
    assert (data / "decisions.jsonl").read_text() == ""
