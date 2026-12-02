import json
import subprocess
import sys
from datetime import date
from pathlib import Path

from cap_tracking import evidence

GOOD = """\
# 011_optic-nerve_fibro-sclera: Fibro_sclera

## mapping-check — 2026-11-18

Prose for people.

```verdict
step: mapping-check
date: 2026-11-18
verdict: under-specific; CL:0009113 T follicular regulatory cell is a
  descendant of the current CL:0000815 regulatory T cell
confidence: med
confidence_reason: two channels agree
assumptions: annotation taken at face value
next: stop
next_reason: label sound on its face; CAP edit
term: CL:0009113 T follicular regulatory cell
```

## annotation-check — 2026-11-19

```python
print("other code blocks are fine")
```

```verdict
step: annotation-check
date: 2026-11-19
verdict: label confirmed
confidence: high
confidence_reason: clear expression evidence
assumptions: none
next: stop
next_reason: nothing left to check
```
"""


def problems(text: str) -> str:
    return " | ".join(evidence.parse_dossier(text).problem_lines())


def test_parse_reads_every_block_in_order():
    dossier = evidence.parse_dossier(GOOD)
    assert [v.step for v in dossier.verdicts] == ["mapping-check", "annotation-check"]
    assert dossier.n_problems == 0, dossier.problem_lines()


def test_continuation_lines_join_onto_the_value():
    v = evidence.parse_dossier(GOOD).verdicts[0]
    assert v.get("verdict").endswith("descendant of the current CL:0000815 regulatory T cell")
    assert v.get("date") == "2026-11-18"  # kept as text, not a date object


def test_next_step_and_reason():
    first = evidence.parse_dossier(GOOD).verdicts[0]
    assert first.next_step == "stop"
    assert first.next_reason == "label sound on its face; CAP edit"


def test_next_can_name_a_step():
    text = GOOD.replace("next: stop\nnext_reason: label sound", "next: annotation-check\nnext_reason: label sound")
    v = evidence.parse_dossier(text).verdicts[0]
    assert v.next_step == "annotation-check" and not v.problems


def test_schema_steps_match_the_code():
    from linkml_runtime.utils.schemaview import SchemaView

    sv = SchemaView(str(evidence.SCHEMA))
    assert tuple(sv.get_enum("Step").permissible_values) == evidence.STEPS
    assert tuple(sv.get_enum("NextStep").permissible_values) == ("stop", *evidence.STEPS)


def test_schema_problems_are_reported_not_raised():
    bad = ("## mapping-check\n\n```verdict\nstep: mapping-check\ndate: 18/11/2026\nconfidence: certain\n"
           "next: maybe later\nverdict:\n```\n")
    found = problems(bad)
    for expected in ("'verdict' is a required", "'assumptions' is a required", "'18/11/2026' does not match",
                     "'certain' is not one of", "'maybe later' is not one of"):
        assert expected in found


def test_reason_is_not_folded_into_next():
    # A reason squeezed into `next` is no longer split off: it is rejected.
    found = problems(GOOD.replace("next: stop\n", "next: stop-gap fix pending annotation-check\n", 1))
    assert "'stop-gap fix pending annotation-check' is not one of" in found


def test_confidence_is_one_word():
    assert "'med — two channels agree' is not one of" in problems(
        GOOD.replace("confidence: med\n", "confidence: med — two channels agree\n"))
    assert "'High' is not one of" in problems(GOOD.replace("confidence: med\n", "confidence: High\n"))


def test_unknown_keys_are_rejected():
    assert "'note' was unexpected" in problems(GOOD.replace("term: CL:0009113", "note: something\nterm: CL:0009113"))


def test_unindented_wrapped_line_is_caught():
    # The second line of the verdict lost its indent and looks like a new key.
    text = GOOD.replace("is a\n  descendant", "is a\ndescendant")
    assert "not valid YAML" in problems(text)


def test_colon_space_inside_a_value_is_caught():
    text = GOOD.replace("confidence_reason: two channels agree", "confidence_reason: two channels: both agree")
    assert "not valid YAML" in problems(text) and "`key: >-`" in problems(text)


