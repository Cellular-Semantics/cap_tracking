"""findings_store: a work item, joined with its population, atlas and
decisions, read as one flat row."""

import json
from pathlib import Path

import pytest

from cap_tracking import decisions, findings_store, records, schema

ROW = "200_kidney_vsmc-ren"
LABEL = {"project_id": "1073", "dataset_id": "3565", "labelset_name": "coarse_annotation", "label_id": "982137",
         "label_name": "VSMC_REN", "current_cl_id": "CL:0000359",
         "current_cl_term": "vascular associated smooth muscle cell", "cells": 184,
         "evidence_markers": ["REN"], "canonical_markers": ["ACTA2", "MYH11"], "author_rationale": "r",
         "feedback": [{"fb_type": "refine", "fb_date": "2026-11-19", "fb_author": "Maria Keays"}]}


def make(tmp_path, labels=None, **item) -> Path:
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "kidney", "atlas_name": "Kidney atlas",
                            "cap_versions": [{"project_id": "1073", "dataset_ids": ["3565"], "project_version": "2.0"}]}, data)
    records.write("population", {"population_id": "pop-200", "atlas_id": "kidney",
                                 "labels": labels or [LABEL]}, data)
    records.write("work_item", {"work_item_id": ROW, "population_id": "pop-200", "kind": "mapping_fix",
                                "created": "2026-12-03", **item}, data)
    (data / "decisions.jsonl").touch()
    return data


def decide(data, **fields):
    assert decisions.append({"row_id": ROW, "date": "2026-12-03", "who": "Courtney", "reason": "r", **fields},
                            data / "decisions.jsonl") == []


def row(data, tmp_path):
    return findings_store.get_row(ROW, data, reports_dir=tmp_path / "reports")


def test_a_row_has_every_fieldname(tmp_path):
    data = make(tmp_path)
    assert set(schema.FIELDNAMES) <= set(row(data, tmp_path))


def test_labels_are_joined_into_the_row(tmp_path):
    r = row(make(tmp_path, problem=["mis-mapping"], status="unresolved"), tmp_path)
    assert (r["atlas"], r["label"], r["project_id"], r["project_version"]) == ("Kidney", "VSMC_REN", "1073", "2.0")
    assert (r["markers"], r["canonical_markers"], r["n_cells"], r["rationale"]) == ("REN", "ACTA2, MYH11", "184", "r")
    assert r["cap_url"] == "https://celltype.info/project/1073/dataset/3565/label/982137"
    assert r["class"] == "mis-mapping; unresolved"


def test_several_labels_are_prefixed_and_differing_counts_kept(tmp_path):
    other = {**LABEL, "dataset_id": "3564", "label_id": "976189", "cells": 226}
    r = row(make(tmp_path, [LABEL, other]), tmp_path)
    assert r["n_cells"] == "184;226" and r["markers"] == "VSMC_REN: REN | VSMC_REN: REN"
    assert r["label"] == "VSMC_REN"  # the same label in two datasets reads once


def test_route_comes_from_the_kind_unless_a_decision_sets_it(tmp_path):
    data = make(tmp_path)
    assert row(data, tmp_path)["action_route"] == "cap_comment"
    decide(data, action="set_route", route="blocked")
    assert row(data, tmp_path)["action_route"] == "blocked"
    decide(data, action="set_route", route="both")  # "both" is now two work items: the kind decides
    assert row(data, tmp_path)["action_route"] == "cap_comment"


