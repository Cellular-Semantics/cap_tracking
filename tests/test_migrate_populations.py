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

# Rows needing a person, and why. Decided 2026-12-02: bundles split into one
# population per CAP label, and routes both/blocked/skip become work items,
# so only rows whose "label" stands for several CAP labels are held back.
# 031 and 049 stood for groups of labels; since 2026-12-02 they are expanded
# from migrate_populations.EXPANSIONS, so nothing is held back.
HELD_BACK: dict[str, list[str]] = {}

# Decisions whose finding was retired by the DB4a/DB4b and ON-SAC/OFF-SAC split.
ORPHAN_DECISIONS = {"045_retina_on-sac-off-sac", "046_retina_db4a-db4b"}


def fingerprint(paths) -> dict[str, str]:
    return {str(p): sha256(p.read_bytes()).hexdigest() for p in paths}


@pytest.fixture(scope="module")
def run(tmp_path_factory):
    out = tmp_path_factory.mktemp("migrated")
    data_files = lambda: [*FINDINGS_DIR.parent.glob("*/*.yaml"), DECISIONS]
    before = fingerprint(data_files())
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, out, cap=None)
    after = fingerprint(data_files())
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


def test_every_other_row_becomes_work_items_on_its_populations(run):
    report, out, *_ = run
    expected = set(findings.find_findings(FINDINGS_DIR)) - set(HELD_BACK)
    items, pops = written(out, "work_items"), written(out, "populations")
    assert set(report.items_from) == expected
    assert set(items) == {i for ids in report.items_from.values() for i in ids}
    no_work = {f"pop-031-{s}" for s in ("fibroblasts-pi16-plus",)}
    assert {i["population_id"] for i in items.values()} | no_work == set(pops)
    assert all(i["population_id"].startswith(f"pop-{i['work_item_id'][:3]}") for i in items.values())
    # A row that wasn't split keeps its id and its pop-{number}.
    assert items["039_retina_db5"]["population_id"] == "pop-039"


def test_a_bundle_becomes_one_population_per_cap_label(run):
    report, out, *_ = run
    pops = written(out, "populations")
    for rid, names in {"055_kidney_vsmc-ren-vsmc-ren": ["VSMC_REN", "VSMC_REN+"],
                       "075_optic-nerve_db4a-db4b": ["DB4a", "DB4b"]}.items():
        made = [written(out, "work_items")[i]["population_id"] for i in report.items_from[rid]]
        assert [{lb["label_name"] for lb in pops[p]["labels"]} for p in made] == [{n} for n in names]
        assert all("bundle_reason" not in pops[p] for p in made)


def test_route_both_gives_a_mapping_fix_and_a_new_term_on_one_population(run):
    report, out, *_ = run
    items = written(out, "work_items")
    ids = report.items_from["056_kidney_norn-cells"]
    assert ids == ["056_kidney_norn-cells", "056_kidney_norn-cells-new-term"]
    fix, new = (items[i] for i in ids)
    assert fix["population_id"] == new["population_id"] == "pop-056"
    assert (fix["kind"], fix["problem"]) == ("mapping_fix", ["mis-mapping"])
    assert (new["kind"], new["problem"]) == ("new_term", ["new-term-needed"])
    assert "new_term_request" in new and "new_term_request" not in fix


def test_blocked_and_skip_rows_are_kept_with_a_status(run):
    _, out, *_ = run
    items = written(out, "work_items")
    assert (items["014_optic-nerve_fibro-x"]["kind"], items["014_optic-nerve_fibro-x"]["status"]) == \
        ("mapping_fix", "unresolved")
    assert items["025_ocular-surface_unknown-epithelium"]["status"] == "needs-resolution-before-mapping"
    assert (items["074_gut_contractile-pericytes"]["kind"], items["074_gut_contractile-pericytes"]["status"]) == \
        ("new_term", "new-term-rejected")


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
    accepted = {p.stem for p in (FINDINGS_DIR.parent / "work_items").glob("*.yaml")}
    known = set(report.items_from) | set(HELD_BACK) | ORPHAN_DECISIONS | accepted
    assert {d.row_id for d in decisions.read_all(DECISIONS)} <= known


