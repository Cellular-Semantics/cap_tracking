"""Dry run of the one-time migration from data/findings/*.yaml to
atlases/populations/work_items, against the real 98 findings, into a
temporary folder. Written before the migration itself: this is its spec.

What it pins down:
- Nothing is lost silently. Every old field has a destination in the new
  schemas, or is on ALLOWED_DROPS below with a reason; and every CAP fact
  on every old cap_link arrives on the matching new label.
- Rows that need a person's judgment are held back and reported, not guessed.
- Everything written validates, and every reference resolves.
- data/ is only read, never written.
"""

from functools import cache
from hashlib import sha256
from pathlib import Path

import pytest
import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime.utils.schemaview import SchemaView

from cap_tracking import decisions, findings

migrate_populations = pytest.importorskip("cap_tracking.migrate_populations")

REPO = Path(__file__).parents[1]
SCHEMAS = REPO / "src" / "cap_tracking" / "schemas"
FINDINGS_DIR = REPO / "data" / "findings"
DECISIONS = REPO / "data" / "decisions.jsonl"

# Old fields allowed to go nowhere. Anything else needs a destination.
ALLOWED_DROPS = {
    "Finding.feedback_filed": "legacy summary, superseded by per-comment feedback",
    "Finding.feedback_scope": "legacy summary, superseded by per-comment feedback",
    "Finding.dataset_name": "generated from CAP by dataset id, not stored",
}

# Rows needing a person, and why. From the real data as of 2026-12-01.
HELD_BACK = {
    "022_ocular-surface_epi-pmc-epi-tdc-pmc": ["bundle", "both"],
    "023_ocular-surface_limbus-epi-limbus-epi-c1-c2": ["bundle"],
    "055_kidney_vsmc-ren-vsmc-ren": ["bundle"],
    "075_optic-nerve_db4a-db4b": ["bundle"],
    "031_rpe-choroid_11-fibroblast-labels-pi16-rationale-temp": ["several labels in one name"],
    "049_retina_hac-10-labels-gabaergic-glycinergic-amac": ["several labels in one name", "blocked"],
    "056_kidney_norn-cells": ["both"],
    "070_gut_mid-villus-enterocytes": ["both"],
    "071_gut_secretory-progenitors": ["both"],
    "014_optic-nerve_fibro-x": ["blocked"],
    "025_ocular-surface_unknown-epithelium": ["blocked"],
    "026_ocular-surface_fetal-epi-lsc-lpc": ["blocked"],
    "074_gut_contractile-pericytes": ["skip"],
}

# Decisions whose finding was retired by the DB4a/DB4b and ON-SAC/OFF-SAC split.
ORPHAN_DECISIONS = {"045_retina_on-sac-off-sac", "046_retina_db4a-db4b"}


def fingerprint(paths) -> dict[str, str]:
    return {str(p): sha256(p.read_bytes()).hexdigest() for p in paths}


@pytest.fixture(scope="module")
def run(tmp_path_factory):
    out = tmp_path_factory.mktemp("migrated")
    before = fingerprint([*FINDINGS_DIR.glob("*.yaml"), DECISIONS])
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, out, cap=None)
    after = fingerprint([*FINDINGS_DIR.glob("*.yaml"), DECISIONS])
    return report, out, before, after


def written(out: Path, kind: str) -> dict[str, dict]:
    return {p.stem: yaml.safe_load(p.read_text()) for p in sorted((out / kind).glob("*.yaml"))}


def old(row_id: str) -> dict:
    return findings.parse(findings.finding_path(row_id, FINDINGS_DIR).read_text()).fields


