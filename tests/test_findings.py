import json
import subprocess
import sys
from pathlib import Path

from cap_tracking import findings

GOOD = {
    "row_id": "055_kidney_vsmc-ren-vsmc-ren",
    "atlas": "Kidney",
    "cap_links": [
        {
            "project_id": "1006",
            "dataset_id": "3329",
            "labelset_name": "author_cell_type",
            "label_id": "881842",
            "label_name": "VSMC_REN",
        }
    ],
    "current_cl_id": "CL:0000359",
    "current_cl_term": "vascular associated smooth muscle cell",
    "class": ["mis-mapping"],
    "evidence_level": "mapping-check",
    "created": "2026-11-05",
}


def problems(fields: dict) -> str:
    return " | ".join(findings.validate(fields))


def test_valid_finding_has_no_problems():
    assert findings.validate(GOOD) == []


def test_missing_cap_links_is_rejected():
    bad = {k: v for k, v in GOOD.items() if k != "cap_links"}
    assert "'cap_links' is a required property" in problems(bad)


def test_cap_links_must_have_at_least_one_entry():
    bad = {**GOOD, "cap_links": []}
    assert problems(bad)  # minimum_cardinality: 1


def test_a_curator_request_with_no_cap_ids_resolved_yet_is_valid():
    # The whole Human Reproductive System Cell Atlas (35 rows) has a label
    # name and nothing else: no project_id, dataset_id or label_id, because
    # these are curator-submitted new-term requests, never looked up on CAP.
    only_a_name = {
        "row_id": "080_human-reproductive-system-cell-atlas_stromal-cell-of-endometrial-functionalis",
        "atlas": "Human Reproductive System Cell Atlas",
        "cap_links": [{"label_name": "stromal cell of endometrial functionalis"}],
        "class": ["new-term-requested-by-curators"],
        "created": "2026-11-27",
    }
    assert findings.validate(only_a_name) == []


def test_cap_link_without_a_label_name_is_rejected():
    bad = {**GOOD, "cap_links": [{"project_id": "1234"}]}
    assert "'label_name' is a required property" in problems(bad)


def test_bad_class_value_is_rejected():
    bad = {**GOOD, "class": ["not-a-real-class"]}
    assert "'not-a-real-class' is not one of" in problems(bad)


def test_class_accepts_more_than_one_value():
    ok = {**GOOD, "class": ["mis-mapping", "new-term-found-here"]}
    assert findings.validate(ok) == []


def test_unknown_key_is_rejected():
    bad = {**GOOD, "section_ref": "1;3;6a"}
    assert "'section_ref' was unexpected" in problems(bad)


def test_evidence_level_reuses_the_step_enum():
    # evidence_level imports Step from evidence_verdict.yaml rather than redefining it.
    bad = {**GOOD, "evidence_level": "not-a-step"}
    assert "'not-a-step' is not one of" in problems(bad)
    for step in ("triage", "mapping-check", "annotation-check", "literature-check"):
        assert findings.validate({**GOOD, "evidence_level": step}) == []


def test_caplink_carries_its_own_markers_and_rationale():
    # Two CAP labels bundled into one tracker row (the real kidney case):
    # each keeps its own markers/rationale, never joined into one string.
    two_labels = {
        **GOOD,
        "cap_links": [
            {**GOOD["cap_links"][0], "markers": "REN", "rationale": "Collapsed from fine annotation."},
            {"project_id": "1006", "dataset_id": "3329", "labelset_name": "fine_annotation",
             "label_id": "881988", "label_name": "VSMC_REN+", "markers": "REN",
             "rationale": "Differential expression showed REN."},
        ],
    }
    assert findings.validate(two_labels) == []
    assert two_labels["cap_links"][0]["markers"] == two_labels["cap_links"][1]["markers"] == "REN"


def test_feedback_lives_on_cap_link_and_its_type_is_a_closed_enum():
    with_feedback = {**GOOD, "cap_links": [{**GOOD["cap_links"][0], "feedback": [
        {"fb_type": "refine", "fb_date": "2026-11-05", "fb_author": "Maria Keays",
         "fb_to_term_ids": ["CL:4033085"], "fb_comment": ""}]}]}
    assert findings.validate(with_feedback) == []

    bad = {**GOOD, "cap_links": [{**GOOD["cap_links"][0], "feedback": [{"fb_type": "bogus"}]}]}
    assert "'bogus' is not one of" in problems(bad)


