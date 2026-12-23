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


def git_repo(tmp_path, monkeypatch) -> dict[str, str]:
    """A repo where main appended a decision after this branch forked from it."""
    import subprocess

    def run(*args):
        return subprocess.run(["git", *args], cwd=tmp_path, capture_output=True, text=True, check=True).stdout.strip()

    (tmp_path / "data").mkdir()
    log, code = tmp_path / "data" / "decisions.jsonl", tmp_path / "README.md"
    dec = lambda row: json.dumps({"row_id": row, "date": "2026-12-04", "who": "t",
                                  "action": "mark_cap_done", "reason": "r"}) + "\n"
    run("init", "-q", "-b", "main")
    run("config", "user.email", "t@t")
    run("config", "user.name", "t")
    log.write_text(dec("a"))
    code.write_text("one\n")
    run("add", "-A")
    run("commit", "-qm", "fork")
    fork = run("rev-parse", "HEAD")
    run("checkout", "-qb", "branch")
    code.write_text("two\n")  # this branch never opens the log
    run("commit", "-qam", "branch work")
    run("checkout", "-q", "main")
    log.write_text(dec("a") + dec("b"))
    run("commit", "-qam", "a decision lands on main")
    run("checkout", "-q", "branch")
    monkeypatch.setattr(checks, "REPO", tmp_path)
    return {"fork": fork}


def test_the_baseline_is_where_the_branch_forked_not_the_ref_tip(tmp_path, monkeypatch):
    repo = git_repo(tmp_path, monkeypatch)
    assert checks.merge_base("main") == repo["fork"]


def test_a_decision_landing_on_main_is_not_read_as_our_branch_rewriting_the_log(tmp_path, monkeypatch):
    git_repo(tmp_path, monkeypatch)
    # Against main's tip the branch looks as if it had dropped main's new line...
    assert checks.check_append_only("main")[0].problems
    # ...but against the fork point, which is the question being asked, it is clean.
    assert checks.check_append_only(checks.merge_base("main"))[0].problems == []


def test_only_this_branch_s_changes_are_checked(tmp_path, monkeypatch):
    git_repo(tmp_path, monkeypatch)
    log = Path("data/decisions.jsonl")
    assert log in checks.changed_files("main")  # main's own commit counted as ours
    assert log not in checks.changed_files(checks.merge_base("main"))


def test_a_focus_area_with_a_wrong_term_name_is_stopped(tmp_path):
    ols = verify.Ols(cache=tmp_path / "c.json", fetch=lambda c: verify.Term(c, True, "fibroblast"))
    f = tmp_path / "data" / "focus_areas" / "fibroblast.yaml"
    f.parent.mkdir(parents=True)
    f.write_text("focus_id: fibroblast\ncl_id: CL:0000057\ncl_term: smooth muscle cell\nreason: r\n"
                 "added_by: Courtney\nadded_on: '2026-12-07'\n")
    assert any("smooth muscle cell" in p for p in checks.check_file(f, ols).problems)
    f.write_text("focus_id: fibroblast\nreason: r\nadded_by: Courtney\nadded_on: '2026-12-07'\n")
    assert checks.check_file(f, ols).problems  # neither atlas_id nor cl_id


def test_only_the_new_lines_are_fact_checked_when_they_sit_between_old_ones(tmp_path):
    """After a union merge a branch's decisions can come before main's; --since
    passes their line numbers as a set and only those lines get fact checks."""
    ols = verify.Ols(cache=tmp_path / "c.json",
                     fetch=lambda c: verify.Term(c, True, "juxtaglomerular granular cell"))
    log = tmp_path / "data" / "decisions.jsonl"
    log.parent.mkdir()
    wrong = {"row_id": "055_kidney_vsmc-ren", "date": "2026-11-27", "who": "Courtney", "action": "accept_proposal",
             "proposed_cl_id": "CL:0000648", "proposed_cl_term": "kidney granular cell", "reason": "r"}
    log.write_text(json.dumps(wrong) + "\n" + json.dumps(wrong) + "\n" + json.dumps(wrong) + "\n")
    res = checks.check_file(log, ols, decisions_from={2})
    flagged = [p for p in res.problems if "kidney granular cell" in p]
    assert flagged and all("line 2" in p for p in flagged)


def _repro_draft(tmp_path, atlas="reproductive-system", dossier=None, decisions=""):
    from cap_tracking import records

    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": atlas, "atlas_name": "Human Reproductive System Cell Atlas"}, data)
    records.write("population", {"population_id": "pop-200", "atlas_id": atlas,
                                 "labels": [{"label_name": "gland cell"}]}, data)
    records.write("work_item", {"work_item_id": "200_repro_gland", "population_id": "pop-200",
                                "kind": "new_term", "created": "2026-12-23"}, data)
    (data / "decisions.jsonl").write_text(decisions)
    folder = tmp_path / "reports" / "human-reproductive-system-cell-atlas"
    (folder / "cl_term_requests").mkdir(parents=True)
    draft = folder / "cl_term_requests" / "200_repro_gland_ntr.md"
    draft.write_text("# draft\n")
    if dossier:
        (folder / "evidence").mkdir()
        (folder / "evidence" / "200_repro_gland.md").write_text(dossier)
    return draft


AR_SECTION = """# 200_repro_gland

## annotation-check — 2026-12-23

Partial check.

```verdict
step: annotation-check
date: 2026-12-23
verdict: supported in part
confidence: med
confidence_reason: shares only
assumptions: Atlas-reporter's label-match tables taken as correct
next: literature-check
next_reason: papers
versions: Atlas-reporter commit 52cb43d; OLS4 MCP
```
"""


def test_an_unfiled_reproductive_draft_without_atlas_reporter_evidence_warns(tmp_path):
    [w] = checks.atlas_reporter_evidence(_repro_draft(tmp_path))
    assert "no Atlas-reporter evidence" in w and "just atlas-reporter 200_repro_gland" in w
    res = checks.check_file(_repro_draft(tmp_path / "again"), facts=False)
    assert res.problems == [] and len(res.warnings) == 1     # a warning, never a block


def test_a_dossier_citing_an_atlas_reporter_commit_satisfies_it(tmp_path):
    assert checks.atlas_reporter_evidence(_repro_draft(tmp_path, dossier=AR_SECTION)) == []
    without = AR_SECTION.replace("Atlas-reporter commit 52cb43d; ", "")
    assert checks.atlas_reporter_evidence(_repro_draft(tmp_path / "b", dossier=without))


def test_filed_requests_and_other_atlases_are_left_alone(tmp_path):
    filed = json.dumps({"row_id": "200_repro_gland", "date": "2026-12-23", "who": "Courtney", "action": "file_ntr",
                        "reason": "filed", "issue_url": "https://github.com/obophenotype/cell-ontology/issues/1"}) + "\n"
    assert checks.atlas_reporter_evidence(_repro_draft(tmp_path, decisions=filed)) == []
    assert checks.atlas_reporter_evidence(_repro_draft(tmp_path / "gut", atlas="gut")) == []