# ---- values carried, not just fields ----

def old_links_of(rid) -> list[dict]:
    exp = migrate_populations.EXPANSIONS.get(rid)
    return exp["links"] if exp else old(rid)["cap_links"]


def labels_from(report, out, rid) -> list[dict]:
    """The labels of every population made from one old row, in order."""
    items, pops = written(out, "work_items"), written(out, "populations")
    pop_ids = list(dict.fromkeys(items[i]["population_id"] for i in report.items_from[rid]))
    return [lb for p in pop_ids for lb in pops[p]["labels"]]


def test_no_labels_or_comments_go_missing(run):
    report, out, *_ = run
    old_links = [link for rid in report.items_from for link in old_links_of(rid)]
    new_labels = [label for p in written(out, "populations").values() for label in p["labels"]]
    assert len(new_labels) == len(old_links)
    assert sum(len(lb.get("feedback", [])) for lb in new_labels) == \
        sum(len(link.get("feedback", [])) for link in old_links)


def gene_list(text) -> list[str]:
    return [g.strip() for g in str(text).split(",") if g.strip()]


def test_every_label_keeps_its_own_cap_facts(run):
    report, out, *_ = run
    for rid in report.items_from:
        if rid in migrate_populations.EXPANSIONS:
            continue
        links = sorted(old(rid)["cap_links"], key=lambda lk: [lk2["label_name"] for lk2 in old(rid)["cap_links"]].index(lk["label_name"]))
        for link, label in zip(links, labels_from(report, out, rid), strict=True):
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
    # Every file under data/ (findings, atlases, populations, work items) and
    # the decisions log is byte-for-byte unchanged, and nothing new appears.
    assert before == after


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


class FakeCapWithVersions(FakeCap):
    def __init__(self, overrides, old_datasets):
        super().__init__(overrides)
        self.old = old_datasets

    def is_current(self, dataset_id):
        return dataset_id not in self.old


def test_an_old_version_is_dropped_when_the_current_one_is_there(tmp_path):
    cap = FakeCapWithVersions({("3548", "952103"): {"name": "Colonocyte Progenitors", "count": 13609}}, {"3397"})
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, tmp_path, cap=cap)
    labels = written(tmp_path, "populations")["pop-066"]["labels"]
    assert [lb["dataset_id"] for lb in labels] == ["3548"]
    assert ("pop-066", "3397", "895176") in {d[:3] for d in report.dropped_old}


def test_a_confirmed_rename_takes_caps_name(tmp_path):
    cap = FakeCap({("1375", "297793"): {"name": "club cells", "labelset_name": "level_1"}})
    report = migrate_populations.migrate(FINDINGS_DIR, DECISIONS, tmp_path, cap=cap)
    [label] = written(tmp_path, "populations")["pop-051"]["labels"]
    assert label["label_name"] == "club cells"
    assert report.name_mismatches == [] and len(report.renamed) == 1


def test_group_rows_are_expanded_into_their_real_cap_labels(run):
    report, out, *_ = run
    items, pops = written(out, "work_items"), written(out, "populations")
    hac = [items[i] for i in report.items_from["049_retina_hac-10-labels-gabaergic-glycinergic-amac"]]
    assert len(hac) == 9
    assert all(i["kind"] == "new_term" and i["status"] == "new-term-proposal-needs-work" for i in hac)
    assert "HAC72" not in {lb["label_name"] for i in hac for lb in pops[i["population_id"]]["labels"]}
    fib = [items[i] for i in report.items_from["031_rpe-choroid_11-fibroblast-labels-pi16-rationale-temp"]]
    assert len(fib) == 9 and all(i["problem"] == ["annotation-defect"] for i in fib)
    assert "pop-031-fibroblasts-pi16-plus" in pops
    assert {lb["dataset_id"] for p in pops if p.startswith("pop-031") for lb in pops[p]["labels"]} == {"3632"}
