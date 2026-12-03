from pathlib import Path

from cap_tracking import findings, findings_store, schema

KIDNEY = {
    "row_id": "055_kidney_vsmc-ren-vsmc-ren",
    "atlas": "Kidney",
    "cap_links": [
        {"project_id": "1006", "dataset_id": "3329", "labelset_name": "coarse_annotation",
         "label_id": "881842", "label_name": "VSMC_REN", "markers": "REN", "n_cells": 184,
         "rationale": "Collapsed from fine annotation."},
        {"project_id": "1006", "dataset_id": "3329", "labelset_name": "fine_annotation",
         "label_id": "881988", "label_name": "VSMC_REN+", "markers": "REN", "n_cells": 184,
         "rationale": "Differential expression showed REN."},
    ],
    "current_cl_id": "CL:0000359",
    "current_cl_term": "vascular associated smooth muscle cell",
    "class": ["mis-mapping"],
    "created": "2026-11-27",
}

SINGLE = {
    "row_id": "011_optic-nerve_fibro-sclera",
    "atlas": "Optic nerve",
    "cap_links": [{"label_name": "Fibro_sclera"}],
    "class": ["new-term-needed"],
    "created": "2026-11-27",
}


def setup(tmp_path: Path):
    fd, dp, rd = tmp_path / "findings", tmp_path / "decisions.jsonl", tmp_path / "reports"
    return fd, dp, rd


