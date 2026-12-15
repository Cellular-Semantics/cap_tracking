"""Anti-hallucination checks on files an agent or a person writes.

Checks facts that can be checked, so a made-up one can't pass as real:

- CL term ids (H1). Every `CL:nnnnnnn` is looked up in OLS4, which carries
  the newest CL release. How strictly depends on where it sits, read from
  the schemas (generated/vocab.py CL_ID_SLOTS):
    claim     -- something we assert (a proposed term, a dossier verdict's
                 `term`): must exist, not be obsolete, and any name written
                 with it must be OLS4's current name.
    cap_copy  -- copied from CAP (current_cl_id, feedback): a missing or
                 obsolete term is a warning, never a block, since that can
                 be the very problem being recorded.
    pending   -- a term we expect soon (new_cl_id): missing is a warning.
  Free text in dossiers and drafts: every id must exist.
- Evidence paths (H5). A dossier verdict's `data:` path must exist.

Problems block (the hook exits 2 and the agent must fix them). Warnings are
shown but don't block. If OLS4 can't be reached, that's a warning: work
carries on, and CI checks again later.

Used by .claude/hooks/check_written_file.py; written so pre-commit and CI can
call the same functions.
"""

from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

from cap_tracking.generated import vocab

REPO = Path(__file__).resolve().parents[2]
CACHE = REPO / ".cache" / "ols_cl_terms.json"
CACHE_DAYS = 7
OLS = "https://www.ebi.ac.uk/ols4/api/ontologies/cl/terms?obo_id={}"
CL_ID = re.compile(r"\bCL:\d{7}\b")
# "CL:0000575 corneal epithelial cell" in a verdict's term: the name runs to ; ) , or the end.
CL_WITH_NAME = re.compile(r"\b(CL:\d{7})\s+([A-Za-z][^;),\n]*)")


@dataclass
class Term:
    curie: str
    exists: bool
    label: str = ""
    obsolete: bool = False
    synonyms: list[str] = field(default_factory=list)
    replaced_by: str = ""
    # In CL's development version (GitHub master) but not yet in a release.
    unreleased: bool = False


@dataclass
class Result:
    problems: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def extend(self, other: "Result") -> None:
        self.problems += other.problems
        self.warnings += other.warnings


class OlsUnreachable(Exception):
    pass


class Ols:
    """CL term lookups against OLS4, cached on disk for CACHE_DAYS."""

    def __init__(self, cache: Path = CACHE, fetch=None):
        self.cache_path = cache
        self._fetch = fetch or _fetch_ols
        try:
            self._cache = json.loads(cache.read_text())
        except (OSError, ValueError):
            self._cache = {}

    def term(self, curie: str) -> Term:
        hit = self._cache.get(curie)
        if hit and time.time() - hit["at"] < CACHE_DAYS * 86400:
            cached = Term(**hit["term"])
            # A cached "not found" may since have appeared in CL's development version.
            if not cached.exists and self._fetch is _fetch_ols:
                return cl_master_term(curie) or cached
            return cached
        term = self._fetch(curie)
        self._cache[curie] = {"at": time.time(), "term": term.__dict__}
        try:
            self.cache_path.parent.mkdir(parents=True, exist_ok=True)
            self.cache_path.write_text(json.dumps(self._cache, indent=1, sort_keys=True))
        except OSError:
            pass
        return term

    def ancestors(self, curies, fetch=None) -> dict[str, set[str] | None]:
        """Each CL term's is_a ancestors (CL ids), cached like terms. Missing
        ones are fetched several at a time. None for a term OLS4 couldn't
        give (unreachable, or not in OLS4): callers treat that as "unknown",
        never as "no ancestors"."""
        fetch = fetch or _fetch_ancestors
        out, todo = {}, []
        for c in dict.fromkeys(curies):
            hit = self._cache.get("anc:" + c)
            if hit and time.time() - hit["at"] < CACHE_DAYS * 86400:
                out[c] = set(hit["ancestors"])
            else:
                todo.append(c)
        if todo:
            from concurrent.futures import ThreadPoolExecutor

            def one(c):
                try:
                    return c, fetch(c)
                except OlsUnreachable:
                    return c, None

            with ThreadPoolExecutor(max_workers=8) as pool:
                for c, anc in pool.map(one, todo):
                    out[c] = anc
                    if anc is not None:
                        self._cache["anc:" + c] = {"at": time.time(), "ancestors": sorted(anc)}
            try:
                self.cache_path.parent.mkdir(parents=True, exist_ok=True)
                self.cache_path.write_text(json.dumps(self._cache, indent=1, sort_keys=True))
            except OSError:
                pass
        return out


OLS_ANCESTORS = "https://www.ebi.ac.uk/ols4/api/ontologies/cl/terms/{}/ancestors?size=1000"