@cache
def validator(schema: str) -> Validator:
    return Validator(str(SCHEMAS / schema), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


# ---- nothing lost silently ----

def old_slots() -> set[str]:
    sv = SchemaView(str(SCHEMAS / "finding.yaml"))
    return {f"{cls}.{slot}" for cls in ("Finding", "CapLink", "Feedback") for slot in sv.class_slots(cls)}


def test_field_map_covers_every_old_field():
    assert set(migrate_populations.FIELD_MAP) == old_slots()


def test_every_destination_exists_in_the_new_schemas():
    views = [SchemaView(str(SCHEMAS / s)) for s in ("population.yaml", "work_item.yaml")]
    for source, dest in migrate_populations.FIELD_MAP.items():
        if dest is None:
            assert source in ALLOWED_DROPS, f"{source} is dropped but not on ALLOWED_DROPS"
            continue
        for target in ([dest] if isinstance(dest, str) else dest):
            cls, slot = target.split(".")
            assert any(cls in v.all_classes() and slot in v.class_slots(cls) for v in views), \
                f"{source} -> {target}: no such class/slot in the new schemas"


def test_every_old_class_value_is_mapped():
    sv = SchemaView(str(SCHEMAS / "finding.yaml"))
    assert set(migrate_populations.CLASS_MAP) == set(sv.get_enum("FindingClass").permissible_values)


# ---- held back, not guessed ----

def test_judgment_rows_are_held_back_with_reasons(run):
    report, out, *_ = run
    assert set(report.held_back) == set(HELD_BACK)
    for row_id, keywords in HELD_BACK.items():
        reasons = " ".join(report.held_back[row_id])
        assert all(k in reasons for k in keywords), f"{row_id}: {report.held_back[row_id]}"
    assert not set(HELD_BACK) & set(written(out, "work_items"))


def test_every_other_row_becomes_one_population_and_one_work_item(run):
    report, out, *_ = run
    expected = set(findings.find_findings(FINDINGS_DIR)) - set(HELD_BACK)
    items, pops = written(out, "work_items"), written(out, "populations")
    assert set(items) == expected
    assert {i["population_id"] for i in items.values()} == set(pops)
    assert all(i["population_id"] == f"pop-{rid[:3]}" for rid, i in items.items())


def test_orphan_decisions_are_reported(run):
    report, *_ = run
    assert set(report.orphan_decisions) == ORPHAN_DECISIONS


def test_report_names_every_held_back_row(run):
    report, *_ = run
    text = report.render()
    assert all(row_id in text for row_id in HELD_BACK)


# ---- valid and connected ----

@pytest.mark.parametrize("kind,schema,target", [("atlases", "population.yaml", "Atlas"),
                                                 ("populations", "population.yaml", "Population"),
                                                 ("work_items", "work_item.yaml", "WorkItem")])
def test_everything_written_validates(run, kind, schema, target):
    _, out, *_ = run
    for name, data in written(out, kind).items():
        problems = [r.message for r in validator(schema).validate(data, target).results]
        assert problems == [], f"{kind}/{name}: {problems}"


def test_references_resolve(run):
    _, out, *_ = run
    atlases, pops = written(out, "atlases"), written(out, "populations")
    assert {p["atlas_id"] for p in pops.values()} == set(atlases)


def test_every_decision_points_at_something(run):
    report, out, *_ = run
    known = set(written(out, "work_items")) | set(HELD_BACK) | ORPHAN_DECISIONS
    assert {d.row_id for d in decisions.read_all(DECISIONS)} <= known


# ---- values carried, not just fields ----

def test_no_labels_or_comments_go_missing(run):
    _, out, *_ = run
    items = written(out, "work_items")
    old_links = [link for rid in items for link in old(rid)["cap_links"]]
    new_labels = [label for p in written(out, "populations").values() for label in p["labels"]]
    assert len(new_labels) == len(old_links)
    assert sum(len(lb.get("feedback", [])) for lb in new_labels) == \
        sum(len(link.get("feedback", [])) for link in old_links)


def gene_list(text) -> list[str]:
    return [g.strip() for g in str(text).split(",") if g.strip()]


def test_every_label_keeps_its_own_cap_facts(run):
    _, out, *_ = run
    pops = written(out, "populations")
    for rid in written(out, "work_items"):
        labels = pops[f"pop-{rid[:3]}"]["labels"]
        for link, label in zip(old(rid)["cap_links"], labels, strict=True):
            assert label["label_name"] == link["label_name"], rid
            for old_key, new_key in (("n_cells", "cells"), ("rationale", "author_rationale"),
                                     ("synonyms", "author_synonyms"), ("ontology_assessment", "ontology_assessment")):
                assert label.get(new_key) == link.get(old_key), f"{rid}: {old_key}"
            for old_key, new_key in (("markers", "evidence_markers"), ("canonical_markers", "canonical_markers")):
                assert label.get(new_key, []) == gene_list(link.get(old_key, "")), f"{rid}: {old_key}"


def test_retina_db5(run):
    _, out, *_ = run
    pop, item = written(out, "populations")["pop-039"], written(out, "work_items")["039_retina_db5"]
    assert [lb["dataset_id"] for lb in pop["labels"]] == ["1154", "1156"]
    for lb in pop["labels"]:
        assert lb["cells"] == 52358
        assert lb["feedback"][0]["fb_author"] == "Maria Keays"
        assert lb["current_cl_id"] == "CL:0004215"
        assert lb["evidence_markers"] == ["CDH18", "COL19A1", "DOK5", "HDAC2-AS2", "HS3ST5"]
        assert lb["canonical_markers"] == ["MYO16"]
    assert item["kind"] == "mapping_fix"
    assert item["problem"] == ["mis-mapping"]
    assert item["source_tags"] == ["OLS", "CAS"]


def test_label_only_new_term_with_a_merged_ntr(run):
    _, out, *_ = run
    rid = "080_human-reproductive-system-cell-atlas_stromal-cell-of-endometrial-functionalis"
    pop, item = written(out, "populations")["pop-080"], written(out, "work_items")[rid]
    [label] = pop["labels"]
    assert label["label_name"] == "stromal cell of endometrial functionalis"
    assert not {"project_id", "dataset_id", "label_id"} & set(label)
    assert label["current_cl_id"] == "CL:0002255"
    assert item["kind"] == "new_term"
    assert item["found_by"] == "curators_term_list"
    assert item["problem"] == ["new-term-needed"]
    assert item["new_term_request"]["github_issue_state"] == "closed"
    assert item["new_term_request"]["closing_pr"] == "https://github.com/obophenotype/cell-ontology/pull/3834"


def test_cell_counts_stay_per_dataset_when_they_differ(run):
    _, out, *_ = run
    old_counts = sorted(link["n_cells"] for link in old("006_trabecular-meshwork_uveal-melanocyte")["cap_links"])
    new_counts = sorted(lb["cells"] for lb in written(out, "populations")["pop-006"]["labels"])
    assert len(set(old_counts)) > 1
    assert new_counts == old_counts


# ---- read-only ----

def test_data_is_only_read(run):
    _, out, before, after = run
    assert before == after
    assert not (FINDINGS_DIR.parent / "atlases").exists()
    assert not (FINDINGS_DIR.parent / "populations").exists()
    assert not (FINDINGS_DIR.parent / "work_items").exists()


# ---- with CAP: CAP's facts win, and disagreements are reported ----

class FakeCap:
    """CAP's facts for the labels given; None for any other label, meaning
    CAP had nothing to say, so the old file's values stay. Field names are
    the ones CAP's own dataset query returns."""

    def __init__(self, overrides: dict):
        self.overrides = overrides

    def label(self, dataset_id: str, label_id: str) -> dict | None:
        return self.overrides.get((dataset_id, label_id))


def test_cap_facts_replace_the_old_copy_and_differences_are_reported(tmp_path):
    cap = FakeCap({("1154", "211298"): {"ontology_term_id": "CL:4033085", "ontology_term": "diffuse bipolar 5 cell",
                                         "marker_genes": ["CDH18"], "canonical_marker_genes": ["MYO16"],
                                         "count": 52000, "rationale": "x", "synonyms": ["DB5 cell"]}})
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, tmp_path, cap=cap)
    pop = written(tmp_path, "populations")["pop-039"]
    assert pop["labels"][0]["cells"] == 52000
    assert ("pop-039", "cells") in {(m[0], m[1]) for m in report.mismatches}