def test_n_cells_lives_on_cap_link_not_finding():
    # Varies per dataset occurrence, not per label -- row 056_kidney_norn-cells
    # in the real tracker has n_cells "77;226" for one label across two datasets.
    with_counts = {**GOOD, "cap_links": [{**GOOD["cap_links"][0], "n_cells": 77},
                                          {"project_id": "1006", "dataset_id": "3330",
                                           "label_name": "VSMC_REN", "n_cells": 226}]}
    assert findings.validate(with_counts) == []

    bad = {**GOOD, "n_cells": 184}
    assert "'n_cells' was unexpected" in problems(bad)


def test_markers_at_the_finding_level_is_rejected():
    # markers/rationale/synonyms/canonical_markers/ontology_assessment live on
    # CapLink now, not Finding -- a leftover top-level value is an unknown key.
    bad = {**GOOD, "markers": "whole-row markers, old style"}
    assert "'markers' was unexpected" in problems(bad)


def test_dataset_id_must_be_one_id_not_a_joined_string():
    bad = {**GOOD, "cap_links": [{**GOOD["cap_links"][0], "dataset_id": "1241,1242"}]}
    assert "'1241,1242' does not match" in problems(bad)


def test_row_id_pattern():
    bad = {**GOOD, "row_id": "not a row id"}
    assert "does not match" in problems(bad)


def test_legacy_fields_carried_over_on_migration():
    legacy = {**GOOD, "evidence": "BMP5, FABP4, EDN3; CL def specifies FABP4 in humans",
              "feedback_filed": "partial", "feedback_scope": "filed on dataset 1242 only, not 1241",
              "github_issue_state": "closed",
              "closing_pr": "https://github.com/obophenotype/cell-ontology/pull/3774"}
    assert findings.validate(legacy) == []


def test_github_issue_state_is_a_closed_enum():
    bad = {**GOOD, "github_issue_state": "merged"}
    assert "'merged' is not one of" in problems(bad)


def test_parse_reads_a_valid_file():
    f = findings.parse(findings.render(GOOD))
    assert f.row_id == "055_kidney_vsmc-ren-vsmc-ren"
    assert f.problems == []


def test_parse_rejects_invalid_yaml():
    f = findings.parse("row_id: [unclosed\n")
    assert "not valid YAML" in " | ".join(f.problems)


def test_parse_rejects_a_non_mapping():
    f = findings.parse("- just\n- a\n- list\n")
    assert "should be a YAML mapping" in " | ".join(f.problems)


def test_finding_path_and_find_findings(tmp_path):
    path, created = findings.write(GOOD, tmp_path)
    assert created
    assert path == findings.finding_path(GOOD["row_id"], tmp_path)
    assert findings.find_findings(tmp_path) == {GOOD["row_id"]: path}


def test_write_never_overwrites(tmp_path):
    path, created = findings.write(GOOD, tmp_path)
    assert created
    path.write_text("edited by hand")
    _, created_again = findings.write(GOOD, tmp_path)
    assert not created_again and path.read_text() == "edited by hand"


def test_check_file_reports_problems_prefixed_with_path(tmp_path):
    path = tmp_path / "x.yaml"
    path.write_text(findings.render({**GOOD, "class": ["bogus"]}))
    found = findings.check_file(path)
    assert len(found) == 1 and str(path) in found[0] and "bogus" in found[0]


def test_render_round_trips_through_write_and_parse(tmp_path):
    path, _ = findings.write(GOOD, tmp_path)
    assert findings.parse(path.read_text()).fields["cap_links"][0]["label_name"] == "VSMC_REN"


def test_hook_blocks_a_broken_finding_and_ignores_other_files(tmp_path):
    hook = Path(__file__).parent.parent / ".claude" / "hooks" / "check_written_file.py"
    path, _ = findings.write(GOOD, tmp_path / "data" / "findings")

    def run(p: Path) -> subprocess.CompletedProcess:
        payload = json.dumps({"tool_input": {"file_path": str(p)}})
        return subprocess.run([sys.executable, str(hook)], input=payload, capture_output=True, text=True)

    assert run(path).returncode == 0
    path.write_text(findings.render({**GOOD, "class": ["bogus"]}))
    result = run(path)
    assert result.returncode == 2 and "'bogus' is not one of" in result.stderr
    assert run(tmp_path / "data" / "findings" / "notes.md").returncode == 0
