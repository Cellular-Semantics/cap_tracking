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


def test_a_filed_request_waits_on_cl_even_before_its_state_is_synced():
    assert queue_data.waiting_on_cl(_row("filed", "open"))
    assert queue_data.waiting_on_cl(_row("filed", ""))           # filed since the last sync
    assert not queue_data.waiting_on_cl(_row("done", "closed"))
    assert not queue_data.waiting_on_cl(_row("drafted", ""))
    assert not queue_data.waiting_on_cl(_row("filed", "", route="cap_comment"))
