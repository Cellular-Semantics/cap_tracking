import json
import subprocess
import sys
from pathlib import Path

from cap_tracking import decisions

GOOD = {
    "row_id": "055_kidney_vsmc-ren-vsmc-ren",
    "date": "2026-11-05",
    "who": "Courtney",
    "action": "set_route",
    "route": "cap_comment",
    "reason": "mis-mapping; closest CL term is specific enough to propose directly",
}


def problems(fields: dict) -> str:
    return " | ".join(decisions.validate(fields))


def test_valid_decision_has_no_problems():
    assert decisions.validate(GOOD) == []


def test_reason_is_always_required():
    bad = {k: v for k, v in GOOD.items() if k != "reason"}
    assert "'reason' is a required property" in problems(bad)


def test_bad_action_is_rejected():
    bad = {**GOOD, "action": "delete_everything"}
    assert "'delete_everything' is not one of" in problems(bad)


def test_unknown_key_is_rejected():
    bad = {**GOOD, "notes": "stray field"}
    assert "'notes' was unexpected" in problems(bad)


def test_route_required_when_action_is_set_route():
    bad = {k: v for k, v in GOOD.items() if k != "route"}
    assert "'route' is required when action is 'set_route'" in problems(bad)


def test_proposed_cl_id_required_on_accept_proposal():
    fields = {**GOOD, "action": "accept_proposal", "proposed_cl_term": "kidney granular cell"}
    del fields["route"]
    assert "'proposed_cl_id' is required when action is 'accept_proposal'" in problems(fields)


def test_proposed_cl_id_required_on_override():
    fields = {**GOOD, "action": "override"}
    del fields["route"]
    assert "'proposed_cl_id' is required when action is 'override'" in problems(fields)


def test_priority_required_on_set_priority():
    fields = {**GOOD, "action": "set_priority"}
    del fields["route"]
    assert "'priority' is required when action is 'set_priority'" in problems(fields)


def test_accept_proposal_with_term_has_no_problems():
    fields = {**GOOD, "action": "accept_proposal", "proposed_cl_id": "CL:0019004",
              "proposed_cl_term": "renin secreting kidney vascular associated smooth muscle cell"}
    del fields["route"]
    assert decisions.validate(fields) == []


def test_bad_priority_value_is_rejected_regardless_of_action():
    bad = {**GOOD, "priority": "urgent"}
    assert "'urgent' is not one of" in problems(bad)


def test_file_ntr_requires_issue_url():
    fields = {**GOOD, "action": "file_ntr"}
    del fields["route"]
    assert "'issue_url' is required when action is 'file_ntr'" in problems(fields)


def test_file_ntr_with_issue_url_has_no_problems():
    fields = {**GOOD, "action": "file_ntr", "issue_url": "https://github.com/obophenotype/cell-ontology/issues/9999"}
    del fields["route"]
    assert decisions.validate(fields) == []


def test_mark_cap_done_needs_only_the_usual_fields():
    fields = {**GOOD, "action": "mark_cap_done", "reason": "applied CL:7770003 on CAP by hand"}
    del fields["route"]
    assert decisions.validate(fields) == []


def test_append_and_read_all(tmp_path):
    path = tmp_path / "decisions.jsonl"
    assert decisions.append(GOOD, path) == []
    second = {**GOOD, "date": "2026-11-19", "who": "agent:mapping-check", "action": "accept_proposal",
              "proposed_cl_id": "CL:0019004", "proposed_cl_term": "renin secreting ... smooth muscle cell"}
    del second["route"]
    assert decisions.append(second, path) == []

    all_decisions = decisions.read_all(path)
    assert [d.action for d in all_decisions] == ["set_route", "accept_proposal"]
    assert all(d.problems == [] for d in all_decisions)


def test_append_rejects_an_invalid_decision_and_writes_nothing(tmp_path):
    path = tmp_path / "decisions.jsonl"
    problems_found = decisions.append({k: v for k, v in GOOD.items() if k != "reason"}, path)
    assert problems_found and not path.exists()


def test_read_all_on_a_missing_file_is_empty(tmp_path):
    assert decisions.read_all(tmp_path / "nope.jsonl") == []


def test_for_row_filters_by_row_id(tmp_path):
    path = tmp_path / "decisions.jsonl"
    decisions.append(GOOD, path)
    decisions.append({**GOOD, "row_id": "011_optic-nerve_fibro-sclera"}, path)
    assert [d.row_id for d in decisions.for_row(GOOD["row_id"], path)] == [GOOD["row_id"]]


def test_check_file_prefixes_with_path_and_line(tmp_path):
    path = tmp_path / "decisions.jsonl"
    path.write_text(json.dumps(GOOD) + "\n" + json.dumps({**GOOD, "action": "bogus"}) + "\n")
    found = decisions.check_file(path)
    assert len(found) == 1 and f"{path}:2:" in found[0] and "bogus" in found[0]


def test_check_last_line_only_checks_the_last_line(tmp_path):
    path = tmp_path / "decisions.jsonl"
    path.write_text(json.dumps({**GOOD, "action": "bogus"}) + "\n" + json.dumps(GOOD) + "\n")
    # the broken line is first, the good one last: check_last_line should be clean
    assert decisions.check_last_line(path) == []
    path.write_text(json.dumps(GOOD) + "\n" + json.dumps({**GOOD, "action": "bogus"}) + "\n")
    found = decisions.check_last_line(path)
    assert len(found) == 1 and f"{path}:2:" in found[0]


def test_check_last_line_on_a_missing_or_empty_file(tmp_path):
    assert decisions.check_last_line(tmp_path / "nope.jsonl") == []
    empty = tmp_path / "empty.jsonl"
    empty.write_text("")
    assert decisions.check_last_line(empty) == []


def test_malformed_json_line_is_caught(tmp_path):
    path = tmp_path / "decisions.jsonl"
    path.write_text("{not json\n")
    assert "not valid JSON" in decisions.check_file(path)[0]


def test_a_json_array_line_is_rejected():
    d = decisions.parse_line("[1, 2, 3]", 1)
    assert "should be a JSON object" in d.problems


def test_hook_checks_only_the_last_line_and_ignores_other_files(tmp_path):
    hook = Path(__file__).parent.parent / ".claude" / "hooks" / "check_written_file.py"
    path = tmp_path / "data" / "decisions.jsonl"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(GOOD) + "\n")

    def run(p: Path) -> subprocess.CompletedProcess:
        payload = json.dumps({"tool_input": {"file_path": str(p)}})
        return subprocess.run([sys.executable, str(hook)], input=payload, capture_output=True, text=True)

    assert run(path).returncode == 0
    path.write_text(json.dumps(GOOD) + "\n" + json.dumps({**GOOD, "action": "bogus"}) + "\n")
    result = run(path)
    assert result.returncode == 2 and "'bogus' is not one of" in result.stderr
    assert run(tmp_path / "data" / "notes.md").returncode == 0


def test_waiting_for_required_when_route_is_awaiting_release():
    waiting = {**GOOD, "route": "awaiting_release"}
    assert "'waiting_for' is required when route is 'awaiting_release'" in problems(waiting)
    assert problems({**waiting, "waiting_for": "CL:0019057"}) == ""
