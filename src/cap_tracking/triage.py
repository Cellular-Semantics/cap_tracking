"""Triage, the mechanical part: one row per CAP cell label, with cheap signals.

For each dataset: fetch CAP's CAS JSON export (via `cap download-urls`), flatten
its cell-label labelsets, flag what the export itself says (no mapping, curator
says no term exists, mapped only to the broad category, ...) and, optionally,
run one batched exact-name search per label against CL (via `oq`) to see
whether a term named like the label exists and how it sits relative to the
current mapping.

The judgement (what is a real candidate, how urgent) belongs to the `triage`
skill. Nothing here writes the tracker; it is read only to say which labels
may already be tracked.
"""

from __future__ import annotations

import csv
import io
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
import zipfile
from collections.abc import Callable, Iterable
from datetime import datetime
from pathlib import Path

CAP_FROM = os.environ.get(
    "CAP_FROM",
    "git+https://github.com/Cellular-Semantics/cap_skills@pkg-cap-client--v0.4.0#subdirectory=packages/cap-client",
)
OQ_FROM = os.environ.get(
    "OQ_FROM",
    "git+https://github.com/Cellular-Semantics/atlas-skills@pkg-onto-query--v0.4.0#subdirectory=packages/onto-query",
)
OLS_TERM_URL = "https://www.ebi.ac.uk/ols4/api/ontologies/cl/terms?obo_id={curie}"
CACHE_DIR = Path("reports/triage/raw/cas")
BATCH = 20
TIMEOUT = 60  # seconds per HTTP request (OLS4, CAS download)

COLUMNS = [
    "dataset_id", "project_id", "dataset_name", "labelset", "label_id", "label",
    "full_name", "n_cells", "current_id", "current_term", "curator_term_exists",
    "category_id", "category_term", "markers", "canonical_markers",
    "negative_markers", "synonyms", "rationale", "rationale_dois",
    "ontology_assessment", "current_found", "current_label_now", "current_in_ubergraph",
    "exact_hit_id", "exact_hit_term",
    "exact_hit_relation", "signals", "tracker_rows", "label_url",
]

_DATASET_URL_RE = re.compile(r"/project/(\d+)/dataset/(\d+)")

Runner = Callable[[list[str]], str]
Fetcher = Callable[[str], dict]


