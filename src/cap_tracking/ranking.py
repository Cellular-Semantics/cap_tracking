"""How the to-do list is ranked: quickest wins first, focus areas first
within each tier. Agreed with the curators on 2026-12-07.

1. Tier, by how easy the fix is:
   A. CAP edits (route cap_comment);
   B. requests to CL (route github_issue: new terms, CL changes).
   Blocked, skipped and awaiting-release work items, and work items in
   organoid atlases, are not ranked.
2. Within a tier, in order:
   - a curator's own priority (a set_priority decision): high, then
     none or med, then low;
   - focus areas (data/focus_areas/): an atlas in focus, or a current or
     proposed CL term that is a focus term or sits under one (is_a);
   - quickest first: an exact term already proposed, then fewest CAP
     labels to edit;
   - oldest first.

Cell counts and community feedback play no part, by choice.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from cap_tracking import records

DATA = Path("data")

TIER_BY_ROUTE = {"cap_comment": "A", "github_issue": "B"}
TIER_NAME = {"A": "CAP edit", "B": "CL request"}
PRIORITY_RANK = {"high": 0, "med": 1, "": 1, "low": 2}


@dataclass
class Focus:
    atlases: dict[str, str] = field(default_factory=dict)   # atlas_id -> focus_id
    terms: dict[str, str] = field(default_factory=dict)     # CL id -> focus name (its term)

    @classmethod
    def load(cls, data_dir: Path = DATA) -> "Focus":
        f = cls()
        for fid, area in records.load_all("focus_area", data_dir).items():
            if area.get("atlas_id"):
                f.atlases[area["atlas_id"]] = fid
            elif area.get("cl_id"):
                f.terms[area["cl_id"]] = area.get("cl_term") or fid
        return f


@dataclass
class Rank:
    ranked: bool
    key: tuple
    reason: str


def organoid_atlases(data_dir: Path = DATA) -> set[str]:
    return {aid for aid, a in records.load_all("atlas", data_dir).items() if a.get("organoid")}


def focus_matches(row: dict, focus: Focus, ancestors: dict[str, set[str] | None]) -> list[str]:
    """The focus areas this work item is in, by name."""
    hits = []
    if row.get("atlas_id") in focus.atlases:
        hits.append(row.get("atlas") or row["atlas_id"])
    for term in (row.get("current_cl_id"), row.get("proposed_cl_id")):
        if not term:
            continue
        lineage = {term} | (ancestors.get(term) or set())
        hits += [name for cl_id, name in focus.terms.items() if cl_id in lineage]
    return list(dict.fromkeys(hits))


def rank(row: dict, focus: Focus, ancestors: dict[str, set[str] | None], organoids: set[str]) -> Rank:
    """Where one work item (a findings_store row) sits, and why, in words."""
    route = row.get("action_route", "")
    if row.get("atlas_id") in organoids:
        return Rank(False, (9,), "not ranked: organoid atlas")
    tier = TIER_BY_ROUTE.get(route)
    if tier is None:
        return Rank(False, (9,), f"not ranked: route {route or 'unset'}")
    prio = row.get("priority", "")
    focused = focus_matches(row, focus, ancestors)
    ready = bool(row.get("proposed_cl_id"))
    n_labels = int(row.get("n_labels") or 0)
    key = (tier, PRIORITY_RANK.get(prio, 1), 0 if focused else 1, 0 if ready else 1, n_labels,
           row.get("created", ""), row["row_id"])
    parts = [f"{tier} · {TIER_NAME[tier]}"]
    if prio in ("high", "low"):
        parts.append(f"curator priority: {prio}")
    if focused:
        parts.append("focus: " + ", ".join(focused))
    parts.append("term ready" if ready else "needs a mapping check" if tier == "A" else "term to be defined")
    parts.append(f"{n_labels} label{'s' if n_labels != 1 else ''}")
    return Rank(True, key, " · ".join(parts))


def terms_to_look_up(rows: list[dict]) -> list[str]:
    return sorted({t for r in rows for t in (r.get("current_cl_id"), r.get("proposed_cl_id")) if t})
