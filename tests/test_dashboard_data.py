"""The dashboard's data step (dashboard/queue_data.py)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "dashboard"))
import queue_data  # noqa: E402

DOSSIER = """# 015

## Mapping check — 2026-11-19

```verdict
step: mapping-check
date: 2026-11-19
verdict: correct-mapping; first look
class: correct-mapping
confidence: low
confidence_reason: r
next: stop
next_reason: r
```

## Mapping check — 2026-12-03

```verdict
step: mapping-check
date: 2026-12-03
verdict: under-specific; a later, better look
class: under-specific
confidence: med
confidence_reason: r
next: stop
next_reason: r
```
"""


def test_the_dashboard_shows_the_latest_verdict_not_the_first():
    v = queue_data.verdict_summary(DOSSIER)
    assert (v["class"], v["headline"], v["confidence"]) == ("under-specific", "under-specific", "med")


def test_a_dossier_without_a_verdict_shows_none():
    assert queue_data.verdict_summary("# 015\n\nnotes only\n") is None


def test_a_merged_ntr_counts_as_filed_and_closed():
    # get_row reports a closed issue as "done", not "filed"; the funnel used to
    # drop those into "Not started".
    assert queue_data.ntr_stage({"github_issue_status": "done"}) == "filed_closed"
    assert queue_data.ntr_stage({"github_issue_status": "filed"}) == "filed_open"
    assert queue_data.ntr_stage({"github_issue_status": "drafted"}) == "drafted"
    assert queue_data.ntr_stage({"github_issue_status": "not_started"}) == "not_started"


def test_coverage_view_counts_live_and_leaves_organoids_out_of_the_trend(tmp_path):
    from cap_tracking import records

    data = tmp_path / "data"
    for aid, organoid in (("eye", False), ("gut-organoid", True)):
        records.write("atlas", {"atlas_id": aid, "atlas_name": aid, "organoid": organoid,
                                "cap_versions": [{"project_id": aid, "dataset_ids": ["1"]}]}, data)
        records.write("coverage", {"atlas_id": aid, "project_id": aid, "swept_on": "2026-12-08", "cell_sets": [
            {"labelset": "a", "label": "x", "dataset_ids": ["1"], "category": "exact", "judged_by": "rule"},
            {"labelset": "a", "label": "y", "dataset_ids": ["1"], "category": "not_a_single_type",
             "judged_by": "Claude"},
        ]}, data)
    records.write("coverage_snapshot", {"snapshot_id": "2026-12-08", "taken_on": "2026-12-08", "atlas_counts": [
        {"atlas_id": "eye", "cell_sets_counted": 2, "exact": 1},
        {"atlas_id": "gut-organoid", "cell_sets_counted": 2, "exact": 2}]}, data)
    (data / "work_items").mkdir()
    (data / "populations").mkdir()
    (data / "decisions.jsonl").write_text("")

    view = queue_data.coverage_view(data)
    assert {a["atlas_id"]: a["organoid"] for a in view["per_atlas"]} == {"eye": False, "gut-organoid": True}
    assert view["judged_by"] == {"rule": 2, "Claude": 2}
    trend = {t["scope"]: (t["exact"], t["cell_sets_counted"]) for t in view["trend"]}
    assert trend == {"all": (3, 4), "no_organoids": (1, 2)}


def test_no_coverage_sweep_yet_shows_nothing(tmp_path):
    assert queue_data.coverage_view(tmp_path / "data") == {}


def test_coverage_table_has_a_row_per_atlas_best_first_and_a_total():
    base = dict.fromkeys(("exact", "proposed", "better_term_exists", "need_new_term", "need_new_term_state",
                          "not_a_single_type", "unjudged", "excluded"), 0)
    per_atlas = [
        {**base, "name": "Kidney", "cell_sets_counted": 10, "exact": 3, "better_term_exists": 4, "need_new_term_state": 3},
        {**base, "name": "Breast", "cell_sets_counted": 4, "exact": 3, "proposed": 1, "excluded": 2},
    ]
    rows = queue_data.coverage_table(per_atlas)
    assert [r["Atlas"] for r in rows] == ["Breast", "Kidney", "All"]
    assert rows[1]["% with exact term"] == 30 and rows[1]["% after fixes"] == 70
    assert rows[2] == {"Atlas": "All", "Cell sets": 14, "Exact term on CAP": 6, "Exact term proposed": 1,
                       "% with exact term": 50, "Fix: better term in CL": 4, "% after fixes": 79,
                       "Need new term": 0, "Subcluster or state": 3, "Mixed or unknown cell type": 0,
                       "Not checked yet": 0, "Out of scope e.g. CxG labels": 2, "Working item in this tracker": 0}
    assert queue_data.coverage_table([]) == []


def test_progress_counts_cell_sets_at_the_stage_of_their_slowest_work_item(tmp_path):
    import yaml

    data = tmp_path / "data"
    (data / "populations").mkdir(parents=True)
    (data / "work_items").mkdir()
    (data / "populations" / "pop-001.yaml").write_text(yaml.safe_dump({
        "population_id": "pop-001", "atlas_id": "gut",
        "labels": [{"labelset_name": "fine", "label_name": "A"}, {"labelset_name": "fine", "label_name": "A"}]}))
    (data / "populations" / "pop-002.yaml").write_text(yaml.safe_dump({
        "population_id": "pop-002", "atlas_id": "gut", "labels": [{"labelset_name": "fine", "label_name": "B"}]}))
    items = {"001_cap": "pop-001", "001_ntr": "pop-001", "002": "pop-002", "003": "pop-missing"}
    for wid, pop in items.items():
        (data / "work_items" / f"{wid}.yaml").write_text(yaml.safe_dump({"work_item_id": wid, "population_id": pop}))
    rows = {wid: {"atlas": "Gut"} for wid in items}
    stages = {"001_cap": "fix_landed", "001_ntr": "investigated", "002": "no_change_needed", "003": "found"}

    out = queue_data.cellset_stages(list(items), rows, stages, data)
    assert out == {("Gut", "fine", "A"): "investigated", ("Gut", "fine", "B"): "no_change_needed",
                   ("Gut", "", "003"): "found"}


class _Dec:
    def __init__(self, row_id, who, line):
        self.row_id, self.fields = row_id, {"row_id": row_id, "who": who, "action": "accept_proposal", "line": line}


def test_decisions_keep_the_logs_order_across_continued_rows():
    # The old row's migration backfill (line 37) came before the person's
    # decision on the new work item (line 253); grouping by row id put it last.
    decs = [_Dec("023_old", "migration", 37), _Dec("023_new", "Maria", 253)]
    got = queue_data.decisions_by_row(decs, {"023_new": ["023_new", "023_old"]})["023_new"]
    assert [d["who"] for d in got] == ["migration", "Maria"]


def _row(status, state, route="github_issue"):
    return {"action_route": route, "github_issue_status": status, "github_issue_state": state}


def test_only_items_with_a_cap_step_are_asked_to_confirm_cap_feedback():
    # A new-term item shares its population (and so its CAP feedback) with
    # the label's mapping fix; it has no CAP step, so it waits on CL instead.
    fix = {"action_route": "cap_comment", "feedback_filed": "no"}
    ntr = {"action_route": "github_issue", "feedback_filed": "no"}
    assert queue_data.needs_feedback_confirmation(fix, True)
    assert not queue_data.needs_feedback_confirmation(ntr, True)
    assert not queue_data.needs_feedback_confirmation(fix, False)
    assert not queue_data.needs_feedback_confirmation({**fix, "feedback_filed": "yes"}, True)


def test_a_filed_request_waits_on_cl_even_before_its_state_is_synced():
    assert queue_data.waiting_on_cl(_row("filed", "open"))
    assert queue_data.waiting_on_cl(_row("filed", ""))           # filed since the last sync
    assert not queue_data.waiting_on_cl(_row("done", "closed"))
    assert not queue_data.waiting_on_cl(_row("drafted", ""))
    assert not queue_data.waiting_on_cl(_row("filed", "", route="cap_comment"))


def test_a_request_cl_closed_without_adding_the_term_is_its_own_bar_and_not_waiting():
    r = {**_row("filed", "closed"), "github_issue_close_reason": "not_planned"}
    assert queue_data.ntr_stage(r) == "filed_rejected"
    assert not queue_data.waiting_on_cl(r)


def test_change_is_measured_from_the_snapshot_on_the_last_sweep_day():
    snaps = {"2026-12-01": {"atlas_counts": [{"atlas_id": "eye", "exact": 1}]},
             "2026-12-08": {"atlas_counts": [{"atlas_id": "eye", "exact": 2}]},
             "2026-12-09": {"atlas_counts": [{"atlas_id": "eye", "exact": 3}]}}
    base = queue_data.baseline(snaps, "2026-12-08")
    assert base["date"] == "2026-12-08" and base["counts"]["eye"]["exact"] == 2
    assert queue_data.baseline(snaps, "2026-11-30") == {}


def test_an_atlas_not_on_cap_counts_its_labels_at_their_least_advanced_request(tmp_path, monkeypatch):
    from cap_tracking import records

    data = tmp_path / "data"
    records.write("atlas", {"atlas_id": "repro", "atlas_name": "Repro"}, data)               # no CAP project
    records.write("atlas", {"atlas_id": "eye", "atlas_name": "Eye",
                            "cap_versions": [{"project_id": "1", "dataset_ids": ["1"]}]}, data)
    for pid, aid in (("pop-001", "repro"), ("pop-002", "repro"), ("pop-003", "eye")):
        records.write("population", {"population_id": pid, "atlas_id": aid, "labels": [{"label_name": pid}]}, data)
    for wid, pid in (("001_repro_a", "pop-001"), ("002_repro_b", "pop-001"), ("003_repro_c", "pop-002"), ("004_eye_d", "pop-003")):
        records.write("work_item", {"work_item_id": wid, "population_id": pid, "kind": "new_term",
                                    "created": "2026-12-01"}, data)
    (data / "decisions.jsonl").write_text("")
    stages = {"001_repro_a": "filed_closed", "002_repro_b": "filed_open", "003_repro_c": "not_started", "004_eye_d": "filed_closed"}
    monkeypatch.setattr(queue_data, "ntr_stage", lambda r: stages[r["row_id"]])

    [a] = queue_data.not_on_cap(data)
    assert (a["atlas_id"], a["cell_sets_counted"]) == ("repro", 2)
    assert (a["ntr_in_cl"], a["ntr_filed"], a["ntr_not_started"]) == (0, 1, 1)
