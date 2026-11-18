from datetime import date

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
confidence: med — two channels agree
assumptions: annotation taken at face value
next: stop — label sound on its face; CAP edit
term: CL:0009113 T follicular regulatory cell
```

## annotation-check — 2026-11-19

```verdict
step: annotation-check
date: 2026-11-19
verdict: label confirmed
confidence: high
assumptions: none
next: stop
```
"""


def test_parse_reads_every_block_in_order():
    verdicts = evidence.parse_dossier(GOOD)
    assert [v.step for v in verdicts] == ["mapping-check", "annotation-check"]
    assert all(not v.problems for v in verdicts)


def test_continuation_lines_join_onto_the_value():
    v = evidence.parse_dossier(GOOD)[0]
    assert v.fields["verdict"].endswith("descendant of the current CL:0000815 regulatory T cell")


def test_next_step_and_reason():
    first, second = evidence.parse_dossier(GOOD)
    assert first.next_step == "stop"
    assert first.next_reason == "label sound on its face; CAP edit"
    assert second.next_step == "stop" and second.next_reason == ""


def test_next_can_name_a_step():
    text = GOOD.replace("next: stop — label sound", "next: annotation-check — label sound")
    v = evidence.parse_dossier(text)[0]
    assert v.next_step == "annotation-check" and not v.problems


def test_extra_keys_are_kept():
    assert evidence.parse_dossier(GOOD)[0].fields["term"] == "CL:0009113 T follicular regulatory cell"


def test_problems_are_reported_not_raised():
    bad = "```verdict\nstep: guesswork\ndate: 18/11/2026\nconfidence: certain\nnext: maybe later\n```\n"
    problems = " | ".join(evidence.parse_dossier(bad)[0].problems)
    for expected in ("missing 'verdict'", "missing 'assumptions'", "unknown step", "date is not",
                     "confidence must start", "unreadable next"):
        assert expected in problems


def test_next_must_name_a_known_step():
    text = GOOD.replace("next: stop — label sound", "next: someday — label sound")
    assert "next must be 'stop' or a step, not 'someday'" in evidence.parse_dossier(text)[0].problems


def test_no_blocks_means_no_verdicts():
    assert evidence.parse_dossier("# just a header\n") == []


def test_header_and_path(tmp_path):
    row = {"row_id": "011_optic-nerve_fibro-sclera", "atlas": "Optic nerve", "label": "Fibro_sclera",
           "current_cl_id": "CL:0000057", "current_cl_term": "fibroblast", "markers": "NOX4 | BICC1"}
    assert evidence.evidence_path(row, tmp_path) == tmp_path / "optic-nerve" / "evidence" / f"{row['row_id']}.md"
    header = evidence.render_header(row, today=date(2026, 11, 18))
    assert "`CL:0000057` fibroblast" in header
    assert "NOX4 \\| BICC1" in header  # pipes escaped inside the table
    assert evidence.parse_dossier(header) == []


def test_write_header_never_overwrites(tmp_path):
    row = {"row_id": "x_1", "atlas": "Gut", "label": "L"}
    path, created = evidence.write_header(row, tmp_path)
    assert created
    path.write_text("edited by hand")
    _, created_again = evidence.write_header(row, tmp_path)
    assert not created_again and path.read_text() == "edited by hand"
