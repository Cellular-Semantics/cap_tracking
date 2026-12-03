"""`just accept`: a triage candidate becomes a population and a work item."""

import csv
import json
import shutil
from pathlib import Path

import pytest
import yaml

from cap_tracking import accept, decisions, records, verify

REPO = Path(__file__).parents[1]
TODAY = "2026-12-03"
COLUMNS = ["id", "atlas", "project_id", "dataset_ids", "labelset", "label", "n_cells", "current_id",
           "current_term", "proposed_id", "proposed_term", "class", "status", "priority", "signals",
           "tracker_rows", "feedback", "next", "notes"]


def candidate(**kw):
    base = dict(id="T009", atlas="Human Gut Cell Atlas (HGCA) v1", project_id="1070", dataset_ids="3548",
                labelset="hgca_celltype_v1", label="Example Cells", n_cells="2993", current_id="CL:0002204",
                current_term="tuft cell", proposed_id="CL:0019046", proposed_term="intestinal tuft cell",
                class_="under-specific", status="new", priority="med", signals="name-matches-other-term",
                tracker_rows="", feedback="", next="mapping-check", notes="A gut-specific term exists.")
    base.update(kw)
    base["class"] = base.pop("class_")
    return base


def write_candidates(path, rows):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    return path


class FakeCap:
    """resolve/snapshot/feedback in the shapes cap_sync.Cap returns."""

    def __init__(self, status="current", labels=None):
        self.status = status
        self.labels = labels if labels is not None else {
            ("hgca_celltype_v1", "Example Cells"): {
                "id": 952150, "name": "Example Cells", "ontology_term_id": "CL:0002204", "ontology_term": "tuft cell",
                "count": 2993, "marker_genes": ["POU2F3", "TRPM5"], "canonical_marker_genes": ["unknown"],
                "rationale": "Tuft markers", "synonyms": ["unknown"], "ontology_assessment": None}}

    def resolve(self, project, dataset):
        if self.status == "superseded":
            return {"status": "superseded", "current_project": "1099", "current_dataset": "9999"}
        return {"status": self.status}

    def snapshot(self, dataset):
        return {"labels": self.labels}

    def feedback(self, project, dataset):
        return {"952150": [{"type": "refine", "created_at": "2026-11-20T10:00:00", "user": {"displayName": "Maria Keays"},
                            "comment": "Use intestinal tuft cell",
                            "changes": [{"attribute": "ontologyTermId", "from": "CL:0002204", "to": "CL:0019046"}]}]}


TERMS = {"CL:0019046": verify.Term("CL:0019046", True, "intestinal tuft cell"),
         "CL:0002204": verify.Term("CL:0002204", True, "tuft cell")}


@pytest.fixture
def data_dir(tmp_path):
    """A copy of the real tracker data, so accept writes into a scratch data/."""
    d = tmp_path / "data"
    for kind in ("atlases", "populations", "work_items"):
        shutil.copytree(REPO / "data" / kind, d / kind)
    shutil.copy(REPO / "data" / "decisions.jsonl", d / "decisions.jsonl")
    return d


def ols(tmp_path):
    return verify.Ols(cache=tmp_path / "ols.json", fetch=lambda c: TERMS.get(c, verify.Term(c, exists=False)))


def run(tmp_path, data_dir, rows, ids, cap=None, yes=True):
    f = write_candidates(tmp_path / "c.tsv", rows)
    return accept.run(f, ids, "Courtney", "worth fixing", yes=yes, cap=cap or FakeCap(), ols=ols(tmp_path),
                      data_dir=data_dir, today=TODAY)


def next_number(data_dir):
    return max(records.used_numbers(data_dir)) + 1


def test_a_new_candidate_becomes_a_population_and_a_work_item(tmp_path, data_dir, capsys):
    n = next_number(data_dir)
    assert run(tmp_path, data_dir, [candidate()], ["T009"]) == 0
    pop = records.load_all("population", data_dir)[f"pop-{n}"]
    item = records.load_all("work_item", data_dir)[f"{n}_gut_example-cells"]
    assert pop["population_id"] == f"pop-{n}" and item["work_item_id"] == f"{n}_gut_example-cells"
    [label] = pop["labels"]
    assert (label["label_id"], label["cells"], label["evidence_markers"]) == ("952150", 2993, ["POU2F3", "TRPM5"])
    assert "canonical_markers" not in label and "author_synonyms" not in label  # CAP's "unknown" dropped
    assert label["feedback"][0]["fb_author"] == "Maria Keays"
    assert (item["kind"], item["found_by"], item["problem"]) == ("mapping_fix", "triage", ["under-specific"])
    assert (item["proposed_cl_id"], item["proposed_cl_term"]) == ("CL:0019046", "intestinal tuft cell")
    assert "c.tsv T009" in item["found_note"]
    atlas = records.load_all("atlas", data_dir)["gut"]
    assert any(v["project_id"] == "1070" and "3548" in v["dataset_ids"] for v in atlas["cap_versions"])
    [d] = [d for d in decisions.read_all(data_dir / "decisions.jsonl")
           if d.action == "accept_candidate" and d.row_id == f"{n}_gut_example-cells"]
    assert (d.row_id, d.get("who"), d.get("proposed_cl_id")) == (f"{n}_gut_example-cells", "Courtney", "CL:0019046")


