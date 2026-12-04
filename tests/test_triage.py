import io
import json
import urllib.error
import zipfile

import pytest

from cap_tracking import triage

URL = "https://celltype.info/project/1070/dataset/3548"

PAYLOAD = {
    "name": "HGCA v1 - All Cells",
    "labelsets": [
        {"name": "tissue", "mode": "metadata", "labels": [{"id": 1, "name": "colon"}]},
        {
            "name": "hgca_celltype_v1",
            "mode": "cell-labels",
            "labels": [
                {   # mapped only to its category; CL now has the specific term
                    "id": 952106, "name": "Mid Crypt Colonocytes", "fullName": "mid crypt colonocyte",
                    "count": 5431, "ontologyTermId": "CL:1000347", "ontologyTerm": "colonocyte",
                    "ontologyTermExists": False, "categoryOntologyTermId": "CL:1000347",
                    "categoryOntologyTerm": "colonocyte", "markerGenes": ["CEACAM5", "AQP8"],
                    "canonicalMarkerGenes": ["LEFTY1"], "rationale": "Partway up\nthe crypt.",
                    "ontologyAssessment": "GCA supports an intermediate", "synonyms": None,
                },
                {   # unmapped, no evidence
                    "id": 7, "name": "Mystery", "fullName": None, "count": 10,
                    "ontologyTermId": None, "ontologyTerm": None,
                },
                {   # mapped to a term Ubergraph knows, specific hit under it
                    "id": 8, "name": "migDC", "fullName": "migratory dendritic cell", "count": 99,
                    "ontologyTermId": "CL:0000451", "ontologyTerm": "dendritic cell",
                    "categoryOntologyTermId": "CL:0000451", "markerGenes": ["CCR7"],
                    "rationale": "CCR7 high",
                },
            ],
        },
    ],
}


def test_flatten_keeps_only_cell_labels():
    rows = triage.flatten(PAYLOAD, URL)
    assert [r["label"] for r in rows] == ["Mid Crypt Colonocytes", "Mystery", "migDC"]
    first = rows[0]
    assert first["dataset_id"] == "3548" and first["project_id"] == "1070"
    assert first["markers"] == "CEACAM5 | AQP8"
    assert first["rationale"] == "Partway up the crypt."
    assert first["curator_term_exists"] == "false"
    assert first["label_url"] == f"{URL}/label/952106"
    assert rows[1]["curator_term_exists"] == ""


def test_bad_url_is_refused():
    with pytest.raises(ValueError):
        triage.flatten(PAYLOAD, "https://celltype.info/project/1070")


class FakeOQ:
    """Stands in for `uvx … oq`: Ubergraph lacks the new term CL:0019042."""

    def __init__(self):
        self.calls = []

    def __call__(self, argv):
        cmd = argv[argv.index("oq") + 1]
        args = argv[argv.index("oq") + 2 :]
        self.calls.append(cmd)
        if cmd == "release":
            res = {"agree": False, "ols4": {"version": "2026-11-13"}, "ubergraph": {"version": "2026-06-08"}}
            return json.dumps({"warnings": [], "result": res})
        if cmd == "lexical":
            qs = [args[i + 1] for i, a in enumerate(args) if a == "-q"]
            hits = {"mid crypt colonocyte": ("CL:0019042", "mid crypt colonocyte"),
                    "migratory dendritic cell": ("CL:4047054", "migratory dendritic cell")}
            return json.dumps({"warnings": [], "result": [
                {"query": q, "hits": [{"curie": hits[q][0], "label": hits[q][1]}] if q in hits else []}
                for q in qs]})
        if cmd == "term":
            curies = [a for a in args if a.startswith("CL:")]
            known = {"CL:1000347": [], "CL:0000451": [], "CL:4047054": ["CL:0000451"]}
            return json.dumps({"warnings": [], "result": {"terms": [
                {"curie": c, "label": "x", "found": c in known,
                 "subsumed_by": [s for s in known.get(c, []) if s in curies] if c in known else None}
                for c in curies]}})
        if cmd == "hierarchy":
            up = {"CL:0019042": ["CL:0000000", "CL:1000347"]}.get(args[0], [])
            return json.dumps({"warnings": [], "result": {"subsumption": {"terms": [{"curie": c} for c in up]}}})
        raise AssertionError(cmd)


# OLS4's current labels: CL has relabelled CL:1000347 since CAP stored "colonocyte".
OLS = {"CL:1000347": ("crypt top colonocyte", False), "CL:0000451": ("dendritic cell", False),
       "CL:0000001": ("obsolete thing", True)}


def fake_fetch(url):
    curie = url.rsplit("=", 1)[1]
    if curie not in OLS:
        return {"page": {"totalElements": 0}}
    label, obsolete = OLS[curie]
    return {"_embedded": {"terms": [{"obo_id": curie, "label": label, "is_obsolete": obsolete}]}}