def test_duplicate_keys_are_caught():
    assert "duplicate key 'term'" in problems(GOOD.replace("term: CL:0009113", "term: x\nterm: CL:0009113"))


def test_misspelt_fence_is_flagged_not_skipped():
    for fence in ("``` verdict", "```Verdict", "```verdicts", "   ```verdict"):
        dossier = evidence.parse_dossier(GOOD.replace("```verdict", fence, 1))
        assert len(dossier.verdicts) == 2
        assert "write the opening fence as ```verdict" in " | ".join(dossier.problem_lines())


def test_step_section_without_a_verdict_is_flagged():
    text = GOOD.replace("```verdict", "```yaml", 1)
    assert "the mapping-check section has no ```verdict block" in problems(text)


def test_unclosed_fence_is_flagged():
    text = GOOD.replace('print("other code blocks are fine")\n```\n', 'print("never closed")\n')
    found = problems(text)
    # By Markdown's rules the verdict's closing fence closes the python block.
    assert "a verdict fence inside the code block opened on line 22" in found
    assert "the annotation-check section has no ```verdict block" in found
    assert "is never closed" in problems(GOOD + "\n```python\nprint(1)\n")


def test_verdict_step_must_match_its_section():
    text = GOOD.replace("step: annotation-check", "step: literature-check")
    assert "step is 'literature-check' but the section is 'annotation-check'" in problems(text)


def test_verdict_outside_a_step_section_is_flagged():
    text = GOOD.replace("## annotation-check — 2026-11-19", "## Notes")
    assert "not under a step section" in problems(text)


def test_impossible_date_is_flagged():
    assert "'2026-02-30' is not a real date" in problems(GOOD.replace("date: 2026-11-18", "date: 2026-02-30"))


def test_no_blocks_means_no_verdicts():
    dossier = evidence.parse_dossier("# just a header\n")
    assert dossier.verdicts == [] and dossier.n_problems == 0


def test_committed_dossiers_pass():
    for path in evidence.find_dossiers().values():
        assert evidence.check_file(path) == []


def test_hook_blocks_a_broken_dossier_and_ignores_other_files(tmp_path):
    hook = Path(__file__).parent.parent / ".claude" / "hooks" / "check_written_file.py"
    dossier = tmp_path / "reports" / "gut" / "evidence" / "x_1.md"
    dossier.parent.mkdir(parents=True)

    def run(path: Path) -> subprocess.CompletedProcess:
        payload = json.dumps({"tool_input": {"file_path": str(path)}})
        return subprocess.run([sys.executable, str(hook)], input=payload, capture_output=True, text=True)

    dossier.write_text(GOOD)
    assert run(dossier).returncode == 0
    dossier.write_text(GOOD.replace("confidence: med\n", "confidence: medium\n"))
    result = run(dossier)
    assert result.returncode == 2 and "'medium' is not one of" in result.stderr
    assert run(tmp_path / "notes.md").returncode == 0


def test_header_and_path(tmp_path):
    row = {"row_id": "011_optic-nerve_fibro-sclera", "atlas": "Optic nerve", "label": "Fibro_sclera",
           "current_cl_id": "CL:0000057", "current_cl_term": "fibroblast", "markers": "NOX4 | BICC1"}
    assert evidence.evidence_path(row, tmp_path) == tmp_path / "optic-nerve" / "evidence" / f"{row['row_id']}.md"
    header = evidence.render_header(row, today=date(2026, 11, 18))
    assert "`CL:0000057` fibroblast" in header
    assert "NOX4 \\| BICC1" in header  # pipes escaped inside the table
    assert evidence.parse_dossier(header).verdicts == []


def test_write_header_never_overwrites(tmp_path):
    row = {"row_id": "x_1", "atlas": "Gut", "label": "L"}
    path, created = evidence.write_header(row, tmp_path)
    assert created
    path.write_text("edited by hand")
    _, created_again = evidence.write_header(row, tmp_path)
    assert not created_again and path.read_text() == "edited by hand"
