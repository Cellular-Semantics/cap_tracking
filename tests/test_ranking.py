"""The to-do ranking (cap_tracking.ranking): tiers, then curator priority,
focus areas, quickest first and age. Offline: ancestors are given."""

from cap_tracking import ranking

FOCUS = ranking.Focus(atlases={"kidney": "kidney"}, terms={"CL:0000057": "fibroblast"})
ANC = {"CL:0002553": {"CL:0000057", "CL:0000000"}, "CL:0000359": {"CL:0000000"}}


def row(rid="001_a_b", **kw):
    base = {"row_id": rid, "atlas_id": "retina", "atlas": "Retina", "action_route": "cap_comment",
            "priority": "", "current_cl_id": "", "proposed_cl_id": "", "n_labels": "1", "created": "2026-11-27"}
    return {**base, **kw}


def order(*rows, organoids=()):
    ranked = [(ranking.rank(r, FOCUS, ANC, set(organoids)), r["row_id"]) for r in rows]
    return [rid for rk, rid in sorted(ranked, key=lambda x: (not x[0].ranked, x[0].key))]


def test_cap_edits_come_before_cl_requests_even_in_focus():
    assert order(row("b", action_route="github_issue", atlas_id="kidney"), row("a")) == ["a", "b"]


def test_focus_atlas_or_a_term_under_a_focus_term_ranks_first_in_its_tier():
    plain, atlas, fibro = row("p"), row("k", atlas_id="kidney"), row("f", current_cl_id="CL:0002553")
    assert order(plain, atlas, fibro)[-1] == "p"
    assert "focus: fibroblast" in ranking.rank(fibro, FOCUS, ANC, set()).reason


def test_a_term_not_under_a_focus_term_is_not_in_focus():
    assert "focus" not in ranking.rank(row(current_cl_id="CL:0000359"), FOCUS, ANC, set()).reason


def test_curator_priority_beats_focus_but_not_the_tier():
    high = row("h", priority="high")
    low_focus = row("l", priority="low", atlas_id="kidney")
    cl_high = row("c", priority="high", action_route="github_issue")
    assert order(cl_high, low_focus, row("k", atlas_id="kidney"), high) == ["h", "k", "l", "c"]


def test_quickest_first_then_oldest():
    ready = row("r", proposed_cl_id="CL:0000359", n_labels="3")
    one_label = row("o", n_labels="1", created="2026-12-01")
    two_labels = row("t", n_labels="2")
    older = row("e", n_labels="1", created="2026-11-01")
    assert order(two_labels, one_label, ready, older) == ["r", "e", "o", "t"]


def test_cell_counts_and_feedback_play_no_part():
    a, b = row("a", n_cells="10"), row("b", n_cells="100000", feedback_filed="yes")
    assert ranking.rank(a, FOCUS, ANC, set()).key[:-1] == ranking.rank(b, FOCUS, ANC, set()).key[:-1]


def test_organoid_blocked_and_skipped_items_are_not_ranked():
    assert not ranking.rank(row(atlas_id="heoca"), FOCUS, ANC, {"heoca"}).ranked
    assert not ranking.rank(row(action_route="blocked"), FOCUS, ANC, set()).ranked
    assert order(row("o", atlas_id="heoca"), row("x", action_route="github_issue"), organoids={"heoca"}) == ["x", "o"]


def test_unknown_ancestors_mean_no_cell_type_focus_not_an_error():
    assert "focus" not in ranking.rank(row(current_cl_id="CL:0009999"), FOCUS, {"CL:0009999": None}, set()).reason
