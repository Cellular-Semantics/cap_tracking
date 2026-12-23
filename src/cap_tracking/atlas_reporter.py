"""Evidence from an Atlas-reporter project, for an atlas that isn't on CAP (issue #119).

The Human Reproductive System Cell Atlas has no CAP project yet, so its
work items can't use cap-degs or cap-gene-expression. What we have instead
is the Atlas-reporter project built from the atlas h5ad and its preprint
(Cellular-Semantics/Atlas-reporter). Curators were reading it by hand for
every dossier; this pulls the same files, for one work item's labels.

How a work item reaches the atlas's own labels: the population's
label_name is the proposed term name in Atlas-reporter's
reports/cl_new_term_candidates.tsv (`proposed_label`), whose `atlas_labels`
lists the atlas labels behind it (e.g. L4:Epi_EndoGlandFun_Prof). Each of
those is a (labelset, cell_label) in cas.json.

Everything is read at one pinned commit, so a dossier can cite exactly
what was read. Files are cached under .cache/atlas-reporter/{sha}/.
Read only: never writes the tracker.
"""

from __future__ import annotations

import csv
import io
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date
from pathlib import Path

from cap_tracking import records
from cap_tracking.slugify import slug

REPO = Path(__file__).resolve().parents[2]
CACHE = REPO / ".cache" / "atlas-reporter"

# Which Atlas-reporter project holds each atlas not on CAP.
SOURCES = {
    "reproductive-system": {
        "repo": "Cellular-Semantics/Atlas-reporter",
        "branch": "HCA_reproductive_atlas_v1",
        "project": "projects/HCA_reproductive_atlas_v1",
        "preprint": "inputs/2026.06.10.731198.source.xml",
    },
}

CANDIDATES = "reports/cl_new_term_candidates.tsv"
REVISIONS = "reports/cl_mapping_revisions.tsv"
PRIORITIES = "reports/research_priorities.tsv"
TRIAGE = "reports/cl_mapping_triage.md"
CAS = "cas.json"
ANNOTATIONS = "cell_type_annotations.json"
COANNOTATION = {  # name -> file; every one is keyed by celltype_HCA_fine
    "source_atlas_labels": "h5ad_obs/coannotation_HCAfine_x_author.csv",
    "organ": "h5ad_obs/coannotation_HCAfine_x_Organ.csv",
    "developmental_stage": "h5ad_obs/coannotation_HCAfine_x_Developmental_stage.csv",
}
CONCORDANCE = "notes/subatlas_concordance.csv"
SUBJECTS = "traversal_output/subjects.json"
CORPUS = "paper_corpus.json"


class Fetcher:
    """Files of one Atlas-reporter project at one commit, cached on disk."""

    def __init__(self, source: dict, sha: str | None = None, cache: Path = CACHE, opener=urllib.request.urlopen):
        self.source, self.cache, self._open = source, cache, opener
        # A full commit id is used as given; a branch or short id is looked up.
        self.sha = sha if sha and re.fullmatch(r"[0-9a-f]{40}", sha) else self._resolve(sha or source["branch"])
        self._tree: list[str] | None = None

    def _get(self, url: str, accept: str = "") -> bytes:
        req = urllib.request.Request(url, headers={"Accept": accept} if accept else {})
        with self._open(req, timeout=60) as r:
            return r.read()

    def _resolve(self, ref: str) -> str:
        url = f"https://api.github.com/repos/{self.source['repo']}/commits/{ref}"
        return self._get(url, "application/vnd.github.sha").decode().strip()

    def text(self, path: str) -> str:
        """A project file's text ('' if the project has no such file)."""
        local = self.cache / self.sha / path
        if not local.exists():
            url = (f"https://raw.githubusercontent.com/{self.source['repo']}/{self.sha}/"
                   f"{self.source['project']}/{path}")
            try:
                data = self._get(url)
            except Exception as e:  # a file the project doesn't have
                if getattr(e, "code", None) == 404:
                    return ""
                raise
            local.parent.mkdir(parents=True, exist_ok=True)
            local.write_bytes(data)
        return local.read_text(encoding="utf-8-sig")

    def tree(self) -> list[str]:
        """Every file path in the project, relative to it."""
        if self._tree is None:
            url = f"https://api.github.com/repos/{self.source['repo']}/git/trees/{self.sha}?recursive=1"
            prefix = self.source["project"] + "/"
            self._tree = [t["path"][len(prefix):] for t in json.loads(self._get(url))["tree"]
                          if t["type"] == "blob" and t["path"].startswith(prefix)]
        return self._tree