def test_ols_status():
    assert triage.ols_status("CL:1000347", fake_fetch) == ("true", "crypt top colonocyte")
    assert triage.ols_status("CL:0000001", fake_fetch) == ("obsolete", "obsolete thing")
    assert triage.ols_status("CL:9999999", fake_fetch) == ("false", "")


def test_ontology_pass_relations_and_ols_fallback():
    rows = triage.flatten(PAYLOAD, URL)
    fake = FakeOQ()
    warnings = triage.ontology_pass(rows, runner=fake, fetch=fake_fetch)
    colon, mystery, mig = rows
    assert (colon["exact_hit_id"], colon["exact_hit_relation"]) == ("CL:0019042", "under-current")
    assert (colon["current_found"], colon["current_label_now"]) == ("true", "crypt top colonocyte")
    assert (mig["exact_hit_id"], mig["exact_hit_relation"]) == ("CL:4047054", "under-current")
    assert mystery["exact_hit_id"] == "" and mystery["current_found"] == ""
    assert any("different CL releases" in w for w in warnings)
    assert fake.calls.count("lexical") == 1 and fake.calls.count("term") == 1


def test_signals():
    rows = triage.flatten(PAYLOAD, URL)
    triage.ontology_pass(rows, runner=FakeOQ(), fetch=fake_fetch)
    triage.add_signals(rows)
    colon, mystery, mig = (set(r["signals"].split()) for r in rows)
    assert {"curator-says-no-term", "has-assessment", "mapped-to-category",
            "name-matches-other-term:under-current", "term-relabelled-in-cl"} <= colon
    assert "term-relabelled-in-cl" not in mig
    assert mystery == {"no-mapping", "no-markers", "no-rationale"}
    assert "mapped-to-category" in mig


def test_obsolete_current_is_flagged():
    payload = {"labelsets": [{"name": "x", "mode": "cell-labels", "labels": [
        {"id": 1, "name": "Old", "ontologyTermId": "CL:0000001", "ontologyTerm": "old thing",
         "markerGenes": ["A"], "rationale": "r"}]}]}
    rows = triage.flatten(payload, URL)
    triage.ontology_pass(rows, runner=FakeOQ(), fetch=fake_fetch)
    triage.add_signals(rows)
    assert rows[0]["signals"] == "current-obsolete"


def test_mark_tracked_matches_whole_words_only():
    rows = triage.flatten(PAYLOAD, URL)
    tracker = [
        {"row_id": "068_gut_mid-crypt-colonocytes", "label": "Mid Crypt Colonocytes"},
        {"row_id": "999_x", "label": "Upper Mid Crypt Colonocytes Extra"},
        {"row_id": "100_y", "label": "migDCs and friends"},
    ]
    triage.mark_tracked(rows, tracker)
    assert rows[0]["tracker_rows"] == "068_gut_mid-crypt-colonocytes 999_x"
    assert rows[2]["tracker_rows"] == ""


def test_write_tsv_round_trips(tmp_path):
    rows = triage.flatten(PAYLOAD, URL)
    out = tmp_path / "t.tsv"
    triage.write_tsv(rows, out)
    lines = out.read_text().splitlines()
    assert lines[0].split("\t") == triage.COLUMNS and len(lines) == 4


def test_count_of_zero_is_kept():
    payload = {"labelsets": [{"name": "x", "mode": "cell-labels", "labels": [
        {"id": 1, "name": "Empty", "count": 0}, {"id": 2, "name": "Unknown"}]}]}
    assert [r["n_cells"] for r in triage.flatten(payload, URL)] == ["0", ""]


def test_current_newer_than_ubergraph():
    # CL:0019042 is in OLS4 but not in Ubergraph (FakeOQ's `term` says not found).
    payload = {"labelsets": [{"name": "x", "mode": "cell-labels", "labels": [
        {"id": 1, "name": "New", "fullName": "mid crypt colonocyte", "ontologyTermId": "CL:0019042",
         "ontologyTerm": "mid crypt colonocyte", "markerGenes": ["A"], "rationale": "r"}]}]}

    def fetch(url):
        return {"_embedded": {"terms": [{"label": "mid crypt colonocyte", "is_obsolete": False}]}}

    rows = triage.flatten(payload, URL)
    triage.ontology_pass(rows, runner=FakeOQ(), fetch=fetch)
    triage.add_signals(rows)
    assert rows[0]["current_in_ubergraph"] == "false"
    assert rows[0]["signals"] == "current-newer-than-ubergraph"

    # A term Ubergraph holds gets no such signal.
    rows = triage.flatten(PAYLOAD, URL)
    triage.ontology_pass(rows, runner=FakeOQ(), fetch=fake_fetch)
    triage.add_signals(rows)
    assert rows[2]["current_in_ubergraph"] == "true"
    assert "current-newer-than-ubergraph" not in rows[2]["signals"]


