"""Anti-hallucination checks (cap_tracking.verify), against a fake OLS4."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from cap_tracking import verify

REPO = Path(__file__).parents[1]

TERMS = {
    "CL:0000057": verify.Term("CL:0000057", True, "fibroblast", synonyms=["fibrocyte"]),
    "CL:0003048": verify.Term("CL:0003048", True, "L cone cell", synonyms=["L cone"]),
    "CL:0000041": verify.Term("CL:0000041", True, "old term", obsolete=True, replaced_by="CL:0000057"),
}


def fake_ols(tmp_path, down=False):
    def fetch(curie):
        if down:
            raise verify.OlsUnreachable("no network")
        return TERMS.get(curie, verify.Term(curie, exists=False))
    return verify.Ols(cache=tmp_path / "cache.json", fetch=fetch)


def test_a_made_up_proposed_term_blocks(tmp_path):
    r = verify.check_record({"proposed_cl_id": "CL:9999999", "proposed_cl_term": "imaginary cell"},
                            fake_ols(tmp_path), "decisions.jsonl")
    assert any("not a CL term" in p and "never write a CL id from memory" in p for p in r.problems)


def test_a_proposed_term_with_the_wrong_name_blocks(tmp_path):
    r = verify.check_record({"proposed_cl_id": "CL:0000057", "proposed_cl_term": "smooth muscle cell"},
                            fake_ols(tmp_path), "x")
    assert r.problems == ["x proposed_cl_id: CL:0000057 is written as 'smooth muscle cell', but OLS4 names it 'fibroblast'"]


def test_an_obsolete_proposed_term_blocks_and_names_its_replacement(tmp_path):
    r = verify.check_record({"proposed_cl_id": "CL:0000041"}, fake_ols(tmp_path), "x")
    assert r.problems and "replaced by CL:0000057" in r.problems[0]


def test_cap_copied_terms_only_warn(tmp_path):
    # CAP showing an old name, an obsolete term or a missing one can be the finding itself.
    data = {"labels": [{"current_cl_id": "CL:0003048", "current_cl_term": "L cone"},
                       {"current_cl_id": "CL:0000041", "current_cl_term": "old term"},
                       {"current_cl_id": "CL:9999999"}]}
    r = verify.check_record(data, fake_ols(tmp_path), "pop")
    assert r.problems == [] and len(r.warnings) == 3
    assert "a synonym; its current name is 'L cone cell'" in r.warnings[0]


def test_a_pending_new_term_only_warns(tmp_path):
    r = verify.check_record({"new_term_request": {"new_cl_id": "CL:9900000"}}, fake_ols(tmp_path), "wi")
    assert r.problems == [] and "CL release" in r.warnings[0]


def test_a_made_up_id_in_dossier_text_blocks(tmp_path):
    r = verify.check_markdown("Mapped to CL:0000057; see also CL:1234567.", fake_ols(tmp_path), "d.md")
    assert r.problems == ["d.md: CL:1234567 is not a CL term, in OLS4 or in CL's development version. "
                          "Look it up with OLS4; never write a CL id from memory."]


def test_a_verdict_term_must_carry_the_current_name(tmp_path):
    ols = fake_ols(tmp_path)
    ok = verify.check_markdown("", ols, "d.md", [(9, "none (interim CL:0000057 fibroblast for the Fib labels)")])
    bad = verify.check_markdown("", ols, "d.md", [(9, "CL:0000057 pericyte")])
    assert ok.problems == [] and "OLS4 names it 'fibroblast'" in bad.problems[0]


def test_ols_down_warns_and_never_blocks(tmp_path):
    r = verify.check_record({"proposed_cl_id": "CL:9999999"}, fake_ols(tmp_path, down=True), "x")
    assert r.problems == [] and "not verified" in r.warnings[0]


def test_lookups_are_cached(tmp_path):
    calls = []
    ols = verify.Ols(cache=tmp_path / "c.json", fetch=lambda c: calls.append(c) or TERMS["CL:0000057"])
    ols.term("CL:0000057")
    verify.Ols(cache=tmp_path / "c.json", fetch=lambda c: calls.append(c)).term("CL:0000057")
    assert calls == ["CL:0000057"]


def test_a_verdict_data_path_must_exist(tmp_path):
    class V:
        line = 5
        def get(self, key):
            return "reports/retina/raw/039_retina_db5/does-not-exist.tsv"
    r = verify.check_evidence_paths([V()], Path("d.md"), repo=tmp_path)
    assert "doesn't exist" in r.problems[0]


def test_the_hook_blocks_a_made_up_id_in_a_new_term_draft(tmp_path):
    # End to end through .claude/hooks/check_written_file.py, with OLS4 answered from a primed cache.
    draft_dir = REPO / "reports" / "_hooktest" / "cl_term_requests"
    draft_dir.mkdir(parents=True, exist_ok=True)
    draft = draft_dir / "draft.md"
    cache = REPO / ".cache" / "ols_cl_terms.json"
    before = cache.read_text() if cache.exists() else None
    try:
        ols = verify.Ols(fetch=lambda c: TERMS.get(c, verify.Term(c, exists=False)))
        ols.term("CL:7777777")
        draft.write_text("Parent: CL:7777777\n")
        p = subprocess.run([sys.executable, str(REPO / ".claude/hooks/check_written_file.py")],
                           input=json.dumps({"tool_input": {"file_path": str(draft)}}),
                           capture_output=True, text=True, cwd=REPO)
        assert p.returncode == 2 and "CL:7777777 is not a CL term" in p.stderr
    finally:
        draft.unlink(missing_ok=True)
        for d in (draft_dir, draft_dir.parent):
            d.rmdir()
        if before is None:
            cache.unlink(missing_ok=True)
        else:
            cache.write_text(before)


def test_a_term_not_yet_released_warns_but_its_name_is_still_checked(tmp_path):
    unreleased = verify.Term("CL:0019054", True, "choroidal melanocyte", unreleased=True)
    ols = verify.Ols(cache=tmp_path / "c.json", fetch=lambda c: unreleased)
    ok = verify.check_record({"proposed_cl_id": "CL:0019054", "proposed_cl_term": "choroidal melanocyte"}, ols, "x")
    assert ok.problems == [] and "not yet released" in ok.warnings[0]
    bad = verify.check_record({"proposed_cl_id": "CL:0019054", "proposed_cl_term": "uveal melanocyte"}, ols, "x")
    assert bad.problems and "names it 'choroidal melanocyte'" in bad.problems[0]


def test_cl_master_lookup_reads_the_development_file(tmp_path):
    owl = ('Declaration(Class(obo:CL_0019054))\n'
           'AnnotationAssertion(rdfs:label obo:CL_0019054 "choroidal melanocyte"@en)\n')
    t = verify.cl_master_term("CL:0019054", cache=tmp_path / "cl.owl", fetch=lambda: owl)
    assert (t.exists, t.unreleased, t.label) == (True, True, "choroidal melanocyte")
    assert verify.cl_master_term("CL:9999999", cache=tmp_path / "cl.owl") is None


NEW_TERM_OWL = ('Declaration(Class(obo:CL_0020152))\n'
                'AnnotationAssertion(rdfs:label obo:CL_0020152 "corneal basal epithelial cell"@en)\n')


def _aged_copy(tmp_path, minutes: float) -> Path:
    """A cached development file without CL:0020152, fetched `minutes` ago."""
    import os, time
    cache = tmp_path / "cl.owl"
    cache.write_text("Declaration(Class(obo:CL_0000575))\n")
    then = time.time() - minutes * 60
    os.utime(cache, (then, then))
    return cache


def test_an_id_added_to_cl_since_the_copy_was_fetched_is_found(tmp_path):
    # 2026-12-15: copy fetched 10:12, CL added CL:0020152 at 11:32; checked at 15:00.
    cache = _aged_copy(tmp_path, minutes=5 * 60)
    t = verify.cl_master_term("CL:0020152", cache=cache, fetch=lambda: NEW_TERM_OWL)
    assert (t.exists, t.unreleased, t.label) == (True, True, "corneal basal epithelial cell")
    assert "CL_0020152" in cache.read_text()  # the copy was refreshed


def test_a_missing_id_in_a_recent_copy_does_not_download_again(tmp_path):
    cache = _aged_copy(tmp_path, minutes=10)

    def must_not_fetch():
        raise AssertionError("downloaded again within the hour")

    assert verify.cl_master_term("CL:0020152", cache=cache, fetch=must_not_fetch) is None


def _offline():
    import urllib.error
    raise urllib.error.URLError("offline")


def test_a_failed_recheck_keeps_the_copy_and_says_it_could_not_check(tmp_path):
    cache = _aged_copy(tmp_path, minutes=5 * 60)
    with pytest.raises(verify.OlsUnreachable):
        verify.cl_master_term("CL:0020152", cache=cache, fetch=_offline)
    assert "CL_0000575" in cache.read_text()
    # an id the copy does declare is still found
    assert verify.cl_master_term("CL:0000575", cache=cache, fetch=_offline).exists


def test_a_new_id_is_a_warning_not_a_block_when_github_cannot_be_reached(tmp_path, monkeypatch):
    # No copy at all, OLS4 doesn't have the id (unreleased), GitHub unreachable.
    monkeypatch.setattr(verify, "CL_MASTER_CACHE", tmp_path / "none.owl")
    monkeypatch.setattr(verify.urllib.request, "urlopen", lambda *a, **k: _offline())
    with pytest.raises(verify.OlsUnreachable):
        verify.cl_master_term("CL:0020152", cache=tmp_path / "none.owl")
    ols = verify.Ols(cache=tmp_path / "c.json",
                     fetch=lambda c: verify.cl_master_term(c, cache=tmp_path / "none.owl") or verify.Term(c, False))
    res = verify.check_term(ols, "CL:0020152", "claim", None, "dossier")
    assert res.problems == [] and "couldn't check" in res.warnings[0]
