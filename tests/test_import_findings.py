from datetime import date
from pathlib import Path

from cap_tracking import decisions, findings, import_findings

TODAY = date(2026, 11, 27)
REAL_XLSX = Path("data/findings_tracker.xlsx")


def test_a_bare_slash_inside_one_name_is_not_split():
    # "Limbus/Sclera Fibroblasts C1/C2" is one label, not three -- the real
    # separator between distinct labels is " / " (spaces), confirmed on the
    # retina rows ("ON-SAC / OFF-SAC").
    row = {"label": "Limbus/Sclera Fibroblasts C1/C2", "cap_url": ""}
    links, notes = import_findings.build_cap_links(row)
    assert len(links) == 1 and links[0]["label_name"] == "Limbus/Sclera Fibroblasts C1/C2"


def test_two_distinct_labels_split_on_slash_with_spaces():
    row = {"label": "ON-SAC / OFF-SAC", "cap_url": ""}
    links, _ = import_findings.build_cap_links(row)
    assert [l["label_name"] for l in links] == ["ON-SAC", "OFF-SAC"]


def test_single_url_single_label():
    row = {"label": "DB5", "cap_url": "https://celltype.info/project/621/dataset/1489/label/300000"}
    links, notes = import_findings.build_cap_links(row)
    assert links == [{"label_name": "DB5", "project_id": "621", "dataset_id": "1489", "label_id": "300000"}]
    assert notes == []


def test_kidney_style_two_labels_two_urls_zip_1to1():
    row = {
        "label": "VSMC_REN / VSMC_REN+",
        "cap_url": "https://celltype.info/project/1006/dataset/3329/label/881842; "
                   "https://celltype.info/project/1006/dataset/3329/label/881988",
        "labelset_name": "coarse_annotation, fine_annotation",
        "markers": "VSMC_REN: REN | VSMC_REN+: REN",
    }
    links, notes = import_findings.build_cap_links(row)
    assert [l["label_name"] for l in links] == ["VSMC_REN", "VSMC_REN+"]
    assert [l["label_id"] for l in links] == ["881842", "881988"]
    assert [l["markers"] for l in links] == ["REN", "REN"]
    assert notes == []


def test_same_single_label_across_two_datasets_repeats_safely():
    row = {
        "label": "DB5",
        "cap_url": "https://celltype.info/project/544/dataset/1153/label/100; "
                   "https://celltype.info/project/544/dataset/1156/label/200",
        "markers": "GRIK1, TRPM1",  # not pipe-split -- one shared value
        "n_cells": "",
    }
    links, notes = import_findings.build_cap_links(row)
    assert [l["dataset_id"] for l in links] == ["1153", "1156"]
    assert all(l["label_name"] == "DB5" and l["markers"] == "GRIK1, TRPM1" for l in links)
    assert notes == []


def test_n_cells_splits_per_link_when_it_matches():
    row = {"label": "Norn_cells",
           "cap_url": "https://celltype.info/project/1006/dataset/3329/label/1; "
                      "https://celltype.info/project/1006/dataset/3330/label/2",
           "n_cells": "77;226"}
    links, _ = import_findings.build_cap_links(row)
    assert [l["n_cells"] for l in links] == [77, 226]


def test_n_cells_left_blank_when_it_is_an_unparseable_range():
    row = {"label": "Cycling", "cap_url": "https://celltype.info/project/1045/dataset/3440/label/1",
           "n_cells": "202-5342"}
    links, _ = import_findings.build_cap_links(row)
    assert "n_cells" not in links[0]


def test_label_major_chunked_identity_is_resolved():
    row = {
        "label": "ON-SAC / OFF-SAC",
        "cap_url": "https://celltype.info/project/544/dataset/1155/label/212732; "
                   "https://celltype.info/project/544/dataset/1156/label/713541; "
                   "https://celltype.info/project/544/dataset/1155/label/212723; "
                   "https://celltype.info/project/544/dataset/1156/label/713519",
        "markers": "ON-SAC: GRAMD2B, COL2A1 | OFF-SAC: SH3BP4, WIF1",
    }
    links, notes = import_findings.build_cap_links(row)
    assert len(links) == 4
    on_sac = [l for l in links if l["label_name"] == "ON-SAC"]
    off_sac = [l for l in links if l["label_name"] == "OFF-SAC"]
    assert {l["dataset_id"] for l in on_sac} == {"1155", "1156"}
    assert {l["dataset_id"] for l in off_sac} == {"1155", "1156"}
    assert all(l["markers"] == "GRAMD2B, COL2A1" for l in on_sac)
    assert all(l["markers"] == "SH3BP4, WIF1" for l in off_sac)
    assert notes == []


def test_single_label_many_labelsets_keeps_cap_ids_but_blanks_labelset():
    # 057_kidney_pod-ecmmodulating's real shape: 1 label, 2 labelsets, 4 urls.
    # Each url's own project/dataset/label id is still unambiguous -- only
    # *which labelset* a given url belongs to can't be said safely.
    row = {"label": "POD_ECMmodulating", "project_id": "1006",
           "cap_url": "; ".join(f"https://celltype.info/project/1006/dataset/{d}/label/{i}"
                                 for d, i in [("3329", "1"), ("3329", "2"), ("3330", "3"), ("3330", "4")]),
           "labelset_name": "coarse_annotation, fine_annotation",
           "markers": "AIF1, SPOCK2"}
    links, notes = import_findings.build_cap_links(row)
    assert len(links) == 4
    assert all(l["label_name"] == "POD_ECMmodulating" and l["markers"] == "AIF1, SPOCK2" for l in links)
    assert {l["dataset_id"] for l in links} == {"3329", "3330"}
    assert all("labelset_name" not in l for l in links)
    assert any("labelset_name" in n and "don't line up" in n for n in notes)


