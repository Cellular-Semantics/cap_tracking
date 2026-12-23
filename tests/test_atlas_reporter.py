"""atlas_reporter against a fake Atlas-reporter project (no network): the files
are tiny copies of the real ones' shapes, so the label lookup, the extracts
and the digest are checked without touching GitHub."""

import json

import pytest

from cap_tracking import atlas_reporter, records

SHA = "a" * 40
SOURCE = {"repo": "x/y", "branch": "b", "project": "p", "preprint": "inputs/preprint.xml"}

FILES = {
    "reports/cl_new_term_candidates.tsv":
        "\ufeffproposed_label\tatlas_labels\tsuggested_genus_parent\trationale\n"
        "gland cell of endometrial functionalis\tL4:Epi_Fun_Prof; L3:Functionalis glands\tCL:0009084 x\twhy\n"
        "something else\tL4:Other\t\t\n",
    "reports/cl_mapping_revisions.tsv": "cell_label\tsuggested_cl_id\nEpi_Fun_Prof\tCL:1\nOther\tCL:2\n",
    "reports/research_priorities.tsv": "priority\titem\tatlas_labels\nP1\tbasalis vs functionalis\tEpi_Bas; Epi_Fun_Prof\n"
                                       "P2\tother\tOther\n",
    "reports/cl_mapping_triage.md": "# triage\n| `Epi_Fun_Prof` | a note |\n| `Other` | no |\n",
    "cas.json": json.dumps({"annotations": [
        {"labelset": "L4", "cell_label": "Epi_Fun_Prof", "cell_fullname": "Functionalis gland of proliferative phase",
         "n_cells": 100, "synonyms": ["FunProf"], "cell_ontology_term_id": "CL:0009084"},
        {"labelset": "L3", "cell_label": "Functionalis glands", "cell_fullname": "Functionalis glands", "n_cells": 150},
        {"labelset": "L4", "cell_label": "Other", "n_cells": 5}]}),
    "cell_type_annotations.json": json.dumps({"annotations": [
        {"label": "Epi_Fun_Prof", "markers_positive": ["SOX9"], "markers_negative": ["SCGB2A2"]},
        {"label": "Other", "markers_positive": ["X"]}]}),
    "h5ad_obs/coannotation_HCAfine_x_author.csv":
        "celltype_HCA_fine,source_study,source_doi,author_label,n_cells\n"
        "Epi_Fun_Prof,celltype_HECA,\"10.1038/heca (HECA 2024, tentative)\",SOX9_functionalis_II,90\n"
        "Epi_Fun_Prof,celltype_HECA,\"10.1038/heca (HECA 2024, tentative)\",SOX9_basalis,10\n"
        "Other,celltype_HECA,10.1038/heca,Z,5\n",
    "h5ad_obs/coannotation_HCAfine_x_Organ.csv": "celltype_HCA_fine,Organ,n_cells\nEpi_Fun_Prof,Uterus,100\n",
    "h5ad_obs/coannotation_HCAfine_x_Developmental_stage.csv":
        "celltype_HCA_fine,Developmental_stage,n_cells\nEpi_Fun_Prof,Adult,100\n",
    "notes/subatlas_concordance.csv": "labelset,cell_label,source,source_label,purity,coverage\n"
                                      "L4,Epi_Fun_Prof,celltype_HECA,SOX9_functionalis_II,0.9,0.8\n",
    "traversal_output/subjects.json": "[]",
    "paper_corpus.json": json.dumps([{"doi": "10.1038/heca"}]),
    "inputs/preprint.xml": "<article><body><p>Glands of the endometrial functionalis layer shed.</p>"
                           "<p>Unrelated <i>text</i>.</p><p>FunProf cells.</p></body></article>",
}


class FakeFetcher(atlas_reporter.Fetcher):
    def __init__(self):
        self.source, self.sha, self._tree = SOURCE, SHA, None

    def text(self, path):
        return FILES.get(path, "")

    def tree(self):
        return list(FILES) + ["supplements/papers/10.1038_heca/table1.xlsx",
                              "local_index/papers/10.1038_heca/manifest.json"]