def test_the_latest_mapping_decision_wins_and_reject_clears_it(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648", proposed_cl_term="juxtaglomerular granular cell")
    assert row(data, tmp_path)["proposed_cl_id"] == "CL:0000648"
    decide(data, action="override", proposed_cl_id="CL:0019004", proposed_cl_term="renin secreting cell")
    assert row(data, tmp_path)["proposed_cl_id"] == "CL:0019004"
    decide(data, action="reject_proposal")
    assert row(data, tmp_path)["proposed_cl_id"] == ""


def test_decisions_of_an_old_row_it_continues_apply(tmp_path):
    data = make(tmp_path, continues=["055_kidney_vsmc-ren-vsmc-ren"])
    assert decisions.append({"row_id": "055_kidney_vsmc-ren-vsmc-ren", "date": "2026-11-27", "who": "migration",
                             "action": "mark_cap_done", "reason": "r"}, data / "decisions.jsonl") == []
    assert row(data, tmp_path)["comment_status"] == "done"
    assert findings_store.continued_ids(ROW, data) == [ROW, "055_kidney_vsmc-ren-vsmc-ren"]


def test_comment_status_not_started_then_drafted_then_done(tmp_path):
    data = make(tmp_path)
    assert row(data, tmp_path)["comment_status"] == "not_started"
    from cap_tracking import cap_note
    path = cap_note.cap_note_output_path({"row_id": ROW, "atlas": "Kidney"}, tmp_path / "reports")
    path.parent.mkdir(parents=True)
    path.write_text("draft")
    assert row(data, tmp_path)["comment_status"] == "drafted"
    decide(data, action="mark_cap_done")
    assert row(data, tmp_path)["comment_status"] == "done"


def test_github_issue_status_from_decision_and_new_term_request(tmp_path):
    data = make(tmp_path, kind="new_term")
    assert row(data, tmp_path)["github_issue_status"] == "not_started"
    decide(data, action="file_ntr", issue_url="https://github.com/obophenotype/cell-ontology/issues/1")
    assert row(data, tmp_path)["github_issue_status"] == "filed"
    assert records.update("work_item", ROW, data, new_term_request={"github_issue_state": "closed"}) == []
    assert row(data, tmp_path)["github_issue_status"] == "done"


def test_cap_links_give_each_label_with_its_feedback(tmp_path):
    [link] = findings_store.cap_links(ROW, make(tmp_path))
    assert link["feedback"][0]["fb_author"] == "Maria Keays" and link["markers"] == "REN"


def test_append_decision_rejects_an_unknown_row(tmp_path):
    data = make(tmp_path)
    problems = findings_store.append_decision({"row_id": "999_x_y", "date": "2026-12-03", "who": "C",
                                               "action": "mark_cap_done", "reason": "r"}, data)
    assert problems == ["'999_x_y' is not a known work item"]


def test_an_invalid_work_item_is_refused_not_guessed(tmp_path):
    data = make(tmp_path)
    path = records.path_for("work_item", ROW, data)
    path.write_text(path.read_text().replace("kind: mapping_fix", "kind: bogus"))
    with pytest.raises(ValueError, match="bogus"):
        row(data, tmp_path)


def test_the_real_store_reads_every_work_item():
    ids = findings_store.known_ids()
    assert "039_retina_db5" in ids and "118_gut_tuft-cells" in ids
    rows = findings_store.all_rows()
    assert len(rows) == len(ids) and all(r["atlas"] for r in rows)
    assert {r["atlas"] for r in rows if r["row_id"].startswith(("117_", "066_"))} == {"Gut"}


def test_our_own_cap_feedback_marks_feedback_as_filed(tmp_path):
    data = make(tmp_path, cap_feedback={"datasets": ["3565"], "feedback_date": "2026-11-19",
                                        "filed_by": "Maria Keays", "proposed_term_ids": ["CL:0000648"]})
    r = row(data, tmp_path)
    assert r["feedback_filed"] == "yes"
    assert r["feedback_scope"] == "Filed by Maria Keays on 2026-11-19, dataset(s) 3565 proposing CL:0000648"


def test_the_latest_assign_or_unassign_says_who_is_on_it(tmp_path):
    data = make(tmp_path)
    assert (row(data, tmp_path)["assigned_to"], row(data, tmp_path)["assigned_since"]) == ("", "")
    decide(data, action="assign", assigned_to="Maria")
    assert (row(data, tmp_path)["assigned_to"], row(data, tmp_path)["assigned_since"]) == ("Maria", "2026-12-03")
    decide(data, action="assign", assigned_to="Courtney")
    assert row(data, tmp_path)["assigned_to"] == "Courtney"
    decide(data, action="unassign")
    assert row(data, tmp_path)["assigned_to"] == ""


def test_assign_needs_a_team_member():
    assert decisions.validate({"row_id": ROW, "date": "2026-12-03", "who": "C", "action": "assign", "reason": "r"})
    assert decisions.validate({"row_id": ROW, "date": "2026-12-03", "who": "C", "action": "assign",
                               "assigned_to": "Someone Else", "reason": "r"})


def test_a_request_cl_closed_without_adding_the_term_is_not_done(tmp_path):
    data = make(tmp_path, kind="new_term")
    decide(data, action="file_ntr", issue_url="https://github.com/obophenotype/cell-ontology/issues/1")
    for reason, status in (("not_planned", "filed"), ("duplicate", "filed"), ("completed", "done")):
        assert records.update("work_item", ROW, data, new_term_request={
            "github_issue_state": "closed", "github_issue_close_reason": reason}) == []
        r = row(data, tmp_path)
        assert (r["github_issue_status"], r["github_issue_close_reason"]) == (status, reason)
        assert schema.ntr_rejected(r) == (status == "filed")


def test_a_reason_left_from_before_a_reopen_is_ignored_while_open(tmp_path):
    data = make(tmp_path, kind="new_term")
    decide(data, action="file_ntr", issue_url="https://github.com/obophenotype/cell-ontology/issues/1")
    assert records.update("work_item", ROW, data, new_term_request={
        "github_issue_state": "open", "github_issue_close_reason": "not_planned"}) == []
    r = row(data, tmp_path)
    assert (r["github_issue_status"], r["github_issue_close_reason"]) == ("filed", "")
    assert not schema.ntr_rejected(r)


def test_an_awaiting_release_row_says_what_it_waits_for(tmp_path):
    data = make(tmp_path)
    decide(data, action="set_route", route="awaiting_release", waiting_for="CL:0019057")
    r = row(data, tmp_path)
    assert (r["action_route"], r["waiting_for"]) == ("awaiting_release", "CL:0019057")
    decide(data, action="set_route", route="cap_comment")
    assert row(data, tmp_path)["waiting_for"] == ""