def fetch_bytes(url: str, timeout: float = TIMEOUT) -> bytes:
    """GET url. A timeout raises an error naming the URL instead of hanging."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read()
    except TimeoutError as e:  # timed out while reading
        raise RuntimeError(f"no response after {timeout:g}s from {url}") from e
    except urllib.error.URLError as e:  # timed out while connecting
        if isinstance(e.reason, TimeoutError):
            raise RuntimeError(f"no response after {timeout:g}s from {url}") from e
        raise


def fetch_json(url: str) -> dict:
    return json.loads(fetch_bytes(url))


def run_tool(argv: list[str]) -> str:
    return subprocess.run(argv, capture_output=True, text=True, check=True).stdout


def cap(args: list[str], runner: Runner = run_tool) -> dict:
    return json.loads(runner(["uvx", "-q", "--from", CAP_FROM, "cap", *args]))


def oq(args: list[str], runner: Runner = run_tool) -> dict:
    return json.loads(runner(["uvx", "-q", "--from", OQ_FROM, "oq", *args]))


def parse_dataset_url(url: str) -> tuple[str, str]:
    m = _DATASET_URL_RE.search(url)
    if not m:
        raise ValueError(f"not a CAP dataset URL (…/project/<p>/dataset/<d>): {url!r}")
    return m.group(1), m.group(2)


def fetch_cas(url: str, cache_dir: Path = CACHE_DIR, runner: Runner = run_tool,
              refresh: bool = False, fetch: Callable[[str], bytes] = fetch_bytes) -> dict:
    """The dataset's CAS JSON, cached under cache_dir.

    A cached copy is used unless refresh is set, and its date is printed:
    CAP edits made since then are not in it.
    """
    _, dataset_id = parse_dataset_url(url)
    dest = cache_dir / f"{dataset_id}.json"
    if dest.exists() and not refresh:
        when = datetime.fromtimestamp(dest.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
        print(f"Using cached CAS JSON for dataset {dataset_id} from {when} ({dest}); "
              "pass --refresh to download it again.", file=sys.stderr)
        return json.loads(dest.read_text())
    zip_url = cap(["download-urls", url], runner).get("capJsonUrlZip")
    if not zip_url:
        raise RuntimeError(f"dataset {dataset_id} exposes no CAS JSON download")
    blob = fetch(zip_url)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        payload = json.loads(z.read(z.namelist()[0]))
    cache_dir.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(payload))
    return payload


def _join(values) -> str:
    return " | ".join(v for v in (values or []) if v)


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def flatten(payload: dict, url: str) -> list[dict]:
    """One row per label in every cell-labels labelset."""
    project_id, dataset_id = parse_dataset_url(url)
    base = f"https://celltype.info/project/{project_id}/dataset/{dataset_id}"
    rows = []
    for ls in payload.get("labelsets", []):
        if ls.get("mode") != "cell-labels":
            continue
        for lab in ls.get("labels", []):
            exists = lab.get("ontologyTermExists")
            rows.append({
                "dataset_id": dataset_id,
                "project_id": project_id,
                "dataset_name": payload.get("name", ""),
                "labelset": ls.get("name", ""),
                "label_id": str(lab.get("id", "")),
                "label": lab.get("name") or "",
                "full_name": lab.get("fullName") or "",
                "n_cells": "" if lab.get("count") is None else str(lab["count"]),
                "current_id": lab.get("ontologyTermId") or "",
                "current_term": lab.get("ontologyTerm") or "",
                "curator_term_exists": "" if exists is None else str(bool(exists)).lower(),
                "category_id": lab.get("categoryOntologyTermId") or "",
                "category_term": lab.get("categoryOntologyTerm") or "",
                "markers": _join(lab.get("markerGenes")),
                "canonical_markers": _join(lab.get("canonicalMarkerGenes")),
                "negative_markers": _join(lab.get("negativeMarkerGenes")),
                "synonyms": _join(lab.get("synonyms")),
                "rationale": (lab.get("rationale") or "").replace("\n", " ").strip(),
                "rationale_dois": _join(lab.get("rationaleDois")),
                "ontology_assessment": (lab.get("ontologyAssessment") or "").replace("\n", " ").strip(),
                "current_found": "",
                "current_label_now": "",
                "current_in_ubergraph": "",
                "exact_hit_id": "",
                "exact_hit_term": "",
                "exact_hit_relation": "",
                "signals": "",
                "tracker_rows": "",
                "label_url": f"{base}/label/{lab.get('id')}" if lab.get("id") else base,
            })
    return rows


def _chunks(items: list[str], n: int = BATCH) -> Iterable[list[str]]:
    for i in range(0, len(items), n):
        yield items[i : i + n]


def ols_status(curie: str, fetch: Fetcher = fetch_json) -> tuple[str, str]:
    """(found, label) from OLS4, which carries the newest CL release.

    found is "true", "obsolete" or "false" (not in CL at all).
    """
    try:
        terms = fetch(OLS_TERM_URL.format(curie=curie)).get("_embedded", {}).get("terms", [])
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "false", ""
        raise
    if not terms:
        return "false", ""
    t = terms[0]
    return ("obsolete" if t.get("is_obsolete") else "true"), t.get("label") or ""


def ontology_pass(rows: list[dict], runner: Runner = run_tool, fetch: Fetcher = fetch_json) -> list[str]:
    """Fill current_found, current_label_now, current_in_ubergraph and exact_hit_* in place.

    Returns warnings from oq, deduplicated.
    """
    warnings: list[str] = []
    status: dict[str, tuple[str, str]] = {}
    for r in rows:
        cur = r["current_id"]
        if cur.startswith("CL:"):
            if cur not in status:
                status[cur] = ols_status(cur, fetch)
            r["current_found"], r["current_label_now"] = status[cur]

    release = oq(["release", "-o", "cl"], runner).get("result", {})
    if release.get("agree") is False:
        versions = {k: (release.get(k) or {}).get("version") for k in ("ols4", "ubergraph")}
        warnings.append(
            f"OLS4 and Ubergraph serve different CL releases {versions}; terms Ubergraph "
            "lacks are checked against OLS4's hierarchy instead"
        )
    names = sorted({r["full_name"] or r["label"] for r in rows if (r["full_name"] or r["label"])})
    exact: dict[str, tuple[str, str]] = {}
    for chunk in _chunks(names):
        args = ["lexical", "-o", "cl", "--probes", "exact", "--compact"]
        for q in chunk:
            args += ["-q", q]
        out = oq(args, runner)
        warnings += out.get("warnings", [])
        for res in out.get("result", []):
            hits = [h for h in res.get("hits", []) if h.get("curie", "").startswith("CL:")]
            # Prefer a hit whose label is the query itself over a synonym match.
            hits.sort(key=lambda h: _norm(h.get("label", "")) != _norm(res["query"]))
            if hits:
                exact[res["query"]] = (hits[0]["curie"], hits[0].get("label", ""))

    pairs: list[tuple[dict, str, str]] = []
    for r in rows:
        hit = exact.get(r["full_name"] or r["label"])
        if hit:
            r["exact_hit_id"], r["exact_hit_term"] = hit
        cur = r["current_id"] if r["current_id"].startswith("CL:") else ""
        if cur or hit:
            pairs.append((r, cur, hit[0] if hit else ""))

    # `term` reports, per CURIE, which other CURIEs in the same call it sits
    # under, so each current/hit pair must land in the same call.
    batches: list[list[str]] = [[]]
    for _, cur, hit in pairs:
        pair = list(dict.fromkeys(c for c in (cur, hit) if c))  # cur may equal hit
        need = [c for c in pair if c not in batches[-1]]
        if len(batches[-1]) + len(need) > BATCH:
            batches.append([])
            need = pair
        batches[-1].extend(need)

    found: dict[str, bool] = {}
    under: set[tuple[str, str]] = set()  # (child, ancestor)
    for batch in (b for b in batches if b):
        out = oq(["term", *batch, "-o", "cl"], runner)
        warnings += out.get("warnings", [])
        for b in out.get("result", {}).get("terms", []):
            found[b["curie"]] = bool(b.get("found")) and not _is_obsolete(b)
            under.update((b["curie"], a) for a in b.get("subsumed_by") or [])

    for r, cur, _ in pairs:
        if cur and cur in found:
            r["current_in_ubergraph"] = str(found[cur]).lower()

    # Ubergraph can lag OLS4 by months. For a term it doesn't hold, fall back
    # to OLS4's ancestors: present there means new, not obsolete.
    ols_up: dict[str, set[str] | None] = {}

    def ancestors(curie: str) -> set[str] | None:
        if curie not in ols_up:
            out = oq(["hierarchy", curie, "-o", "cl", "-d", "up"], runner)
            terms = (out.get("result", {}).get("subsumption") or {}).get("terms") or []
            ols_up[curie] = {t["curie"] for t in terms} or None
        return ols_up[curie]

    for r, cur, hit in pairs:
        if not (cur and hit):
            continue
        if hit == cur:
            r["exact_hit_relation"] = "is-current"
        elif not (found.get(cur) and found.get(hit)):
            if cur in (ancestors(hit) or set()):
                r["exact_hit_relation"] = "under-current"
            elif hit in (ancestors(cur) or set()):
                r["exact_hit_relation"] = "above-current"
            elif ancestors(hit) is None or ancestors(cur) is None:
                r["exact_hit_relation"] = "unknown"
            else:
                r["exact_hit_relation"] = "other-branch"
        elif (hit, cur) in under:
            r["exact_hit_relation"] = "under-current"
        elif (cur, hit) in under:
            r["exact_hit_relation"] = "above-current"
        else:
            r["exact_hit_relation"] = "other-branch"
    return list(dict.fromkeys(warnings))


def _is_obsolete(block: dict) -> bool:
    ann = block.get("annotations") or {}
    if any(str(v).lower() == "true" for v in ann.get("deprecated", []) + ann.get("owl:deprecated", [])):
        return True
    return str(block.get("label", "")).lower().startswith("obsolete")


def add_signals(rows: list[dict]) -> None:
    """Cheap, mechanical flags. Each says where to look, not what is wrong."""
    for r in rows:
        s = []
        if not r["current_id"]:
            s.append("no-mapping")
        if r["current_found"] == "false":
            s.append("current-not-found")
        elif r["current_found"] == "obsolete":
            s.append("current-obsolete")
        else:
            if r["current_label_now"] and _norm(r["current_label_now"]) != _norm(r["current_term"]):
                s.append("term-relabelled-in-cl")
            if r["current_found"] == "true" and r["current_in_ubergraph"] == "false":
                s.append("current-newer-than-ubergraph")
        if r["curator_term_exists"] == "false":
            s.append("curator-says-no-term")
        if r["ontology_assessment"]:
            s.append("has-assessment")
        if (r["current_id"] and r["current_id"] == r["category_id"]
                and (r["full_name"] or r["label"])
                and _norm(r["full_name"] or r["label"]) != _norm(r["current_term"])):
            s.append("mapped-to-category")
        rel = r["exact_hit_relation"]
        if r["exact_hit_id"] and rel != "is-current":
            s.append(f"name-matches-other-term:{rel or 'unknown'}")
        if not r["markers"] and not r["canonical_markers"]:
            s.append("no-markers")
        if not r["rationale"]:
            s.append("no-rationale")
        r["signals"] = " ".join(s)


def mark_tracked(rows: list[dict], tracker_rows: list[dict]) -> None:
    """Possible tracker rows for each label, by label name.

    A hint only. Tracker `label` is free text (sometimes several labels), so
    this looks for the label name inside it and never parses it. Project ids
    are not compared: CAP republishes atlases under new ids.
    """
    for r in rows:
        name = _norm(r["label"])
        if not name:
            continue
        pattern = re.compile(rf"(^| ){re.escape(name)}( |$)")
        r["tracker_rows"] = " ".join(
            t["row_id"] for t in tracker_rows if pattern.search(_norm(t.get("label", "")))
        )


def write_tsv(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