def _fetch_ancestors(curie: str, tries: int = 2) -> set[str]:
    """A CL term's is_a ancestors from OLS4, as CL ids."""
    iri = "http://purl.obolibrary.org/obo/" + curie.replace(":", "_")
    url = OLS_ANCESTORS.format(urllib.parse.quote(urllib.parse.quote(iri, safe=""), safe=""))
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                data = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404 or attempt == tries - 1:
                raise OlsUnreachable(f"OLS4 answered {e.code}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt == tries - 1:
                raise OlsUnreachable(str(e)) from e
    return {t["obo_id"] for t in data.get("_embedded", {}).get("terms", []) if str(t.get("obo_id", "")).startswith("CL:")}


CL_MASTER = "https://raw.githubusercontent.com/obophenotype/cell-ontology/master/src/ontology/cl-edit.owl"
CL_MASTER_CACHE = REPO / ".cache" / "cl-edit.owl"
CL_MASTER_HOURS = 24
# An id missing from a copy older than this is looked up again in a fresh
# download: CL adds terms (often from our own requests) during the day, and
# a stale copy would call a real new id "not a CL term", which blocks.
CL_MASTER_RECHECK_MINUTES = 60


def _cl_master_age(cache: Path) -> float | None:
    """Seconds since the cached development file was fetched; None if absent."""
    return time.time() - cache.stat().st_mtime if cache.exists() else None


def _cl_master_download(cache: Path, fetch=None) -> str:
    text = fetch() if fetch else urllib.request.urlopen(CL_MASTER, timeout=60).read().decode()
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(text)
    return text


_FETCH_ERRORS = (urllib.error.URLError, TimeoutError, OSError)


def cl_master_term(curie: str, cache: Path = CL_MASTER_CACHE, fetch=None) -> Term | None:
    """A term from CL's development version (cl-edit.owl on GitHub master),
    for ids OLS4 doesn't have yet because they aren't released. The file is
    cached for a day, but an id missing from a copy over an hour old is
    looked up again in a fresh download (at most one an hour, since each
    download restarts the clock). None if an up-to-date copy doesn't declare
    it. If the file can't be downloaded and the copy we have (if any)
    doesn't declare the id, raises OlsUnreachable: "couldn't check" is a
    warning, never "not a CL term", which blocks."""
    iri = "obo:" + curie.replace(":", "_")
    declared = f"Declaration(Class({iri}))"
    text, failed = None, None
    age = _cl_master_age(cache)
    if age is not None:
        try:
            text = cache.read_text()
        except OSError:
            age = None
    if (age is None or age >= CL_MASTER_HOURS * 3600
            or (declared not in text and age >= CL_MASTER_RECHECK_MINUTES * 60)):
        try:
            text = _cl_master_download(cache, fetch)
        except _FETCH_ERRORS as e:
            failed = e  # keep any copy we have: an id it declares still exists
    if text is None or (failed is not None and declared not in text):
        raise OlsUnreachable(f"couldn't download CL's development file: {failed}")
    if declared not in text:
        return None
    label = re.search(rf'AnnotationAssertion\(rdfs:label {re.escape(iri)} "([^"]*)"', text)
    syns = re.findall(rf'AnnotationAssertion\((?:[^ ]+ )?oboInOwl:has\w*Synonym {re.escape(iri)} "([^"]*)"', text)
    obsolete = f"AnnotationAssertion(owl:deprecated {iri} \"true\"^^xsd:boolean)" in text
    return Term(curie, exists=True, label=label.group(1) if label else "", obsolete=obsolete,
                synonyms=syns, unreleased=True)


def _fetch_ols(curie: str, tries: int = 2) -> Term:
    """OLS4's record of a CL term; if OLS4 has none, CL's development version."""
    term = _fetch_ols_only(curie, tries)
    if not term.exists:
        return cl_master_term(curie) or term
    return term


def _fetch_ols_only(curie: str, tries: int = 2) -> Term:
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(OLS.format(urllib.parse.quote(curie)), timeout=20) as r:
                data = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return Term(curie, exists=False)
            if attempt == tries - 1:
                raise OlsUnreachable(f"OLS4 answered {e.code}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt == tries - 1:
                raise OlsUnreachable(str(e)) from e
    terms = [t for t in data.get("_embedded", {}).get("terms", []) if t.get("obo_id") == curie]
    if not terms:
        return Term(curie, exists=False)
    t = next((t for t in terms if t.get("is_defining_ontology")), terms[0])
    return Term(curie, exists=True, label=t.get("label") or "", obsolete=bool(t.get("is_obsolete")),
                synonyms=list(t.get("synonyms") or []), replaced_by=str(t.get("term_replaced_by") or ""))


def _norm(s: str) -> str:
    return " ".join(str(s).lower().split())


def _names(written: str, label: str) -> bool:
    """Is `written` this name, perhaps followed by more prose ("fibroblast for the Fib labels")?"""
    w, lab = _norm(written), _norm(label)
    return w == lab or w.startswith(lab + " ")


def check_term(ols: Ols, curie: str, level: str, name: str | None, where: str) -> Result:
    """One CL id at one strictness level, with the name written next to it if any."""
    res = Result()
    try:
        t = ols.term(curie)
    except OlsUnreachable as e:
        res.warnings.append(f"{where}: couldn't check {curie} in OLS4 ({e}); not verified")
        return res
    blocking = level == "claim"
    if not t.exists:
        msg = f"{where}: {curie} is not a CL term, in OLS4 or in CL's development version"
        if level == "claim" or level == "free_text":
            res.problems.append(msg + ". Look it up with OLS4; never write a CL id from memory.")
        else:
            res.warnings.append(msg + (" (expected if it isn't in a CL release yet)" if level == "pending" else ""))
        return res
    if t.unreleased:
        res.warnings.append(f"{where}: {curie} ({t.label}) is in CL's development version but not yet "
                            "released, so OLS4 doesn't have it yet")
    if t.obsolete:
        msg = f"{where}: {curie} ({t.label}) is obsolete in CL" + (f"; replaced by {t.replaced_by}" if t.replaced_by else "")
        (res.problems if blocking else res.warnings).append(msg)
    if name and not _names(name, t.label):
        if any(_names(name, s) for s in t.synonyms):
            res.warnings.append(f"{where}: {curie} is written as {name!r}, a synonym; its current name is {t.label!r}")
        else:
            msg = f"{where}: {curie} is written as {name!r}, but OLS4 names it {t.label!r}"
            (res.problems if blocking else res.warnings).append(msg)
    return res


def _walk(data, path=""):
    """Every dict in a nested structure, with a readable path."""
    if isinstance(data, dict):
        yield path, data
        for k, v in data.items():
            yield from _walk(v, f"{path}.{k}" if path else k)
    elif isinstance(data, list):
        for i, v in enumerate(data):
            yield from _walk(v, f"{path}[{i}]")


def check_record(data, ols: Ols, where: str) -> Result:
    """CL ids in a parsed YAML/JSON record, each checked as its schema slot says."""
    res = Result()
    for path, d in _walk(data):
        for slot, (level, label_slot) in vocab.CL_ID_SLOTS.items():
            if slot not in d or not d[slot]:
                continue
            values = d[slot] if isinstance(d[slot], list) else [d[slot]]
            name = d.get(label_slot) if label_slot else None
            for v in values:
                for curie in CL_ID.findall(str(v)):
                    res.extend(check_term(ols, curie, level, name if len(values) == 1 else None,
                                          f"{where} {path + '.' if path else ''}{slot}"))
    return res


def check_markdown(text: str, ols: Ols, where: str, verdict_terms: list[tuple[int, str]] = ()) -> Result:
    """Free text: every CL id must exist. A verdict's `term` is a claim, name and all."""
    res = Result()
    claimed = set()
    for line, term in verdict_terms:
        for curie, name in CL_WITH_NAME.findall(term):
            claimed.add(curie)
            res.extend(check_term(ols, curie, "claim", name.strip(), f"{where} line {line} verdict term"))
        for curie in set(CL_ID.findall(term)) - claimed:
            claimed.add(curie)
            res.extend(check_term(ols, curie, "claim", None, f"{where} line {line} verdict term"))
    for curie in sorted(set(CL_ID.findall(text)) - claimed):
        res.extend(check_term(ols, curie, "free_text", None, where))
    return res


def _gitignored(ref: str, repo: Path) -> bool:
    import subprocess

    try:
        return subprocess.run(["git", "check-ignore", "-q", "--no-index", ref], cwd=repo).returncode == 0
    except OSError:
        return False


def check_evidence_paths(verdicts, path: Path, repo: Path = REPO) -> Result:
    """A verdict's `data:` should name raw outputs that exist, or say "none"."""
    res = Result()
    for v in verdicts:
        data = v.get("data").strip()
        if not data or data.lower().startswith("none"):
            continue
        for ref in re.findall(r"(reports/[^\s,;)`'\"]+)", data):
            if (repo / ref).exists():
                continue
            if _gitignored(ref, repo):
                # Raw outputs are never in git, so on any other copy they're absent by design.
                res.warnings.append(f"{path} line {v.line}: verdict data names {ref}; raw outputs aren't kept "
                                    "in git, so it can't be confirmed on this copy")
            else:
                res.problems.append(f"{path} line {v.line}: verdict data names {ref}, which doesn't exist")
    return res


def check_file(path: Path, ols: Ols | None = None) -> Result:
    """Every anti-hallucination check that applies to one file."""
    import yaml

    ols = ols or Ols()
    where = str(path.relative_to(REPO)) if path.is_absolute() and REPO in path.parents else str(path)
    text = path.read_text()
    if path.suffix == ".md":
        from cap_tracking import evidence

        verdicts = evidence.parse_dossier(text).verdicts if "```verdict" in text else []
        res = check_markdown(text, ols, where, [(v.line, v.get("term")) for v in verdicts])
        res.extend(check_evidence_paths(verdicts, path))
        return res
    if path.suffix in (".yaml", ".yml"):
        try:
            return check_record(yaml.safe_load(text), ols, where)
        except yaml.YAMLError:
            return Result()  # the schema check reports unparseable YAML
    if path.suffix == ".jsonl":
        lines = [ln for ln in text.splitlines() if ln.strip()]
        try:
            return check_record(json.loads(lines[-1]), ols, f"{where} line {len(lines)}") if lines else Result()
        except ValueError:
            return Result()
    return Result()