def files(data_dir):
    return {p: p.read_bytes() for p in data_dir.rglob("*") if p.is_file()}


def test_without_yes_nothing_is_written(tmp_path, data_dir, capsys):
    before = files(data_dir)
    run(tmp_path, data_dir, [candidate()], ["T009"], yes=False)
    assert files(data_dir) == before
    assert "Dry run" in capsys.readouterr().out


@pytest.mark.parametrize("status", ["tracked", "tracked-needs-update", "dismissed"])
def test_tracked_or_dismissed_candidates_are_refused_with_the_row(tmp_path, data_dir, capsys, status):
    run(tmp_path, data_dir, [candidate(status=status, tracker_rows="070_gut_mid-villus-enterocytes")], ["T009"])
    out = capsys.readouterr().out
    assert "REFUSED" in out and ("070_gut_mid-villus-enterocytes" in out or status == "dismissed")
    assert len(records.load_all("work_item", data_dir)) == len(records.load_all("work_item", REPO / "data"))


def test_a_label_already_in_a_work_item_is_refused(tmp_path, data_dir, capsys):
    cap = FakeCap(labels={("hgca_celltype_v1", "Secretory Progenitors"): {"id": 952111, "name": "Secretory Progenitors"}})
    run(tmp_path, data_dir, [candidate(label="Secretory Progenitors", proposed_id="")], ["T009"], cap=cap)
    assert "already tracked as 071_gut_secretory-progenitors" in capsys.readouterr().out


def test_a_superseded_dataset_stops_and_names_the_current_one(tmp_path, data_dir, capsys):
    run(tmp_path, data_dir, [candidate()], ["T009"], cap=FakeCap(status="superseded"))
    out = capsys.readouterr().out
    assert "REFUSED" in out and "project 1099, dataset 9999" in out


def test_a_label_missing_on_cap_is_refused(tmp_path, data_dir, capsys):
    run(tmp_path, data_dir, [candidate()], ["T009"], cap=FakeCap(labels={}))
    assert "no single label of that name" in capsys.readouterr().out


def test_a_made_up_proposed_term_is_refused(tmp_path, data_dir, capsys):
    run(tmp_path, data_dir, [candidate(proposed_id="CL:9999999", proposed_term="imaginary cell")], ["T009"])
    out = capsys.readouterr().out
    assert "REFUSED" in out and "not a CL term" in out


def test_new_term_candidates_become_new_term_work_items_and_numbers_increase(tmp_path, data_dir):
    cap = FakeCap(labels={("hgca_celltype_v1", "Example Cells"): FakeCap().labels[("hgca_celltype_v1", "Example Cells")],
                          ("hgca_celltype_v1", "Regulatory Example"): {"id": 999160, "name": "Regulatory Example",
                                                               "ontology_term_id": "CL:0000815"}})
    rows = [candidate(), candidate(id="T016", label="Regulatory Example", class_="new-term-needed", proposed_id="", proposed_term="")]
    n = next_number(data_dir)
    assert run(tmp_path, data_dir, rows, ["T009", "T016"], cap=cap) == 0
    items = records.load_all("work_item", data_dir)
    assert items[f"{n + 1}_gut_regulatory-example"]["kind"] == "new_term"
    new = set(items) - set(records.load_all("work_item", REPO / "data"))
    assert new == {f"{n}_gut_example-cells", f"{n + 1}_gut_regulatory-example"}


def test_accepted_records_pass_the_repo_checks(tmp_path, data_dir):
    from cap_tracking import checks

    n = next_number(data_dir)
    run(tmp_path, data_dir, [candidate()], ["T009"])
    for kind, rid in (("population", f"pop-{n}"), ("work_item", f"{n}_gut_example-cells"), ("atlas", "gut")):
        for p in [records.path_for(kind, rid, data_dir)]:
            assert records.check_file(p, kind) == [], p
            r = verify.check_file(p, ols(tmp_path))
            assert r.problems == [], r.problems