def test_row_has_exactly_the_fieldnames_keys(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    # last_synced is a deliberate exception: it's not an xlsx column (adding
    # one is paused -- docs/reconciliation_plan.md, Pause 1), but the new
    # store and its readers (sync-cap, the dashboard) carry it anyway.
    assert set(row) == set(schema.FIELDNAMES) | {"last_synced"}


def test_cap_links_rejoin_to_the_legacy_shape(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["label"] == "VSMC_REN / VSMC_REN+"
    assert row["dataset_ids"] == "3329"
    assert row["cap_url"] == (
        "https://celltype.info/project/1006/dataset/3329/label/881842; "
        "https://celltype.info/project/1006/dataset/3329/label/881988"
    )
    assert row["labelset_name"] == "coarse_annotation, fine_annotation"
    assert row["markers"] == "VSMC_REN: REN | VSMC_REN+: REN"
    assert row["rationale"] == "VSMC_REN: Collapsed from fine annotation. | VSMC_REN+: Differential expression showed REN."


def test_n_cells_rejoins_with_semicolons_when_links_differ(tmp_path):
    fd, dp, rd = setup(tmp_path)
    differing = {**KIDNEY, "cap_links": [
        {**KIDNEY["cap_links"][0], "n_cells": 77},
        {**KIDNEY["cap_links"][1], "n_cells": 226},
    ]}
    findings.write(differing, fd)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["n_cells"] == "77;226"  # matches the kidney Norn_cells row's real xlsx shape


def test_n_cells_collapses_to_one_value_when_links_share_the_same_count(tmp_path):
    # Both the real kidney row's links migrated with the same shared count
    # (184) -- it should read back as "184", not "184;184".
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["n_cells"] == "184"


def test_single_cap_link_is_not_prefixed_with_its_own_label_name(tmp_path):
    fd, dp, rd = setup(tmp_path)
    one_label = {**KIDNEY, "cap_links": [{**KIDNEY["cap_links"][0]}]}
    findings.write(one_label, fd)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["markers"] == "REN"  # not "VSMC_REN: REN"


def test_class_list_rejoins_with_semicolons(tmp_path):
    fd, dp, rd = setup(tmp_path)
    two_classes = {**KIDNEY, "class": ["mis-mapping", "new-term-found-here"]}
    findings.write(two_classes, fd)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["class"] == "mis-mapping; new-term-found-here"


def test_latest_decision_wins_for_route_and_mapping(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    findings_store.append_decision({"row_id": KIDNEY["row_id"], "date": "2026-11-05", "who": "Courtney",
                                     "action": "set_route", "route": "cap_comment", "reason": "mis-mapping"}, fd, dp)
    findings_store.append_decision({"row_id": KIDNEY["row_id"], "date": "2026-11-05", "who": "Courtney",
                                     "action": "accept_proposal", "proposed_cl_id": "CL:0000648",
                                     "proposed_cl_term": "kidney granular cell", "reason": "triage"}, fd, dp)
    findings_store.append_decision({"row_id": KIDNEY["row_id"], "date": "2026-11-19", "who": "agent:mapping-check",
                                     "action": "accept_proposal", "proposed_cl_id": "CL:0019004",
                                     "proposed_cl_term": "renin secreting ... smooth muscle cell",
                                     "reason": "mapping-check disagreed"}, fd, dp)

    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["action_route"] == "cap_comment"
    assert row["proposed_cl_id"] == "CL:0019004"
    assert row["proposed_cl_term"] == "renin secreting ... smooth muscle cell"


def test_reject_proposal_clears_the_current_mapping(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    findings_store.append_decision({"row_id": KIDNEY["row_id"], "date": "2026-11-05", "who": "Courtney",
                                     "action": "accept_proposal", "proposed_cl_id": "CL:0000648",
                                     "proposed_cl_term": "kidney granular cell", "reason": "triage"}, fd, dp)
    findings_store.append_decision({"row_id": KIDNEY["row_id"], "date": "2026-11-20", "who": "Courtney",
                                     "action": "reject_proposal", "reason": "turned out wrong"}, fd, dp)
    row = findings_store.get_row(KIDNEY["row_id"], fd, dp, rd)
    assert row["proposed_cl_id"] == "" and row["proposed_cl_term"] == ""


def test_github_issue_status_not_started_then_drafted_then_filed_then_done(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(SINGLE, fd)
    row_id = SINGLE["row_id"]

    assert findings_store.get_row(row_id, fd, dp, rd)["github_issue_status"] == "not_started"

    draft = rd / "optic-nerve" / "cl_term_requests" / f"{row_id}_ntr.md"
    draft.parent.mkdir(parents=True)
    draft.write_text("draft")
    assert findings_store.get_row(row_id, fd, dp, rd)["github_issue_status"] == "drafted"

    findings_store.append_decision({"row_id": row_id, "date": "2026-11-20", "who": "Courtney", "action": "file_ntr",
                                     "issue_url": "https://github.com/obophenotype/cell-ontology/issues/9999",
                                     "reason": "posted"}, fd, dp)
    row = findings_store.get_row(row_id, fd, dp, rd)
    assert row["github_issue_status"] == "filed" and row["github_ticket"].endswith("9999")

    findings_store.refresh_finding(row_id, fd, github_issue_state="closed")
    row = findings_store.get_row(row_id, fd, dp, rd)
    assert row["github_issue_status"] == "done" and row["github_issue_state"] == "closed"


def test_comment_status_not_started_then_drafted_then_done(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    row_id = KIDNEY["row_id"]

    assert findings_store.get_row(row_id, fd, dp, rd)["comment_status"] == "not_started"

    note = rd / "kidney" / "cap_edit_notes" / f"{row_id}_cap_note.md"
    note.parent.mkdir(parents=True)
    note.write_text("draft")
    assert findings_store.get_row(row_id, fd, dp, rd)["comment_status"] == "drafted"

    findings_store.append_decision({"row_id": row_id, "date": "2026-11-21", "who": "Courtney",
                                     "action": "mark_cap_done", "reason": "applied on CAP by hand"}, fd, dp)
    assert findings_store.get_row(row_id, fd, dp, rd)["comment_status"] == "done"


def test_append_decision_rejects_an_unknown_row_id(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    problems = findings_store.append_decision(
        {"row_id": "999_nowhere_nothing", "date": "2026-11-27", "who": "Courtney",
         "action": "set_route", "route": "skip", "reason": "x"}, fd, dp)
    assert "is not a known finding" in problems[0]
    assert not dp.exists()


def test_refresh_finding_rejects_an_invalid_update_and_writes_nothing(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    before = findings.finding_path(KIDNEY["row_id"], fd).read_text()
    problems = findings_store.refresh_finding(KIDNEY["row_id"], fd, github_issue_state="merged")
    assert problems and findings.finding_path(KIDNEY["row_id"], fd).read_text() == before


def test_refresh_finding_on_an_unknown_row_id(tmp_path):
    fd, dp, rd = setup(tmp_path)
    assert "is not a known finding" in findings_store.refresh_finding("999_nowhere_nothing", fd, n_cells=1)[0]


def test_all_rows_covers_every_finding_on_disk(tmp_path):
    fd, dp, rd = setup(tmp_path)
    findings.write(KIDNEY, fd)
    findings.write(SINGLE, fd)
    assert sorted(r["row_id"] for r in findings_store.all_rows(fd, dp, rd)) == sorted([KIDNEY["row_id"], SINGLE["row_id"]])


# ---- work items (the new format) read through the same adapter ----

def test_a_work_item_reads_as_a_normal_row(tmp_path):
    import shutil

    from cap_tracking import records

    repo = Path(__file__).parents[1]
    data = tmp_path / "data"
    (data / "findings").mkdir(parents=True)
    shutil.copy(repo / "data" / "decisions.jsonl", data / "decisions.jsonl")
    records.write("atlas", {"atlas_id": "gut", "atlas_name": "Human Gut Cell Atlas (HGCA) v1",
                            "cap_versions": [{"project_id": "1070", "dataset_ids": ["3548"]}]}, data)
    records.write("population", {"population_id": "pop-200", "atlas_id": "gut", "labels": [
        {"project_id": "1070", "dataset_id": "3548", "labelset_name": "hgca_celltype_v1", "label_id": "952110",
         "label_name": "Tuft Cells", "current_cl_id": "CL:0002204", "current_cl_term": "tuft cell", "cells": 2993,
         "evidence_markers": ["POU2F3", "TRPM5"], "author_rationale": "r",
         "feedback": [{"fb_type": "refine", "fb_date": "2026-11-20", "fb_author": "Maria Keays"}]}]}, data)
    records.write("work_item", {"work_item_id": "200_gut_tuft-cells", "population_id": "pop-200",
                                "kind": "mapping_fix", "found_by": "triage", "problem": ["under-specific"],
                                "proposed_cl_id": "CL:0019046", "proposed_cl_term": "intestinal tuft cell",
                                "created": "2026-12-03"}, data)

    assert "200_gut_tuft-cells" in findings_store.known_ids(data / "findings")
    row = findings_store.get_row("200_gut_tuft-cells", data / "findings", data / "decisions.jsonl", tmp_path / "reports")
    assert set(schema.FIELDNAMES) <= set(row)  # plus last_synced, as for old findings
    assert (row["atlas"], row["label"], row["action_route"]) == ("Gut", "Tuft Cells", "cap_comment")
    assert (row["proposed_cl_id"], row["class"], row["markers"], row["n_cells"]) == \
        ("CL:0019046", "under-specific", "POU2F3, TRPM5", "2993")
    assert row["cap_url"] == "https://celltype.info/project/1070/dataset/3548/label/952110"
    [link] = findings_store.cap_links("200_gut_tuft-cells", data / "findings")
    assert link["feedback"][0]["fb_author"] == "Maria Keays" and link["rationale"] == "r"


def test_the_real_store_reads_old_findings_and_work_items_together():
    ids = findings_store.known_ids()
    assert "039_retina_db5" in ids and "118_gut_tuft-cells" in ids
    rows = findings_store.all_rows()
    assert len(rows) == len(ids)
    assert {r["atlas"] for r in rows if r["row_id"].startswith(("117_", "066_"))} == {"Gut"}