def test_a_label_id_that_now_names_another_label_is_reported_not_applied(tmp_path):
    cap = FakeCap({("1154", "211298"): {"name": "DB6", "labelset_name": "author_cell_type", "count": 1}})
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, tmp_path, cap=cap)
    assert [(m[0], m[3], m[4]) for m in report.name_mismatches] == \
        [("pop-039", "author_cell_type/DB5", "author_cell_type/DB6")]
    assert written(tmp_path, "populations")["pop-039"]["labels"][0]["cells"] == 52358


def test_ontology_assessment_comes_from_cap_and_name_only_labels_are_listed(tmp_path):
    cap = FakeCap({("1154", "211298"): {"name": "DB5", "ontology_assessment": "Exact match"}})
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, tmp_path, cap=cap)
    assert written(tmp_path, "populations")["pop-039"]["labels"][0]["ontology_assessment"] == "Exact match"
    assert ("pop-080", "stromal cell of endometrial functionalis") in report.not_looked_up
    assert "Not yet looked up on CAP" in report.render()


def test_caps_unknown_placeholder_is_stored_as_empty(tmp_path):
    cap = FakeCap({("1154", "211298"): {"name": "DB5", "canonical_marker_genes": ["unknown"],
                                         "synonyms": "unknown", "count": 7}})
    migrate_populations.migrate(FINDINGS_DIR, DECISIONS, tmp_path, cap=cap)
    label = written(tmp_path, "populations")["pop-039"]["labels"][0]
    assert label["canonical_markers"] == ["MYO16"]      # old value kept, not replaced by a placeholder
    assert label["author_synonyms"] == "DB5 cell"
    assert label["cells"] == 7