def test_a_tracker_label_finds_its_atlas_labels_and_only_their_rows():
    found = atlas_reporter.collect(FakeFetcher(), ["Gland cell of endometrial functionalis"])
    assert found["atlas_labels"] == ["L4:Epi_Fun_Prof", "L3:Functionalis glands"]
    assert [a["cell_label"] for a in found["cas"]] == ["Epi_Fun_Prof", "Functionalis glands"]
    assert [a["label"] for a in found["author_markers"]] == ["Epi_Fun_Prof"]
    assert [r["suggested_cl_id"] for r in found["revisions"]] == ["CL:1"]
    assert [r["priority"] for r in found["priorities"]] == ["P1"]
    assert len(found["coannotation"]["source_atlas_labels"]) == 2
    assert [r["source_label"] for r in found["concordance"]] == ["SOX9_functionalis_II"]
    assert found["triage_lines"] == ["| `Epi_Fun_Prof` | a note |"]


def test_the_preprint_is_searched_by_name_synonym_and_the_terms_words():
    found = atlas_reporter.collect(FakeFetcher(), ["gland cell of endometrial functionalis"])
    assert [m["paragraph"] for m in found["preprint_matches"]] == [1, 3]   # two keywords; a synonym


def test_a_doi_with_a_note_is_split_and_looked_up():
    [paper] = atlas_reporter.collect(FakeFetcher(), ["gland cell of endometrial functionalis"])["papers"]
    assert (paper["doi"], paper["note"], paper["cells"]) == ("10.1038/heca", "HECA 2024, tentative", 100)
    assert paper["in_corpus"] and paper["indexed"] and paper["supplement_files"] == 1


def test_an_unknown_label_finds_nothing_and_the_digest_says_so():
    fetch = FakeFetcher()
    found = atlas_reporter.collect(fetch, ["no such term"])
    assert found["candidates"] == [] and found["atlas_labels"] == []
    assert "No row in" in atlas_reporter.render_digest("200_x_y", ["no such term"], fetch, found, "2026-12-23")


def test_run_writes_the_digest_beside_the_raw_data_and_cites_the_commit(tmp_path):
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "reproductive-system", "atlas_name": "Repro"}, data)
    records.write("population", {"population_id": "pop-200", "atlas_id": "reproductive-system",
                                 "labels": [{"label_name": "gland cell of endometrial functionalis"}]}, data)
    records.write("work_item", {"work_item_id": "200_repro_gland", "population_id": "pop-200",
                                "kind": "new_term", "created": "2026-12-23"}, data)
    digest = atlas_reporter.run("200_repro_gland", data, tmp_path / "reports", FakeFetcher(), "2026-12-23")
    assert digest.parent.name == "atlas_reporter_aaaaaaa" and digest.parent.parent.parent.name == "raw"
    text = digest.read_text()
    assert f"`{SHA}`" in text and "90/100 (90%)" in text and "SCGB2A2" in text
    assert json.loads((digest.parent / "extracts.json").read_text())["commit"] == SHA
    assert (digest.parent / "preprint.txt").read_text().startswith("¶1 Glands")


def test_an_atlas_with_no_project_is_refused(tmp_path):
    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "gut", "atlas_name": "Gut"}, data)
    records.write("population", {"population_id": "pop-200", "atlas_id": "gut", "labels": [{"label_name": "x"}]}, data)
    records.write("work_item", {"work_item_id": "200_gut_x", "population_id": "pop-200", "kind": "mapping_fix",
                                "created": "2026-12-23"}, data)
    with pytest.raises(SystemExit, match="no Atlas-reporter project"):
        atlas_reporter.run("200_gut_x", data, tmp_path / "reports", FakeFetcher())


def test_keywords_drop_generic_words_and_stem():
    assert atlas_reporter.keywords(["glandular epithelial cell of endometrial functionalis"]) == [
        "glandular", "endometri", "functionalis"]
