"""The weekly CL scan's review list: changes in CL that a person should look at.

The CL scan (`cl-scan.yml`, Mondays) checks every CL id in the repo against
OLS4, and prints warnings nobody has to act on. This module turns the ones
that matter into a short list, and keeps it in one GitHub issue
(`cl-review --issue`), until a person has reviewed each change:

- **proposal**: a live work item's current proposal has a CL id that is
  obsolete, isn't a CL term, is stored under an old name, or names more
  than one id. Cleared only by fixing it (`accept-proposal`,
  `reject-proposal`), never by a review.
- **released**: a term we were waiting for is now in a CL release: what
  an awaiting_release work item waits for (`set-route --waiting-for`), a
  blocked one's proposal, or a new-term request's `new_cl_id`.
- **obsolete**: CAP maps a label to an obsolete CL term, or to an id that
  isn't one.
- **renamed**: the name CAP shows for a term isn't CL's name for it.
  Sometimes CL only reworded it; sometimes CL narrowed its meaning
  (CL:1000347 "colonocyte" became "crypt top colonocyte"); sometimes CAP
  holds a name that belongs to another id. Only a person can tell which.
- **waiting**: a term we use is only in CL's development version. Listed,
  never reviewed: it becomes **released** when it is.

A review is a decision (`review_cl_change`) whose row_id is the CL id and
whose reviewed_cl_term is the term's OLS4 name when reviewed: if CL renames
the term again, it comes back. Only current records count, so a decision
that a later one replaced never shows up here.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from cap_tracking import decisions, findings_store, records, verify

DATA = records.DATA
CL_ID = re.compile(r"\bCL:\d{7}\b")
KEYS_MARK = "cl-scan-keys:"
# The "name" of an id that isn't a CL term, so a review of it has something to record.
NOT_IN_CL = "(not in CL)"

# Order of the issue's sections; "waiting" is shown but never needs review.
KINDS = ("proposal", "released", "obsolete", "renamed", "waiting")
HEADINGS = {
    "proposal": "Fix: our own proposals",
    "released": "Released: a term we were waiting for is now in CL",
    "obsolete": "CAP uses an obsolete or unknown CL id",
    "renamed": "CAP shows a different name from CL's: check the label still fits",
    "waiting": "Waiting on a CL release: no action until released",
}
HOW = {
    "proposal": "Fix with `just accept-proposal <item> <CL id> --who <name> --reason \"...\"` "
                "(or `reject-proposal`); a review doesn't clear these.",
    "released": "Set the work item's route back (`just set-route`) and remap CAP to the new term; then review it.",
    "obsolete": "Fix the CAP mapping (a work item if it needs one); then review it.",
    "renamed": "Either CL renamed the term (sometimes narrowing its meaning) or CAP holds a name that isn't "
               "this id's. If the label still fits, review it as `keep`; if not, open a work item and review "
               "it as `follow_up`.",
    "waiting": "",
}


@dataclass
class Change:
    kind: str
    cl_id: str
    label: str            # the term's name now: OLS4's, or the development version's if unreleased
    note: str = ""        # what's wrong, for proposals and obsolete ids
    written: set[str] = field(default_factory=set)  # the name(s) the tracker or CAP holds
    uses: set[str] = field(default_factory=set)     # work item ids, or "atlas: label" for coverage cell sets

    @property
    def key(self) -> str:
        return f"{self.kind}|{self.cl_id}|{self.label}"

    @property
    def needs_review(self) -> bool:
        return self.kind != "waiting"


def _names(written: str, label: str) -> bool:
    return verify._names(written, label)


def _add(found: dict, kind: str, cl_id: str, label: str, use: str, written: str = "", note: str = "") -> None:
    c = found.setdefault((kind, cl_id, label), Change(kind, cl_id, label, note))
    c.uses.add(use)
    if written:
        c.written.add(written)


def _proposal(found: dict, ols: verify.Ols, row: dict) -> None:
    """The current proposal of one live work item."""
    ids = CL_ID.findall(row.get("proposed_cl_id") or "")
    written = (row.get("proposed_cl_term") or "").strip()
    rid = row["row_id"]
    for cl_id in ids:
        t = ols.term(cl_id)
        if not t.exists:
            _add(found, "proposal", cl_id, NOT_IN_CL, rid, written, "not a CL term, in OLS4 or in CL's development version")
        elif t.unreleased:
            _add(found, "waiting", cl_id, t.label, rid, written)
        elif t.obsolete:
            _add(found, "proposal", cl_id, t.label, rid, written,
                 "obsolete" + (f"; replaced by {t.replaced_by}" if t.replaced_by else ""))
        elif len(ids) > 1:
            _add(found, "proposal", cl_id, t.label, rid, written, f"one of {len(ids)} ids in one proposal: pick one")
        elif written and not _names(written, t.label):
            _add(found, "proposal", cl_id, t.label, rid, written, "stored under an old name")
        elif row.get("action_route") in ("blocked", "awaiting_release"):
            _add(found, "released", cl_id, t.label, rid, written)


def _awaited(found: dict, ols: verify.Ols, row: dict) -> None:
    """The CL ids an awaiting_release work item waits for: listed as waiting
    until they are in a CL release, then as released."""
    for cl_id in CL_ID.findall(row.get("waiting_for") or ""):
        t = ols.term(cl_id)
        if t.exists:
            _add(found, "waiting" if t.unreleased else "released", cl_id, t.label, row["row_id"])


def _cap_copy(found: dict, ols: verify.Ols, cl_id: str, written: str, use: str) -> None:
    """A CL id CAP shows for one of its labels."""
    t = ols.term(cl_id)
    if not t.exists:
        _add(found, "obsolete", cl_id, NOT_IN_CL, use, written, "not a CL term")
    elif t.unreleased:
        _add(found, "waiting", cl_id, t.label, use, written)
    elif t.obsolete:
        _add(found, "obsolete", cl_id, t.label, use, written,
             "obsolete" + (f"; replaced by {t.replaced_by}" if t.replaced_by else ""))
    elif written and not _names(written, t.label):
        _add(found, "renamed", cl_id, t.label, use, written)


def collect(ols: verify.Ols, data_dir: Path = DATA, decisions_path: Path | None = None) -> list[Change]:
    """Every change in CL that touches a current record."""
    found: dict = {}
    rows = findings_store.all_rows(data_dir, decisions_path)
    items = records.load_all("work_item", data_dir)
    items_of_pop: dict[str, list[str]] = {}
    for wid, item in items.items():
        items_of_pop.setdefault((item or {}).get("population_id", ""), []).append(wid)

    for row in rows:
        _proposal(found, ols, row)
        if row.get("action_route") == "awaiting_release":
            _awaited(found, ols, row)
    for wid, item in items.items():
        new_id = ((item or {}).get("new_term_request") or {}).get("new_cl_id")
        if new_id:
            t = ols.term(new_id)
            if t.exists:
                _add(found, "waiting" if t.unreleased else "released", new_id, t.label, wid)
    for pid, pop in records.load_all("population", data_dir).items():
        users = items_of_pop.get(pid) or [pid]
        for lab in (pop or {}).get("labels", []):
            if lab.get("current_cl_id"):
                for use in users:
                    _cap_copy(found, ols, lab["current_cl_id"], lab.get("current_cl_term", ""), use)
    for atlas, cov in records.load_all("coverage", data_dir).items():
        for cs in (cov or {}).get("cell_sets", []):
            if cs.get("cap_cl_id"):
                _cap_copy(found, ols, cs["cap_cl_id"], cs.get("cap_cl_term", ""), f"{atlas}: {cs.get('label', '?')}")

    def order(c: Change):
        has_items = any(not ":" in u for u in c.uses)
        return KINDS.index(c.kind), not has_items, -len(c.uses), c.cl_id
    return sorted(found.values(), key=order)


def reviews(log: list[decisions.Decision]) -> dict[tuple[str, str], decisions.Decision]:
    """(CL id, name reviewed) -> the latest review of it."""
    return {(d.row_id, d.get("reviewed_cl_term")): d for d in log if d.action == "review_cl_change"}


def to_review(changes: list[Change], done: dict) -> list[Change]:
    """Changes still needing a person: proposals until fixed, the rest until reviewed."""
    return [c for c in changes if c.needs_review and (c.kind == "proposal" or (c.cl_id, c.label) not in done)]


def _uses(c: Change, limit: int = 6) -> str:
    items = sorted(u for u in c.uses if ":" not in u)
    cells = sorted(u for u in c.uses if ":" in u)
    parts = [f"`{u}`" for u in items[:limit]]
    if len(items) > limit:
        parts.append(f"{len(items) - limit} more work items")
    if cells:
        parts.append(f"{len(cells)} coverage cell set{'s' if len(cells) > 1 else ''}"
                     + (f" ({cells[0]})" if len(cells) == 1 else ""))
    return ", ".join(parts)


def line(c: Change) -> str:
    """One change, as a Markdown list item."""
    name = f" *{c.label}*" if c.label else ""
    shown = "; ".join(sorted(f'"{w}"' for w in c.written if not c.label or not _names(w, c.label)))
    if c.kind == "renamed":
        what = f"now{name}" + (f" (shown as {shown})" if shown else "")
    elif c.kind in ("proposal", "obsolete"):
        what = f"{name.strip()} — {c.note}" + (f" (stored as {shown})" if shown else "")
    else:
        what = name.strip()
    return f"- **{c.cl_id}** {what}. Used by {_uses(c)}"


def issue(changes: list[Change], done: dict, today: str | None = None, run_url: str = "") -> tuple[str, str, int]:
    """(title, Markdown body, how many to review) for the weekly issue."""
    today = today or date.today().isoformat()
    todo = to_review(changes, done)
    waiting = [c for c in changes if c.kind == "waiting"]
    out = [f"*Kept up to date by the weekly `cl-scan` workflow; last run {today}. "
           "Review a change with `just cl-review <CL id> --who <name> --outcome keep|fixed|follow_up "
           "--reason \"...\"`. Ticking or editing here records nothing. When nothing is left, "
           "the issue closes itself.*", ""]
    for kind in KINDS[:-1]:
        group = [c for c in todo if c.kind == kind]
        if not group:
            continue
        out += [f"### {HEADINGS[kind]} ({len(group)})", "", HOW[kind], ""]
        main = [c for c in group if any(":" not in u for u in c.uses)]
        rest = [c for c in group if c not in main]
        out += [line(c) for c in main]
        if rest:
            out += ["", f"<details><summary>{len(rest)} more, only in the coverage sweep</summary>", ""]
            out += [line(c) for c in rest] + ["", "</details>"]
        out.append("")
    if waiting:
        out += [f"<details><summary>{HEADINGS['waiting']} ({len(waiting)})</summary>", ""]
        out += [line(c) for c in waiting]
        out += ["", "When one of these is in a CL release, it moves up to **Released**.", "</details>", ""]
    if not todo:
        out += ["Nothing to review.", ""]
    if run_url:
        out += [f"Full scan: {run_url}", ""]
    out.append(f"<!-- {KEYS_MARK} {' '.join(c.key.replace(' ', '_') for c in todo)} -->")
    title = f"CL scan: {len(todo)} to review" if todo else "CL scan: nothing to review"
    return title, "\n".join(out) + "\n", len(todo)


def new_since(previous_body: str, changes: list[Change], done: dict) -> list[Change]:
    """Changes to review that last week's issue didn't list."""
    m = re.search(rf"<!-- {KEYS_MARK} (.*?) -->", previous_body or "")
    before = set(m[1].split()) if m else set()
    return [c for c in to_review(changes, done) if c.key.replace(" ", "_") not in before]


def comment(new: list[Change]) -> str:
    """A short comment naming what's new this week (watchers get notified); empty if nothing is."""
    if not new:
        return ""
    return "\n".join([f"**New this week ({len(new)}):**", "", *[line(c) for c in new]]) + "\n"
