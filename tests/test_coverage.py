"""The coverage sweep (cap_tracking.coverage), offline: fake CAP, fake OLS4,
everything written under tmp_path."""

import csv

import yaml

from cap_tracking import coverage, records, verify

TERMS = {
    "CL:0000057": verify.Term("CL:0000057", True, "fibroblast"),
    "CL:0000115": verify.Term("CL:0000115", True, "endothelial cell"),
    "CL:4033097": verify.Term("CL:4033097", True, "Schlemm's canal endothelial cell"),
    "CL:1000347": verify.Term("CL:1000347", True, "crypt top colonocyte"),
}


def ols():
    return verify.Ols(fetch=lambda c: TERMS.get(c, verify.Term(c, exists=False)))


def name_of(curie):
    return TERMS.get(curie, verify.Term(curie, False)).label


def lab(name, cl, term, count=10, **kw):
    return {"id": name, "name": name, "full_name": term, "count": count,
            "ontology_term_id": cl, "ontology_term": term, **kw}


DATASETS = {
    "1": {"name": "d1", "labelsets": [
        {"name": "fine", "mode": "cell-labels", "labels": [
            lab("Fibroblasts", "CL:0000057", "fibroblast", 100),
            lab("Schlemm", "CL:0000115", "endothelial cell", 5),
            lab("Colonocytes", "CL:1000347", "colonocyte", 7)]},
        {"name": "cell_type", "mode": "cell-labels", "labels": [lab("fibroblast", "CL:0000057", "fibroblast")]},
    ]},
    "2": {"name": "d2", "labelsets": [
        {"name": "fine", "mode": "cell-labels", "labels": [
            lab("Schlemm", "CL:4033097", "Schlemm's canal endothelial cell", 2)]},
    ]},
}


def setup(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "eye", "atlas_name": "Eye",
                            "cap_versions": [{"project_id": "9", "dataset_ids": ["1", "2"]}]}, data)
    (data / "work_items").mkdir(parents=True)
    (data / "populations").mkdir(parents=True)
    (data / "decisions.jsonl").write_text("")
    return data


def run_sweep(data, tmp_path, datasets=DATASETS, today="2026-12-08"):
    listing = [{"project_id": "9", "project_name": "Eye atlas", "dataset_id": d} for d in datasets]
    return coverage.sweep(today=today, hints=False, data_dir=data, raw_dir=tmp_path / "raw",
                          list_datasets=lambda: listing, read=lambda d, refresh=False: datasets[d])


def test_labels_merge_into_cell_sets_and_the_majority_term_wins():
    sets = coverage.cell_sets("eye", DATASETS)
    schlemm = next(c for c in sets if c["label"] == "Schlemm")
    assert schlemm["dataset_ids"] == ["1", "2"]
    assert schlemm["cells"] == 7
    assert schlemm["cap_cl_id"] == "CL:0000115"  # 5 cells against 2
    assert schlemm["other_cap_cl_ids"] == ["CL:4033097"]


def test_cellxgene_cell_type_labelsets_are_left_out():
    sets = coverage.cell_sets("eye", DATASETS)
    cxg = next(c for c in sets if c["labelset"] == "cell_type")
    assert "CELLxGENE" in cxg["excluded_reason"]


def test_the_rule_needs_the_terms_current_name_not_just_caps():
    sets = coverage.cell_sets("eye", DATASETS)
    coverage.carry_forward(sets, [], "2026-12-08", name_of=name_of)
    by = {c["label"]: c for c in sets}
    assert by["Fibroblasts"]["category"] == "exact" and by["Fibroblasts"]["judged_by"] == "rule"
    # CAP says "colonocyte", but CL now calls CL:1000347 "crypt top colonocyte": a person judges it.
    assert "category" not in by["Colonocytes"]
    assert "category" not in by["Schlemm"]


