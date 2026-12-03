"""cap_tracking.checks: the one entry point for the hook, pre-commit, CI and the weekly scan."""

import json
from pathlib import Path

from cap_tracking import checks, verify

HEAD_DECISIONS = checks.base_text(checks.DECISIONS, "HEAD")


def test_files_are_sorted_by_where_they_live():
    k = checks.kind
    assert k(Path("reports/kidney/evidence/055_x.md")) == "dossier"
    assert k(Path("reports/gut/cl_term_requests/066_x.md")) == "draft"
    assert k(Path("data/decisions.jsonl")) == "decisions"
    assert k(Path("src/cap_tracking/schemas/population.yaml")) == "schema_derived"
    assert k(Path("data/populations/pop-039.yaml")) == "population"
    assert k(Path("data/work_items/039_retina_db5.yaml")) == "work_item"
    assert k(Path("data/atlases/retina.yaml")) == "atlas"
    assert k(Path("reports/cap_sync/2026-12-02.md")) is None
    assert k(Path("README.md")) is None


def test_appending_a_decision_is_fine():
    new = HEAD_DECISIONS + json.dumps({"row_id": "x"}) + "\n"
    res, first_new = checks.check_append_only("HEAD", new_text=new)
    assert res.problems == []
    assert first_new == len(HEAD_DECISIONS.splitlines()) + 1


def test_changing_an_old_decision_is_caught():
    lines = HEAD_DECISIONS.splitlines()
    lines[2] = lines[2].replace('"who": "', '"who": "someone else, ')
    res, _ = checks.check_append_only("HEAD", new_text="\n".join(lines) + "\n")
    assert len(res.problems) == 1 and ":3: an existing decision was changed" in res.problems[0]


def test_removing_an_old_decision_is_caught():
    lines = HEAD_DECISIONS.splitlines()
    res, _ = checks.check_append_only("HEAD", new_text="\n".join(lines[:-1]) + "\n")
    assert "were removed; the log is append-only" in res.problems[0]


def test_every_decision_points_at_a_work_item_or_a_retired_row():
    assert checks.check_references().problems == []


def test_a_decision_for_a_row_that_was_never_there_is_caught(tmp_path, monkeypatch):
    log = tmp_path / "data" / "decisions.jsonl"
    log.parent.mkdir()
    log.write_text(json.dumps({"row_id": "999_nowhere_x", "date": "2026-12-03", "who": "t",
                               "action": "mark_cap_done", "reason": "r"}) + "\n")
    monkeypatch.setattr(checks, "REPO", tmp_path)
    res = checks.check_references()
    assert res.problems and "'999_nowhere_x', which is no work item" in res.problems[0]


def test_annotations_point_github_at_the_file():
    r = checks.Report()
    r.add("data/decisions.jsonl", verify.Result(problems=["bad\nthing"], warnings=["meh"]))
    assert r.github_annotations().splitlines() == [
        "::error file=data/decisions.jsonl::bad%0Athing",
        "::warning file=data/decisions.jsonl::meh",
    ]
    assert "**1 problems**" in r.markdown("T")


def test_format_checks_pass_on_the_whole_repo():
    report = checks.run_checks(checks.all_files(), facts=False)
    assert report.problems == {}, report.text()


def test_a_merge_may_interleave_both_logs_but_not_lose_a_line():
    head = HEAD_DECISIONS.splitlines()
    theirs = ['{"row_id": "t1"}', '{"row_id": "t2"}']
    import subprocess
    orig = checks.base_text
    try:
        checks.base_text = lambda path, ref: "\n".join(head) + "\n" if ref == "HEAD" else \
            "\n".join(head[:150] + theirs) + "\n"
        merged = head[:150] + theirs + head[150:]
        ok, first = checks.check_merge_append_only(new_text="\n".join(merged) + "\n")
        assert ok.problems == [] and first == 151
        lost = head[:150] + theirs[:1] + head[150:]
        bad, _ = checks.check_merge_append_only(new_text="\n".join(lost) + "\n")
        assert bad.problems and "MERGE_HEAD" in bad.problems[0]
    finally:
        checks.base_text = orig


def test_a_wrong_name_blocks_a_persons_decision_but_only_warns_on_a_migrated_one(tmp_path):
    ols = verify.Ols(cache=tmp_path / "c.json",
                     fetch=lambda c: verify.Term(c, True, "juxtaglomerular granular cell"))
    log = tmp_path / "data" / "decisions.jsonl"
    log.parent.mkdir()
    wrong = {"row_id": "055_kidney_vsmc-ren", "date": "2026-11-27", "action": "accept_proposal",
             "proposed_cl_id": "CL:0000648", "proposed_cl_term": "kidney granular cell", "reason": "r"}
    log.write_text(json.dumps({**wrong, "who": checks.MIGRATION_WHO}) + "\n" + json.dumps({**wrong, "who": "Courtney"}) + "\n")
    res = checks.check_file(log, ols, decisions_from=1)
    assert [p for p in res.problems if "line 2" in p and "kidney granular cell" in p]
    assert not [p for p in res.problems if "line 1" in p]
    assert [w for w in res.warnings if "line 1" in w and "old spreadsheet" in w]


def test_a_staged_file_with_unstaged_edits_too_is_stopped(monkeypatch):
    monkeypatch.setattr(checks, "git", lambda *a: "data/decisions.jsonl\nREADME.md\n" if a == ("diff", "--name-only") else "")
    res = checks.partly_staged([Path("data/decisions.jsonl"), Path("data/work_items/039_retina_db5.yaml")])
    assert len(res.problems) == 1 and "data/decisions.jsonl" in res.problems[0] and "unstaged" in res.problems[0]
