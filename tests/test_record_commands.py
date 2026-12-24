"""The commands that record a person's decision: review-proposals and --who."""

import json
from datetime import date

import pytest

from cap_tracking import cli, records

ROW = "055_kidney_vsmc-ren"


def make(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "kidney", "atlas_name": "Kidney atlas"}, data)
    records.write("population", {"population_id": "pop-055", "atlas_id": "kidney",
                                 "labels": [{"project_id": "1073", "dataset_id": "3565", "labelset_name": "coarse",
                                             "label_id": "982137", "label_name": "VSMC_REN"}]}, data)
    records.write("work_item", {"work_item_id": ROW, "population_id": "pop-055", "kind": "mapping_fix",
                                "created": "2026-11-27"}, data)
    (data / "decisions.jsonl").touch()
    out = tmp_path / "reports" / "cap_sync"
    out.mkdir(parents=True)
    (out / "2026-12-02_proposals.jsonl").write_text(json.dumps(
        {"row_id": ROW, "date": "2026-12-02", "action": "mark_cap_done", "reason": "CAP now shows the term"}) + "\n")
    return data


def logged(data):
    return [json.loads(line) for line in (data / "decisions.jsonl").read_text().splitlines()]


def test_accepting_a_proposal_twice_records_it_once_dated_today(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert cli.main(["review-proposals", ROW, "--who", "Courtney"]) == 0
    assert cli.main(["review-proposals", ROW, "--who", "Courtney"]) == 0
    [d] = logged(data)
    assert (d["action"], d["who"], d["date"]) == ("mark_cap_done", "Courtney", date.today().isoformat())


def test_a_link_given_as_the_name_is_refused(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert cli.main(["review-proposals", ROW, "--who", "https://github.com/obophenotype/cell-ontology/pull/2"]) == 1
    assert cli.main(["mark-cap-done", ROW, "--who", "https://example.org"]) == 1
    assert logged(data) == []


def test_assign_yourself_hand_on_and_unassign(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert cli.main(["assign", ROW, "--to", "Maria"]) == 0
    assert cli.main(["assign", ROW, "--to", "Courtney", "--who", "Maria"]) == 0
    assert cli.main(["assign", ROW, "--unassign"]) == 1          # who is recording it?
    assert cli.main(["assign", ROW, "--unassign", "--who", "Courtney"]) == 0
    got = [(d["action"], d.get("assigned_to"), d["who"], d["reason"]) for d in logged(data)]
    assert got == [("assign", "Maria", "Maria", "Taking this on."),
                   ("assign", "Courtney", "Maria", "Handed to Courtney."),
                   ("unassign", None, "Courtney", "No longer working on it.")]


def test_assign_refuses_an_unknown_work_item(tmp_path, monkeypatch):
    make(tmp_path, monkeypatch)
    assert cli.main(["assign", "999_x_y", "--to", "Maria"]) == 1


def test_only_assignable_team_members_can_be_assigned(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import findings_store
    assert findings_store.record_assignment(ROW, "Courtney", "David", data_dir=data)
    assert logged(data) == []


def test_set_priority_needs_a_reason(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert cli.main(["set-priority", ROW, "high", "--who", "Courtney"]) == 1
    assert cli.main(["set-priority", ROW, "high", "--who", "Courtney", "--reason", "Kidney push"]) == 0
    [d] = logged(data)
    assert (d["action"], d["priority"]) == ("set_priority", "high")


def test_set_route_needs_a_reason_and_a_known_route(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    assert cli.main(["set-route", ROW, "github_issue", "--who", "Maria"]) == 1
    with pytest.raises(SystemExit):
        cli.main(["set-route", ROW, "nowhere", "--who", "Maria", "--reason", "r"])
    assert cli.main(["set-route", "999_x_y", "github_issue", "--who", "Maria", "--reason", "r"]) == 1
    assert cli.main(["set-route", ROW, "github_issue", "--who", "Maria", "--reason", "Needs a new CL term"]) == 0
    [d] = logged(data)
    assert (d["action"], d["route"], d["who"]) == ("set_route", "github_issue", "Maria")


def test_reject_proposal_clears_the_proposed_mapping(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import findings_store
    # Nothing proposed yet: nothing to reject.
    assert cli.main(["reject-proposal", ROW, "--who", "Maria", "--reason", "wrong"]) == 1
    assert findings_store.append_decision({"row_id": ROW, "date": "2026-11-27", "who": "migration",
                                           "action": "accept_proposal", "proposed_cl_id": "CL:0000648",
                                           "proposed_cl_term": "kidney granular cell", "reason": "imported"},
                                          data) == []
    assert findings_store.get_row(ROW, data)["proposed_cl_id"] == "CL:0000648"
    assert cli.main(["reject-proposal", ROW, "--who", "Maria"]) == 1          # no reason
    assert cli.main(["reject-proposal", ROW, "--who", "Maria", "--reason", "Basal stem cell term"]) == 0
    d = logged(data)[-1]
    assert d["action"] == "reject_proposal" and "CL:0000648" in d["reason"]
    assert findings_store.get_row(ROW, data)["proposed_cl_id"] == ""


def test_accept_proposal_takes_the_name_from_ols(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import findings_store, verify
    terms = {"CL:0000575": verify.Term("CL:0000575", exists=True, label="corneal epithelial cell"),
             "CL:0000001": verify.Term("CL:0000001", exists=True, label="old cell", obsolete=True)}
    fake = verify.Ols(cache=tmp_path / "c.json", fetch=lambda c: terms.get(c, verify.Term(c, exists=False)))
    monkeypatch.setattr(cli.verify, "Ols", lambda: fake)
    assert cli.main(["accept-proposal", ROW, "CL:0000575", "--who", "Maria"]) == 1             # no reason
    assert cli.main(["accept-proposal", ROW, "CL:9999999", "--who", "Maria", "--reason", "r"]) == 1  # not in CL
    assert cli.main(["accept-proposal", ROW, "CL:0000001", "--who", "Maria", "--reason", "r"]) == 1  # obsolete
    assert logged(data) == []
    assert cli.main(["accept-proposal", ROW, "CL:0000575", "--who", "Maria", "--reason", "mapping-check"]) == 0
    [d] = logged(data)
    assert (d["action"], d["proposed_cl_id"], d["proposed_cl_term"]) == (
        "accept_proposal", "CL:0000575", "corneal epithelial cell")
    assert findings_store.get_row(ROW, data)["proposed_cl_id"] == "CL:0000575"


def test_add_new_term_puts_a_new_term_item_on_the_same_population(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import findings_store
    assert cli.main(["add-new-term", ROW, "--who", "Maria"]) == 1                              # no reason
    assert cli.main(["add-new-term", "999_nowhere_x", "--who", "Maria", "--reason", "r"]) == 1  # unknown
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "Needs a kidney term."]) == 0
    new = f"{ROW}-new-term"
    item = records.load_all("work_item", data)[new]
    assert (item["kind"], item["population_id"]) == ("new_term", "pop-055")
    assert findings_store.get_row(new, data)["action_route"] == "github_issue"
    [d] = logged(data)
    assert (d["row_id"], d["action"], d["who"]) == (new, "add_finding", "Maria")
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "again"]) == 1        # already exists
    assert cli.main(["add-new-term", new, "--who", "Maria", "--reason", "r"]) == 1            # is a new_term


def test_add_new_term_can_assign_the_new_item(tmp_path, monkeypatch, capsys):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import findings_store
    new = f"{ROW}-new-term"
    # An unknown assignee is refused before anything is written.
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r", "--assign", "Nobody"]) == 1
    assert not (data / "work_items" / f"{new}.yaml").exists() and logged(data) == []
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r", "--assign", "Maria"]) == 0
    assert [d["action"] for d in logged(data)] == ["add_finding", "assign"]
    assert findings_store.get_row(new, data)["assigned_to"] == "Maria"


def test_add_new_term_refuses_a_retired_id_and_takes_a_suffix(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import findings_store
    old = f"{ROW}-new-term"
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r"]) == 0
    assert cli.main(["retire", old, "--who", "Maria", "--reason", "No term needed."]) == 0
    # The same id again would pick up the retired item's history: refused.
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r2"]) == 1
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r2", "--suffix", "Bad Suffix"]) == 1
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r2", "--suffix", "basal-term"]) == 0
    assert f"{ROW}-basal-term" in findings_store.work_item_ids(data)


def test_add_new_term_without_assign_says_it_is_unassigned(tmp_path, monkeypatch, capsys):
    make(tmp_path, monkeypatch)
    from cap_tracking import findings_store
    assert findings_store.record_assignment(ROW, "Maria", "Maria") == []
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "r"]) == 0
    out = capsys.readouterr().out
    assert "Not assigned" in out and f"{ROW} is assigned to Maria" in out


def test_retire_removes_the_item_and_records_why(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    from cap_tracking import checks
    assert cli.main(["retire", "999_nowhere_x", "--who", "Maria", "--reason", "r"]) == 1   # unknown item
    assert cli.main(["retire", ROW, "--who", "Maria"]) == 1                                # no reason
    assert (data / "work_items" / f"{ROW}.yaml").exists()
    assert cli.main(["retire", ROW, "--who", "Maria", "--reason", "Folded into another request."]) == 0
    assert not (data / "work_items" / f"{ROW}.yaml").exists()
    assert not (data / "populations" / "pop-055.yaml").exists()      # nothing else used it
    [d] = logged(data)
    assert (d["action"], d["who"], d["reason"]) == ("retire", "Maria", "Folded into another request.")
    # The retire decision keeps the row known, so the log still checks clean.
    monkeypatch.setattr(checks, "REPO", tmp_path)
    assert checks.check_references().problems == []


def test_retire_keeps_a_population_another_item_uses(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    records.write("work_item", {"work_item_id": "055_kidney_vsmc-ren-new-term", "population_id": "pop-055",
                                "kind": "new_term", "created": "2026-11-27"}, data)
    assert cli.main(["retire", "055_kidney_vsmc-ren-new-term", "--who", "Maria", "--reason", "r"]) == 0
    assert (data / "populations" / "pop-055.yaml").exists()
    assert (data / "work_items" / f"{ROW}.yaml").exists()


def test_focus_add_list_remove_an_atlas(tmp_path, monkeypatch, capsys):
    make(tmp_path, monkeypatch)
    assert cli.main(["focus", "add", "kidney", "--atlas", "kidney", "--who", "Courtney"]) == 1   # no reason
    assert cli.main(["focus", "add", "kidney", "--atlas", "nope", "--who", "Courtney", "--reason", "r"]) == 1
    assert cli.main(["focus", "add", "kidney", "--atlas", "kidney", "--who", "Courtney", "--reason", "r"]) == 0
    assert records.load_all("focus_area", tmp_path / "data")["kidney"]["atlas_id"] == "kidney"
    assert cli.main(["focus", "remove", "kidney", "--who", "Courtney"]) == 0
    assert records.load_all("focus_area", tmp_path / "data") == {}


def test_set_organoid(tmp_path, monkeypatch):
    make(tmp_path, monkeypatch)
    assert cli.main(["set-organoid", "kidney", "yes"]) == 0
    assert records.load_all("atlas", tmp_path / "data")["kidney"]["organoid"] is True


def test_drafting_again_never_replaces_an_existing_draft(tmp_path, monkeypatch):
    # The draft skills run gen-ntr / gen-cap-note as step 1; re-running one on a
    # drafted item used to swap a curated draft for the blank stub.
    make(tmp_path, monkeypatch)
    assert cli.main(["add-new-term", ROW, "--who", "Maria", "--reason", "Needs a kidney term."]) == 0
    new = f"{ROW}-new-term"
    for cmd, row_id in (("gen-cap-note", ROW), ("gen-ntr", new)):
        assert cli.main([cmd, row_id]) == 0
        [draft] = [p for p in (tmp_path / "reports").rglob(f"{row_id}_*.md")]
        draft.write_text("curated text")
        assert cli.main([cmd, row_id]) == 1                       # refused
        assert draft.read_text() == "curated text"                # and left alone
        assert cli.main([cmd, row_id, "--force"]) == 0            # unless asked
        assert draft.read_text() != "curated text"


def test_awaiting_release_records_what_it_waits_for(tmp_path, monkeypatch):
    data = make(tmp_path, monkeypatch)
    wait = ["set-route", ROW, "awaiting_release", "--who", "Courtney", "--reason", "CL term merged, not released"]
    assert cli.main(wait) == 1  # no --waiting-for
    assert cli.main(["set-route", ROW, "blocked", "--who", "Courtney", "--reason", "r",
                     "--waiting-for", "CL:0019057"]) == 1  # --waiting-for only with awaiting_release
    assert logged(data) == []
    assert cli.main([*wait, "--waiting-for", "CL:0019057"]) == 0
    [d] = logged(data)
    assert (d["route"], d["waiting_for"]) == ("awaiting_release", "CL:0019057")
