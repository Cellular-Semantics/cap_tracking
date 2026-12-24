"""cl_review: the weekly CL scan's review list and issue, against a fake OLS4."""

from pathlib import Path

from cap_tracking import checks, cl_review, decisions, records, verify

ROW = "200_kidney_vsmc-ren"
TERMS = {
    "CL:0000359": verify.Term("CL:0000359", True, "vascular associated smooth muscle cell"),
    "CL:0000648": verify.Term("CL:0000648", True, "juxtaglomerular granular cell"),
    "CL:1000347": verify.Term("CL:1000347", True, "crypt top colonocyte"),
    "CL:0000041": verify.Term("CL:0000041", True, "old term", obsolete=True, replaced_by="CL:0000057"),
    "CL:0019057": verify.Term("CL:0019057", True, "conjunctival melanocyte", unreleased=True),
}


def ols(tmp_path, terms=TERMS):
    return verify.Ols(cache=tmp_path / "cache.json", fetch=lambda c: terms.get(c, verify.Term(c, False)))


def make(tmp_path, cap_id="CL:0000359", cap_term="vascular associated smooth muscle cell", **item) -> Path:
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "kidney", "atlas_name": "Kidney atlas",
                            "cap_versions": [{"project_id": "1073", "dataset_ids": ["3565"]}]}, data)
    label = {"project_id": "1073", "dataset_id": "3565", "labelset_name": "l", "label_id": "1",
             "label_name": "VSMC_REN", "current_cl_id": cap_id, "current_cl_term": cap_term}
    records.write("population", {"population_id": "pop-200", "atlas_id": "kidney", "labels": [label]}, data)
    records.write("work_item", {"work_item_id": ROW, "population_id": "pop-200", "kind": "mapping_fix",
                                "created": "2026-12-03", **item}, data)
    (data / "decisions.jsonl").touch()
    return data


def decide(data, **fields):
    assert decisions.append({"date": "2026-12-16", "who": "Courtney", "reason": "r", **fields},
                            data / "decisions.jsonl") == []


def kinds(data, tmp_path, terms=TERMS):
    return {(c.kind, c.cl_id) for c in cl_review.collect(ols(tmp_path, terms), data)}