def test_the_name_rule_keeps_greek_letters_and_marker_signs():
    # Dropping γδ made "γδ T cells" look like plain "T cell": an under-specific
    # label judged exact.
    assert not coverage.name_is_term("γδ T cells", "T cell")
    assert coverage.name_is_term("γδ T cells", "gamma-delta T cell")
    assert coverage.name_is_term("αβ T cells", "alpha-beta T cell")
    # A marker's sign is part of the name, spelled out as CL spells it.
    assert coverage.name_is_term("CD14+ monocytes", "CD14-positive monocyte")
    assert not coverage.name_is_term("CD16- monocytes", "CD16 monocyte")
    assert not coverage.name_is_term("CD56⁺CD16⁻ NK cells", "CD56⁺CD16⁺ NK cells")
    # Hyphens inside words, typographic dashes and accents are punctuation.
    assert coverage.name_is_term("Gamma–delta T cells", "gamma-delta T cell")
    assert coverage.name_is_term("Müller glia", "Muller glia")


def test_the_name_rule_never_guesses_at_a_character_it_cannot_read():
    assert coverage._ascii("γδ") == " gamma  delta "
    assert coverage._ascii("T cells ★") is None
    assert not coverage.name_is_term("T cells ★", "T cell")
    assert not coverage.name_is_term("", "T cell") and not coverage.name_is_term("T cells", "")


def test_the_name_rule_still_ignores_case_and_plurals():
    assert coverage.name_is_term("Fibroblasts", "fibroblast")
    assert coverage.name_is_term("B CELLS", "B cell")
    assert not coverage.name_is_term("Glass cells", "Glas cell")   # "ss" is not a plural


def test_a_judgement_is_kept_while_caps_term_is_unchanged_and_cleared_when_it_changes():
    old = [{"labelset": "fine", "label": "Schlemm", "category": "better_term_exists",
            "better_cl_id": "CL:4033097", "judged_cap_cl_id": "CL:0000115", "judged_by": "Claude"}]
    sets = coverage.cell_sets("eye", DATASETS)
    assert coverage.carry_forward(sets, old, "2026-12-08", name_of=name_of) == []
    assert next(c for c in sets if c["label"] == "Schlemm")["category"] == "better_term_exists"

    changed = {**DATASETS, "1": {**DATASETS["1"], "labelsets": [
        {"name": "fine", "mode": "cell-labels", "labels": [lab("Schlemm", "CL:4033097", "x", 50)]}]}}
    sets = coverage.cell_sets("eye", changed)
    msgs = coverage.carry_forward(sets, old, "2026-12-08", name_of=name_of)
    assert len(msgs) == 1 and "CAP's term changed" in msgs[0]
    assert "category" not in next(c for c in sets if c["label"] == "Schlemm")


def test_counts_put_a_proposed_term_under_proposed():
    cov = {"atlas_id": "eye", "cell_sets": [
        {"labelset": "fine", "label": "A", "cap_cl_id": "CL:1", "category": "exact"},
        {"labelset": "fine", "label": "B", "cap_cl_id": "CL:2", "category": "better_term_exists"},
        {"labelset": "fine", "label": "C", "cap_cl_id": "CL:3", "category": "need_new_term", "new_term_kind": "state"},
        {"labelset": "fine", "label": "D", "cap_cl_id": "CL:4", "category": "need_new_term", "new_term_kind": "type"},
        {"labelset": "fine", "label": "E"},
        {"labelset": "cell_type", "label": "F", "excluded_reason": "x"},
    ]}
    n = coverage.count(cov, {("eye", "fine", "D"): {"CL:9"}, ("eye", "fine", "A"): {"CL:1"}})
    assert n == {"atlas_id": "eye", "cell_sets_counted": 5, "exact": 1, "proposed": 1, "better_term_exists": 1,
                 "need_new_term": 0, "need_new_term_state": 1, "not_a_single_type": 0, "unjudged": 1,
                 "excluded": 1}