def _tsv(text: str) -> list[dict]:
    return list(csv.DictReader(io.StringIO(text.lstrip("\ufeff")), delimiter="\t")) if text else []


def _csv(text: str) -> list[dict]:
    return list(csv.DictReader(io.StringIO(text.lstrip("\ufeff")))) if text else []


def _atlas_labels(field: str) -> list[tuple[str, str]]:
    """'L4:Epi_X; L3:Endometrial y' -> [("L4", "Epi_X"), ("L3", "Endometrial y")]."""
    out = []
    for part in (field or "").split(";"):
        part = part.strip()
        if ":" in part:
            ls, name = part.split(":", 1)
            out.append((ls.strip(), name.strip()))
    return out


def preprint_paragraphs(xml: str) -> list[str]:
    """The preprint's paragraphs (body, figure legends, tables' captions) as plain text."""
    if not xml:
        return []
    root = ET.fromstring(xml)
    paras = []
    for el in root.iter():
        if el.tag.rsplit("}", 1)[-1] == "p":
            text = re.sub(r"\s+", " ", "".join(el.itertext())).strip()
            if text:
                paras.append(text)
    return paras


GENERIC = {"cell", "cells", "human", "type", "types", "epithelial", "positive", "negative"}


def keywords(label_names: list[str]) -> list[str]:
    """The proposed term's distinctive words, for finding prose about it:
    'glandular epithelial cell of endometrial functionalis' -> glandular,
    endometri, functionalis (word stems, so 'endometrium' matches too)."""
    out = []
    for name in label_names:
        for w in re.findall(r"[a-z]+", name.lower()):
            if len(w) >= 5 and w not in GENERIC:
                stem = w[:-2] if w.endswith(("al", "um")) and len(w) > 7 else w
                if stem not in out:
                    out.append(stem)
    return out


def collect(fetch: Fetcher, label_names: list[str]) -> dict:
    """Everything the project says about these tracker labels (proposed term names)."""
    wanted = {n.strip().lower() for n in label_names}
    candidates = [r for r in _tsv(fetch.text(CANDIDATES)) if r.get("proposed_label", "").strip().lower() in wanted]
    atlas_labels = list(dict.fromkeys(al for r in candidates for al in _atlas_labels(r.get("atlas_labels", ""))))
    codes = {name for _, name in atlas_labels}

    cas = json.loads(fetch.text(CAS) or "{}")
    cas_entries = [a for a in cas.get("annotations", []) if (a.get("labelset"), a.get("cell_label")) in atlas_labels]
    names = set(codes) | {a.get("cell_fullname", "") for a in cas_entries} | wanted
    names |= {s for a in cas_entries for s in a.get("synonyms") or []}
    names = {n for n in names if len(n) > 3}

    author_markers = [a for a in json.loads(fetch.text(ANNOTATIONS) or "{}").get("annotations", [])
                      if a.get("label") in codes]
    revisions = [r for r in _tsv(fetch.text(REVISIONS)) if r.get("cell_label") in codes]
    priorities = [r for r in _tsv(fetch.text(PRIORITIES))
                  if codes & {x.strip() for x in re.split(r"[;,]", r.get("atlas_labels", ""))}]
    coannotation = {k: [r for r in _csv(fetch.text(f)) if r.get("celltype_HCA_fine") in codes]
                    for k, f in COANNOTATION.items()}
    concordance = [r for r in _csv(fetch.text(CONCORDANCE)) if r.get("cell_label") in codes]
    subjects = [s for s in json.loads(fetch.text(SUBJECTS) or "[]") if s.get("cell_label") in codes]

    tree = fetch.tree()
    traversals = sorted(p for p in tree if p.startswith("traversal_output/")
                        and p.split("/")[1] in codes)
    triage = [line.strip() for line in fetch.text(TRIAGE).splitlines()
              if any(n in line for n in codes) or any(n in line.lower() for n in wanted)]

    lowered = sorted({n.lower() for n in names}, key=len, reverse=True)
    words = keywords(label_names)
    paragraphs = preprint_paragraphs(fetch.text(fetch.source["preprint"]))
    preprint = []
    for i, p in enumerate(paragraphs):
        low = p.lower()
        exact = [n for n in lowered if n in low]
        hit_words = [w for w in words if re.search(rf"\b{re.escape(w)}", low)]
        if exact or len(hit_words) >= 2:
            preprint.append({"paragraph": i + 1, "matches": exact + hit_words, "text": p})

    # The papers that annotated these same cells, by how many of them each holds.
    by_doi: dict[str, int] = defaultdict(int)
    for r in coannotation["source_atlas_labels"]:
        by_doi[r.get("source_doi", "")] += int(r.get("n_cells") or 0)
    in_corpus = {p.get("doi") for p in json.loads(fetch.text(CORPUS) or "[]")}
    papers = []
    for field, n in sorted(by_doi.items(), key=lambda kv: -kv[1]):
        # The column can carry a note after the DOI: "10.1038/x (HECA/Marečková 2024, tentative)".
        doi = field.split(" (", 1)[0].strip() if field.startswith("10.") else ""
        note = field[len(doi):].strip(" ()") if doi else field
        s = doi.replace("/", "_")
        papers.append({"doi": doi, "note": note, "cells": n, "in_corpus": bool(doi) and doi in in_corpus,
                       "indexed": bool(doi) and f"local_index/papers/{s}/manifest.json" in tree,
                       "supplement_files": sum(1 for p in tree if doi and p.startswith(f"supplements/papers/{s}/")
                                               and not p.endswith("manifest.json"))})

    return {"candidates": candidates, "atlas_labels": [f"{ls}:{n}" for ls, n in atlas_labels],
            "cas": cas_entries, "author_markers": author_markers, "revisions": revisions,
            "priorities": priorities, "coannotation": coannotation, "concordance": concordance,
            "traversal_subjects": subjects, "traversal_files": traversals, "triage_lines": triage,
            "preprint_matches": preprint, "preprint_searched_for": lowered, "papers": papers}