def test_nothing_to_review_when_every_name_matches(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648", proposed_cl_term="juxtaglomerular granular cell")
    assert kinds(data, tmp_path) == set()


def test_a_proposal_under_an_old_name_is_ours_to_fix(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648", proposed_cl_term="kidney granular cell")
    [c] = cl_review.collect(ols(tmp_path), data)
    assert (c.kind, c.cl_id, c.note) == ("proposal", "CL:0000648", "stored under an old name")


def test_two_ids_in_one_proposal_need_a_choice(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648 / CL:1000347", proposed_cl_term="one or the other")
    assert kinds(data, tmp_path) == {("proposal", "CL:0000648"), ("proposal", "CL:1000347")}


def test_only_the_current_proposal_counts(tmp_path):
    # A decision a later one replaced never comes back for review.
    data = make(tmp_path)
    decide(data, row_id=ROW, action="accept_proposal", proposed_cl_id="CL:0000648", proposed_cl_term="kidney granular cell")
    assert kinds(data, tmp_path) == {("proposal", "CL:0000648")}
    decide(data, row_id=ROW, action="accept_proposal", proposed_cl_id="CL:0000648",
           proposed_cl_term="juxtaglomerular granular cell")
    assert kinds(data, tmp_path) == set()


def test_cap_renames_and_obsolete_ids_are_found(tmp_path):
    assert kinds(make(tmp_path, cap_id="CL:1000347", cap_term="colonocyte"), tmp_path) == {("renamed", "CL:1000347")}
    assert kinds(make(tmp_path / "b", cap_id="CL:0000041", cap_term="old term"), tmp_path) == {("obsolete", "CL:0000041")}


def test_a_blocked_item_waits_then_its_term_is_released(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0019057", proposed_cl_term="conjunctival melanocyte")
    decide(data, row_id=ROW, action="set_route", route="blocked")
    assert kinds(data, tmp_path) == {("waiting", "CL:0019057")}
    released = {**TERMS, "CL:0019057": verify.Term("CL:0019057", True, "conjunctival melanocyte")}
    assert kinds(data, tmp_path / "later", released) == {("released", "CL:0019057")}


def test_a_review_clears_a_change_until_cl_renames_the_term_again(tmp_path):
    data = make(tmp_path, cap_id="CL:1000347", cap_term="colonocyte")
    changes = cl_review.collect(ols(tmp_path), data)
    decide(data, row_id="CL:1000347", action="review_cl_change", reviewed_cl_term="crypt top colonocyte",
           review_outcome="keep")
    done = cl_review.reviews(decisions.read_all(data / "decisions.jsonl"))
    assert cl_review.to_review(changes, done) == []
    renamed = {**TERMS, "CL:1000347": verify.Term("CL:1000347", True, "upper crypt colonocyte")}
    assert len(cl_review.to_review(cl_review.collect(ols(tmp_path / "x", renamed), data), done)) == 1


def test_a_review_never_clears_our_own_proposal(tmp_path):
    data = make(tmp_path, proposed_cl_id="CL:0000648", proposed_cl_term="kidney granular cell")
    decide(data, row_id="CL:0000648", action="review_cl_change", reviewed_cl_term="juxtaglomerular granular cell",
           review_outcome="keep")
    done = cl_review.reviews(decisions.read_all(data / "decisions.jsonl"))
    assert len(cl_review.to_review(cl_review.collect(ols(tmp_path), data), done)) == 1


def test_a_review_needs_its_term_name_and_outcome():
    problems = decisions.validate({"row_id": "CL:1000347", "date": "2026-12-16", "who": "Maria",
                                   "action": "review_cl_change", "reason": "r"})
    assert any("reviewed_cl_term" in p for p in problems) and any("review_outcome" in p for p in problems)


def test_a_review_is_about_a_cl_id_not_a_work_item(tmp_path, monkeypatch):
    data = make(tmp_path)
    decide(data, row_id="CL:1000347", action="review_cl_change", reviewed_cl_term="t", review_outcome="keep")
    decide(data, row_id="colonocytes", action="review_cl_change", reviewed_cl_term="t", review_outcome="keep")
    monkeypatch.setattr(checks, "REPO", tmp_path)
    problems = checks.check_references(Path("data/decisions.jsonl")).problems
    assert len(problems) == 1 and "must be the CL id" in problems[0]


def test_the_issue_lists_what_to_review_and_says_what_is_new(tmp_path):
    data = make(tmp_path, cap_id="CL:1000347", cap_term="colonocyte",
                proposed_cl_id="CL:0000648", proposed_cl_term="kidney granular cell")
    changes = cl_review.collect(ols(tmp_path), data)
    title, body, n = cl_review.issue(changes, {}, today="2026-12-21")
    assert n == 2 and title == "CL scan: 2 to review"
    assert body.index("our own proposals") < body.index("CAP shows a different name")
    assert '**CL:1000347** now *crypt top colonocyte* (shown as "colonocyte")' in body
    assert cl_review.new_since(body, changes, {}) == []
    last_week = cl_review.issue(changes[:1], {}, today="2026-12-14")[1]
    assert [c.cl_id for c in cl_review.new_since(last_week, changes, {})] == [changes[1].cl_id]
    assert cl_review.issue([], {})[:3:2] == ("CL scan: nothing to review", 0)


def test_an_awaiting_release_item_is_listed_released_when_its_term_is(tmp_path):
    # The term is named only in waiting_for: a new-term item has no proposal of its own.
    data = make(tmp_path)
    decide(data, row_id=ROW, action="set_route", route="awaiting_release", waiting_for="CL:0019057")
    assert kinds(data, tmp_path) == {("waiting", "CL:0019057")}
    released = {**TERMS, "CL:0019057": verify.Term("CL:0019057", True, "conjunctival melanocyte")}
    assert kinds(data, tmp_path / "later", released) == {("released", "CL:0019057")}


def test_an_awaiting_release_item_waiting_on_an_issue_url_lists_nothing(tmp_path):
    data = make(tmp_path)
    decide(data, row_id=ROW, action="set_route", route="awaiting_release",
           waiting_for="https://github.com/obophenotype/cell-ontology/issues/3937")
    assert kinds(data, tmp_path) == set()