def test_sweep_then_judge_end_to_end(tmp_path, monkeypatch):
    data = setup(tmp_path, monkeypatch)
    monkeypatch.setattr(coverage, "current_name", name_of)
    assert run_sweep(data, tmp_path) == 0

    cov = yaml.safe_load((data / "coverage" / "eye.yaml").read_text())
    assert [c["label"] for c in cov["cell_sets"]] == ["Fibroblasts", "Schlemm", "Colonocytes", "fibroblast"]
    snap = yaml.safe_load((data / "coverage_snapshots" / "2026-12-08.yaml").read_text())
    assert snap["atlas_counts"][0]["unjudged"] == 2

    to_judge = tmp_path / "raw" / "2026-12-08_to_judge.tsv"
    rows = list(csv.DictReader(to_judge.open(), delimiter="\t"))
    assert [r["label"] for r in rows] == ["Schlemm", "Colonocytes"]

    # A made-up id: nothing is written.
    rows[0].update(category="better_term_exists", better_cl_id="CL:9999999", better_cl_term="made up")
    write_tsv(to_judge, rows)
    assert coverage.judge(to_judge, "Claude", "2026-12-08", data, ols=ols()) == 1
    assert yaml.safe_load((data / "coverage" / "eye.yaml").read_text()) == cov

    rows[0].update(better_cl_id="CL:4033097", better_cl_term="Schlemm's canal endothelial cell")
    rows[1].update(category="better_term_exists", better_cl_id="CL:1000347", better_cl_term="colonocyte")
    write_tsv(to_judge, rows)
    assert coverage.judge(to_judge, "Claude", "2026-12-08", data, ols=ols()) == 1  # wrong name for CL:1000347

    rows[1].update(category="need_new_term", better_cl_id="", better_cl_term="", new_term_kind="type")
    write_tsv(to_judge, rows)
    assert coverage.judge(to_judge, "Claude", "2026-12-08", data, ols=ols()) == 0
    cov = yaml.safe_load((data / "coverage" / "eye.yaml").read_text())
    schlemm = next(c for c in cov["cell_sets"] if c["label"] == "Schlemm")
    assert schlemm["judged_cap_cl_id"] == "CL:0000115" and schlemm["judged_by"] == "Claude"

    # The next sweep keeps both judgements and has nothing to judge.
    assert run_sweep(data, tmp_path, today="2026-12-09") == 0
    assert list(csv.DictReader((tmp_path / "raw" / "2026-12-09_to_judge.tsv").open(), delimiter="\t")) == []
    snap = yaml.safe_load((data / "coverage_snapshots" / "2026-12-09.yaml").read_text())
    assert snap["atlas_counts"][0] == {
        "atlas_id": "eye", "cell_sets_counted": 3, "exact": 1, "proposed": 0, "better_term_exists": 1,
        "need_new_term": 1, "need_new_term_state": 0, "not_a_single_type": 0, "unjudged": 0, "excluded": 1}


def test_an_hca_project_in_no_atlas_must_be_named_first(tmp_path, monkeypatch):
    data = setup(tmp_path, monkeypatch)
    listing = [{"project_id": "77", "project_name": "New atlas", "dataset_id": "1"}]
    run = dict(today="2026-12-08", hints=False, data_dir=data, raw_dir=tmp_path / "raw",
               list_datasets=lambda: listing, read=lambda d, refresh=False: DATASETS[d])
    assert coverage.sweep(**run) == 1
    assert not (data / "coverage").exists()
    monkeypatch.setattr(coverage, "current_name", name_of)
    assert coverage.sweep(new_atlas={"77": "new-one"}, **run) == 0
    assert (data / "atlases" / "new-one.yaml").exists()


def write_tsv(path, rows):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=coverage.TO_JUDGE_COLUMNS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def test_cell_sets_with_a_work_item_are_matched_by_labelset_and_label(tmp_path, monkeypatch):
    data = setup(tmp_path, monkeypatch)
    (data / "populations" / "pop-001.yaml").write_text(yaml.safe_dump({
        "population_id": "pop-001", "atlas_id": "eye",
        "labels": [{"labelset_name": "fine", "label_name": "Schlemm"}]}))
    (data / "work_items" / "001_eye_schlemm.yaml").write_text(yaml.safe_dump({
        "work_item_id": "001_eye_schlemm", "population_id": "pop-001", "kind": "mapping_fix"}))
    keys = coverage.tracked(data)
    assert keys == {("eye", "fine", "Schlemm")}
    cov = {"atlas_id": "eye", "cell_sets": [
        {"labelset": "fine", "label": "Schlemm"}, {"labelset": "fine", "label": "Other"},
        {"labelset": "other", "label": "Schlemm"},
        {"labelset": "fine", "label": "Schlemm", "excluded_reason": "x"}]}
    assert coverage.with_work_item(cov, keys) == 1