# ---- the digest a person (or Claude) reads -----------------------------------

def render_digest(work_item_id: str, label_names: list[str], fetch: Fetcher, found: dict, today: str) -> str:
    src = fetch.source
    lines = [f"# Atlas-reporter evidence for {work_item_id}", "",
             f"{src['repo']}, branch `{src['branch']}`, commit `{fetch.sha[:7]}` "
             f"(`{fetch.sha}`), folder `{src['project']}`. Pulled {today}. "
             "Read only; nothing here is checked against the papers.", "",
             f"Tracker label(s): {', '.join(label_names)}", ""]
    if not found["candidates"]:
        lines += ["**No row in `reports/cl_new_term_candidates.tsv` for these labels**, so no atlas labels "
                  "could be found. Check the label name against that file by hand.", ""]
        return "\n".join(lines)

    lines += ["## Atlas labels", "", "| Labelset:label | Full name | Cells | CL in CAS | Match |", "|---|---|---|---|---|"]
    for a in found["cas"]:
        lines.append(f"| {a['labelset']}:{a['cell_label']} | {a.get('cell_fullname', '')} | {a.get('n_cells', '')} | "
                     f"{a.get('cell_ontology_term_id', '')} {a.get('cell_ontology_term', '')} | "
                     f"{a.get('cell_ontology_match_type', '')} |")
    lines.append("")

    lines += ["## Candidate row (`reports/cl_new_term_candidates.tsv`)", ""]
    for r in found["candidates"]:
        for k in ("proposed_label", "suggested_genus_parent", "priority", "n_cells", "marker_gene_evidence",
                  "rationale", "notes", "location_evidence", "location_note", "ntr_status", "ntr_issue_url"):
            if r.get(k):
                lines.append(f"- **{k}**: {r[k]}")
        lines.append("")

    lines += ["## Author markers (Supplementary Table 2B, `cell_type_annotations.json`)", "",
              "| Label | Positive | Negative | Source CL |", "|---|---|---|---|"]
    for a in found["author_markers"]:
        lines.append(f"| {a['label']} | {', '.join(a.get('markers_positive') or [])} | "
                     f"{', '.join(a.get('markers_negative') or [])} | {a.get('cl_term_id', '')} "
                     f"{a.get('cl_term_label', '')} ({a.get('cl_match_type', '')}) |")
    lines.append("")

    lines += ["## What the source atlases called the same cells (`h5ad_obs/coannotation_HCAfine_x_author.csv`, "
              "top 5 per label and study)", "", "| Label | Study | Their label | Cells | Of the study's cells in this label |",
              "|---|---|---|---|---|"]
    rows = found["coannotation"]["source_atlas_labels"]
    grouped: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        grouped[(r["celltype_HCA_fine"], r["source_study"])].append(r)
    for (lab, study), rs in grouped.items():
        total = sum(int(r.get("n_cells") or 0) for r in rs)
        for r in sorted(rs, key=lambda r: -int(r.get("n_cells") or 0))[:5]:
            n = int(r.get("n_cells") or 0)
            lines.append(f"| {lab} | {study} | {r.get('author_label', '')} | {n:,} | "
                         f"{n:,}/{total:,} ({round(100 * n / total) if total else 0}%) |")
    lines.append("")

    for key, title in (("organ", "Organ"), ("developmental_stage", "Developmental stage")):
        lines += [f"## {title}", ""]
        per: dict[str, list[str]] = defaultdict(list)
        for r in found["coannotation"][key]:
            per[r["celltype_HCA_fine"]].append(f"{r[list(r)[1]]} {int(r.get('n_cells') or 0):,}")
        lines += [f"- {lab}: {', '.join(v)}" for lab, v in per.items()] + [""]

    lines += ["## Subatlas concordance (`notes/subatlas_concordance.csv`, purity >= 0.5)", ""]
    good = [r for r in found["concordance"] if float(r.get("purity") or 0) >= 0.5]
    lines += [f"- {r['cell_label']}: {r['source']} {r['source_label']} (purity {r['purity']}, "
              f"coverage {r['coverage']})" for r in good] or ["- none at purity >= 0.5"]
    lines.append("")

    for key, title in (("revisions", "Mapping revisions (`reports/cl_mapping_revisions.tsv`)"),
                       ("priorities", "Research priorities (`reports/research_priorities.tsv`)")):
        lines += [f"## {title}", ""]
        for r in found[key]:
            lines.append("- " + "; ".join(f"**{k}**: {v}" for k, v in r.items() if v and k not in ("comms_status",)))
        if not found[key]:
            lines.append("- none")
        lines.append("")

    lines += ["## Triage notes (`reports/cl_mapping_triage.md`)", ""]
    lines += [f"- {t}" for t in found["triage_lines"]] or ["- no line mentions these labels"]
    lines += ["", "## Literature traversal (`traversal_output/`)", ""]
    lines += [f"- `{p}`" for p in found["traversal_files"]] or ["- none for these labels"]

    lines += ["", f"## Preprint paragraphs ({len(found['preprint_matches'])}: a label, full name or synonym, "
              f"or two of: {', '.join(keywords(label_names))})", ""]
    for m in found["preprint_matches"]:
        lines.append(f"- ¶{m['paragraph']} [{', '.join(m['matches'])}]: {m['text']}")
    if not found["preprint_matches"]:
        lines.append("- none; the preprint names cell types in prose, so also search "
                     "`preprint.txt` (next to this digest) for the cell type's words")
    lines += ["", "## Source papers that annotated these cells", "",
              "| DOI | Note | Cells | In corpus | Indexed | Supplement files |", "|---|---|---|---|---|---|"]
    lines += [f"| {p['doi'] or '?'} | {p['note']} | {p['cells']:,} | {'yes' if p['in_corpus'] else 'no'} | "
              f"{'yes' if p['indexed'] else 'no'} | {p['supplement_files']} |" for p in found["papers"]]
    lines.append("")
    return "\n".join(lines)