def test_genuinely_unresolvable_grouping_falls_back_to_label_only():
    # More labels than urls can be split into equal, dataset-consistent chunks.
    row = {"label": "A / B / C", "project_id": "574",
           "cap_url": "https://celltype.info/project/574/dataset/1/label/1; "
                      "https://celltype.info/project/574/dataset/2/label/2"}
    links, notes = import_findings.build_cap_links(row)
    assert links == [{"label_name": "A", "project_id": "574"},
                      {"label_name": "B", "project_id": "574"},
                      {"label_name": "C", "project_id": "574"}]
    assert any("don't split cleanly" in n for n in notes)


def test_no_cap_url_records_label_name_and_project_id_only():
    row = {"label": "glandular epithelial cell of endometrial functionalis", "project_id": "", "cap_url": ""}
    links, notes = import_findings.build_cap_links(row)
    assert links == [{"label_name": "glandular epithelial cell of endometrial functionalis"}]
    assert "no cap_url" in notes[0]


# ---- against the real 96-row tracker ----

def test_every_real_row_produces_a_valid_finding(tmp_path):
    results = import_findings.import_all(REAL_XLSX, tmp_path / "findings", tmp_path / "decisions.jsonl", TODAY)
    invalid = [r for r in results if r.status == "invalid"]
    assert invalid == [], invalid
    assert len(results) == 96
    assert all(r.status == "written" for r in results)


def test_kidney_row_migrates_with_two_cap_links_and_three_decisions(tmp_path):
    findings_dir, decisions_path = tmp_path / "findings", tmp_path / "decisions.jsonl"
    import_findings.import_all(REAL_XLSX, findings_dir, decisions_path, TODAY)

    row_id = "055_kidney_vsmc-ren-vsmc-ren"
    f = findings.parse(findings.finding_path(row_id, findings_dir).read_text())
    assert f.problems == []
    assert [l["label_name"] for l in f.fields["cap_links"]] == ["VSMC_REN", "VSMC_REN+"]
    assert f.fields["cap_links"][0]["ontology_assessment"].startswith("Parent term - CL:0000359")
    assert f.fields["class"] == ["mis-mapping"]

    row_decisions = decisions.for_row(row_id, decisions_path)
    # comment_status is "done" in the real xlsx (Maria Keays' CAP feedback was
    # recorded against this row on 2026-11-30), so migration also backfills
    # mark_cap_done alongside set_route/accept_proposal.
    assert [d.action for d in row_decisions] == ["set_route", "accept_proposal", "mark_cap_done"]
    assert row_decisions[0].get("route") == "cap_comment"
    assert row_decisions[1].get("proposed_cl_id") == "CL:0000648"
    assert all(d.get("who") == "migration" and d.get("reason") == import_findings.REASON for d in row_decisions)


def test_a_curator_only_row_still_gets_a_finding(tmp_path):
    # No CAP lookup done yet (no project_id, no cap_url) -- but the curator's
    # own proposed markers and rationale are still real data, carried over.
    findings_dir = tmp_path / "findings"
    import_findings.import_all(REAL_XLSX, findings_dir, tmp_path / "decisions.jsonl", TODAY)
    row_id = "080_human-reproductive-system-cell-atlas_stromal-cell-of-endometrial-functionalis"
    f = findings.parse(findings.finding_path(row_id, findings_dir).read_text())
    assert f.problems == []
    link = f.fields["cap_links"][0]
    assert link["label_name"] == "stromal cell of endometrial functionalis"
    assert "project_id" not in link
    assert link["markers"] == "PDGFRA, DCN, GATA2, HOXD10, HOXA11, F13A1, TUNAR, MMP11"


def test_running_twice_overwrites_nothing_and_reports_the_collisions(tmp_path):
    findings_dir, decisions_path = tmp_path / "findings", tmp_path / "decisions.jsonl"
    import_findings.import_all(REAL_XLSX, findings_dir, decisions_path, TODAY)
    before = findings.finding_path("055_kidney_vsmc-ren-vsmc-ren", findings_dir).read_text()
    before_decisions = decisions_path.read_text()

    results = import_findings.import_all(REAL_XLSX, findings_dir, decisions_path, TODAY)
    assert all(r.status == "exists" for r in results)
    assert findings.finding_path("055_kidney_vsmc-ren-vsmc-ren", findings_dir).read_text() == before
    assert decisions_path.read_text() == before_decisions  # no duplicate decisions appended either


def test_report_mentions_flagged_rows(tmp_path):
    results = import_findings.import_all(REAL_XLSX, tmp_path / "findings", tmp_path / "decisions.jsonl", TODAY)
    report = import_findings.render_report(results, TODAY)
    assert "057_kidney_pod-ecmmodulating" in report
    assert "96 rows read" in report