def test_mapped_to_category_falls_back_to_label():
    payload = {"labelsets": [{"name": "x", "mode": "cell-labels", "labels": [
        {"id": 1, "name": "migDC", "fullName": None, "ontologyTermId": "CL:0000451",
         "ontologyTerm": "dendritic cell", "categoryOntologyTermId": "CL:0000451"},
        {"id": 2, "name": "Dendritic cell", "fullName": None, "ontologyTermId": "CL:0000451",
         "ontologyTerm": "dendritic cell", "categoryOntologyTermId": "CL:0000451"}]}]}
    rows = triage.flatten(payload, URL)
    triage.add_signals(rows)
    assert "mapped-to-category" in rows[0]["signals"]
    assert "mapped-to-category" not in rows[1]["signals"]


def test_term_batches_hold_each_curie_once():
    # 15 labels whose exact hit is their current term, then 2 with distinct
    # pairs: 19 CURIEs. Counting cur == hit twice would overflow into a
    # second `term` call.
    labels = [{"id": i, "name": f"same {i}", "ontologyTermId": f"CL:00000{i:02d}"} for i in range(15)]
    labels += [{"id": 100 + i, "name": f"pair {i}", "ontologyTermId": f"CL:00001{i:02d}"} for i in range(2)]
    payload = {"labelsets": [{"name": "x", "mode": "cell-labels", "labels": labels}]}
    hits = {f"same {i}": f"CL:00000{i:02d}" for i in range(15)}
    hits.update({f"pair {i}": f"CL:00002{i:02d}" for i in range(2)})
    term_calls = []

    def runner(argv):
        cmd = argv[argv.index("oq") + 1]
        args = argv[argv.index("oq") + 2 :]
        if cmd == "release":
            return json.dumps({"result": {"agree": True}})
        if cmd == "lexical":
            qs = [args[i + 1] for i, a in enumerate(args) if a == "-q"]
            return json.dumps({"result": [{"query": q, "hits": [{"curie": hits[q], "label": q}]} for q in qs]})
        if cmd == "term":
            curies = [a for a in args if a.startswith("CL:")]
            term_calls.append(curies)
            return json.dumps({"result": {"terms": [{"curie": c, "found": True} for c in curies]}})
        raise AssertionError(cmd)

    rows = triage.flatten(payload, URL)
    triage.ontology_pass(rows, runner=runner, fetch=lambda url: {})
    assert len(term_calls) == 1 and len(term_calls[0]) == len(set(term_calls[0])) == 19


def test_fetch_cas_uses_cache_unless_refresh(tmp_path, capsys):
    (tmp_path / "3548.json").write_text(json.dumps({"name": "old"}))
    blob = io.BytesIO()
    with zipfile.ZipFile(blob, "w") as z:
        z.writestr("cas.json", json.dumps({"name": "new"}))

    def runner(argv):
        return json.dumps({"capJsonUrlZip": "https://example.org/cas.zip"})

    def fetch(url):
        return blob.getvalue()

    assert triage.fetch_cas(URL, cache_dir=tmp_path, runner=runner, fetch=fetch) == {"name": "old"}
    err = capsys.readouterr().err
    assert "cached CAS JSON for dataset 3548 from 20" in err and "--refresh" in err

    got = triage.fetch_cas(URL, cache_dir=tmp_path, runner=runner, fetch=fetch, refresh=True)
    assert got == {"name": "new"}
    assert json.loads((tmp_path / "3548.json").read_text()) == {"name": "new"}


def test_timeout_names_the_url(monkeypatch):
    def slow_connect(url, timeout):
        assert timeout == triage.TIMEOUT
        raise urllib.error.URLError(TimeoutError("timed out"))

    monkeypatch.setattr(triage.urllib.request, "urlopen", slow_connect)
    with pytest.raises(RuntimeError, match=r"60s from https://example.org/x"):
        triage.fetch_json("https://example.org/x")

    def slow_read(url, timeout):
        raise TimeoutError("timed out")

    monkeypatch.setattr(triage.urllib.request, "urlopen", slow_read)
    with pytest.raises(RuntimeError, match="https://example.org/y"):
        triage.fetch_bytes("https://example.org/y")


def test_refresh_flag_reaches_fetch_cas(monkeypatch, tmp_path):
    from cap_tracking import cli

    seen = {}

    def fake_fetch_cas(url, refresh=False):
        seen["refresh"] = refresh
        return {"labelsets": []}

    monkeypatch.setattr(triage, "fetch_cas", fake_fetch_cas)
    monkeypatch.setattr(cli.records, "tracked_labels", lambda: [])
    cli.main(["triage-labels", URL, "--refresh", "--out", str(tmp_path / "t.tsv")])
    assert seen["refresh"] is True