def out_dir(atlas_id: str, work_item_id: str, sha: str, reports_dir: Path = Path("reports")) -> Path:
    atlas_name = records.ATLAS_SHORT_NAMES.get(atlas_id, atlas_id)
    return reports_dir / slug(atlas_name) / "raw" / work_item_id / f"atlas_reporter_{sha[:7]}"


def run(work_item_id: str, data_dir: Path = records.DATA, reports_dir: Path = Path("reports"),
        fetch: Fetcher | None = None, today: str | None = None, commit: str | None = None) -> Path:
    """Pull the evidence for one work item; returns the digest's path."""
    item = records.load_all("work_item", data_dir).get(work_item_id)
    if not item:
        raise SystemExit(f"No work item {work_item_id!r}.")
    pop = records.load_all("population", data_dir)[item["population_id"]]
    source = SOURCES.get(pop["atlas_id"])
    if not source:
        raise SystemExit(f"{work_item_id}: atlas {pop['atlas_id']!r} has no Atlas-reporter project "
                         f"(known: {', '.join(SOURCES)}).")
    fetch = fetch or Fetcher(source, sha=commit)
    names = list(dict.fromkeys(lb["label_name"] for lb in pop["labels"]))
    found = collect(fetch, names)
    today = today or date.today().isoformat()
    out = out_dir(pop["atlas_id"], work_item_id, fetch.sha, reports_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "extracts.json").write_text(json.dumps({"work_item_id": work_item_id, "repo": source["repo"],
                                                   "branch": source["branch"], "commit": fetch.sha,
                                                   "pulled_on": today, **found}, indent=1))
    paragraphs = preprint_paragraphs(fetch.text(fetch.source["preprint"]))
    (out / "preprint.txt").write_text("".join(f"¶{i + 1} {p}\n\n" for i, p in enumerate(paragraphs)))
    digest = out / "digest.md"
    digest.write_text(render_digest(work_item_id, names, fetch, found, today))
    return digest
