"""The tracker records: data/atlases/, data/populations/, data/work_items/,
data/focus_areas/, and the coverage sweep's data/coverage/ and data/coverage_snapshots/.

One YAML file per record, named after its id, validated against
population.yaml / work_item.yaml before it is written. Slots are written in
the order the schema lists them. Nothing here decides anything; it only
reads, checks and writes (see docs/tracking_spec.md section 7).
"""

from __future__ import annotations

import re
from functools import cache
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
SCHEMAS = Path(__file__).parent / "schemas"
DATA = Path("data")

# atlas_id -> the short name rows, the dashboard and reports/<slug>/ folders
# use (kept from the old tracker so existing drafts and dossiers are found).
ATLAS_SHORT_NAMES = {
    "retina": "Retina",
    "optic-nerve": "Optic nerve",
    "ocular-surface": "Ocular surface",
    "trabecular-meshwork": "Trabecular meshwork",
    "rpe-choroid": "RPE & choroid",
    "gut": "Gut",
    "kidney": "Kidney",
    "liver": "Human liver cell atlas",
    "heoca-lung-organoid": "HEOCA lung organoid",
    "hlca-core": "HLCA core",
    "reproductive-system": "Human Reproductive System Cell Atlas",
    "breast": "Breast",
    "adipose": "Adipose",
    "pbmc": "PBMC",
    "neural-organoids": "Neural organoids",
}

# CAP's own label field -> PopulationLabel slot: what `accept` and `sync-cap` take from CAP.
CAP_FIELDS = {
    "ontology_term_id": "current_cl_id",
    "ontology_term": "current_cl_term",
    "marker_genes": "evidence_markers",
    "canonical_marker_genes": "canonical_markers",
    "count": "cells",
    "rationale": "author_rationale",
    "synonyms": "author_synonyms",
    "ontology_assessment": "ontology_assessment",
}
# CAP writes this literal where an author left a field blank; it is no value.
PLACEHOLDER = "unknown"

# kind -> (folder under data/, schema file, class, id slot)
KINDS = {
    "atlas": ("atlases", "population.yaml", "Atlas", "atlas_id"),
    "population": ("populations", "population.yaml", "Population", "population_id"),
    "work_item": ("work_items", "work_item.yaml", "WorkItem", "work_item_id"),
    "focus_area": ("focus_areas", "population.yaml", "FocusArea", "focus_id"),
    "coverage": ("coverage", "coverage.yaml", "AtlasCoverage", "atlas_id"),
    "coverage_snapshot": ("coverage_snapshots", "coverage.yaml", "CoverageSnapshot", "snapshot_id"),
}


def folder(kind: str, data_dir: Path = DATA) -> Path:
    return data_dir / KINDS[kind][0]


def path_for(kind: str, record_id: str, data_dir: Path = DATA) -> Path:
    return folder(kind, data_dir) / f"{record_id}.yaml"


def kind_of(path: Path) -> str | None:
    """Which kind of record a path holds, by its folder (data/<folder>/<id>.yaml)."""
    if path.suffix != ".yaml" or len(path.parts) < 2 or path.parts[-3:-2] != ("data",):
        return None
    return next((k for k, (f, *_) in KINDS.items() if path.parent.name == f), None)


@cache
def _validator(schema: str):
    from linkml.validator import Validator
    from linkml.validator.plugins import JsonschemaValidationPlugin

    return Validator(str(SCHEMAS / schema), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


@cache
def _slot_order(schema: str, cls: str) -> list[str]:
    from linkml_runtime.utils.schemaview import SchemaView

    return list(SchemaView(str(SCHEMAS / schema)).class_slots(cls))


def validate(kind: str, data) -> list[str]:
    _, schema, cls, _ = KINDS[kind]
    if not isinstance(data, dict):
        return ["should be a YAML mapping of key: value"]
    return [r.message for r in _validator(schema).validate(data, cls).results]


def check_file(path: Path, kind: str) -> list[str]:
    """Schema problems in one record file, plus a file name that doesn't match its id."""
    try:
        data = yaml.safe_load(path.read_text())
    except yaml.YAMLError as e:
        return [f"not valid YAML: {e}"]
    problems = validate(kind, data)
    id_slot = KINDS[kind][3]
    if isinstance(data, dict) and data.get(id_slot) and data[id_slot] != path.stem:
        problems.append(f"file is named {path.stem!r} but its {id_slot} is {data[id_slot]!r}")
    return problems


def _ordered(kind: str, data: dict) -> dict:
    order = _slot_order(KINDS[kind][1], KINDS[kind][2])
    return {k: data[k] for k in sorted(data, key=lambda k: order.index(k) if k in order else len(order))}


def render(kind: str, data: dict) -> str:
    return yaml.safe_dump(_ordered(kind, data), sort_keys=False, allow_unicode=True, width=100)


def write(kind: str, data: dict, data_dir: Path = DATA, overwrite: bool = False) -> Path:
    """Validate, then write one record. Refuses to overwrite unless asked."""
    problems = validate(kind, data)
    if problems:
        raise ValueError(f"{kind} {data.get(KINDS[kind][3])!r} is not valid: " + "; ".join(problems))
    path = path_for(kind, data[KINDS[kind][3]], data_dir)
    if path.exists() and not overwrite:
        raise FileExistsError(f"{path} already exists")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(kind, data))
    return path


def load_all(kind: str, data_dir: Path = DATA) -> dict[str, dict]:
    return {p.stem: yaml.safe_load(p.read_text()) for p in sorted(folder(kind, data_dir).glob("*.yaml"))}


def used_numbers(data_dir: Path = DATA, decisions_path: Path | None = None) -> set[int]:
    """Every row number already taken, by a work item, a population or any
    decision (retired rows included), so none is reused."""
    from cap_tracking import decisions

    ids = [p.stem for p in folder("work_item", data_dir).glob("*.yaml")]
    ids += [p.stem.removeprefix("pop-") for p in folder("population", data_dir).glob("*.yaml")]
    ids += [d.row_id for d in decisions.read_all(decisions_path or data_dir / "decisions.jsonl")]
    return {int(m.group(1)) for i in ids if (m := re.match(r"(\d{3})", i or ""))}


def tracked_labels(data_dir: Path = DATA) -> list[dict]:
    """Each work item with its population's label names, shaped like a
    tracker row ({"row_id", "label"}) so triage can say what's tracked."""
    pops = load_all("population", data_dir)
    out = []
    for wid, item in load_all("work_item", data_dir).items():
        labels = pops.get(item.get("population_id"), {}).get("labels", [])
        out.append({"row_id": wid, "label": " / ".join(dict.fromkeys(lb["label_name"] for lb in labels))})
    return out


def update(kind: str, record_id: str, data_dir: Path = DATA, /, **fields) -> list[str]:
    """Change cached facts on one record (what a sync or a filing writes),
    validated before anything is written. A dict value (an output record
    such as new_term_request) is merged into the existing one, not replaced.
    Returns problems; writes nothing if there are any."""
    path = path_for(kind, record_id, data_dir)
    if not path.exists():
        return [f"no {kind} {record_id!r}"]
    data = yaml.safe_load(path.read_text())
    for key, value in fields.items():
        if isinstance(value, dict) and isinstance(data.get(key), dict):
            data[key] = {**data[key], **value}
        else:
            data[key] = value
    problems = validate(kind, data)
    if problems:
        return problems
    path.write_text(render(kind, data))
    return []
