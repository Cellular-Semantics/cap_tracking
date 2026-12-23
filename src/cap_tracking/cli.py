"""cap_tracking CLI entrypoint: `python -m cap_tracking <command> ...`"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import yaml

from cap_tracking import (
    accept,
    atlas_reporter,
    cap_note,
    cap_sync,
    checks,
    cl_review,
    coverage,
    decisions,
    evidence,
    findings_store,
    generate,
    records,
    gh_sync,
    ntr_preview,
    ntr_render,
    schema,
    triage,
    update_branch,
    verify,
)
from cap_tracking.generated import vocab
from cap_tracking.schema import CAP_ROUTES, GITHUB_ROUTES
from cap_tracking.status import StatusReport, build_status_report, format_report


def _row(row_id: str) -> dict | None:
    """One tracker row (old finding or work item), or None with an error printed."""
    if row_id not in findings_store.known_ids():
        print(f"ERROR: no finding or work item {row_id!r} under data/.", file=sys.stderr)
        return None
    return findings_store.get_row(row_id)


def _needs_route(row: dict, routes: set[str]) -> bool:
    if row["action_route"] in routes:
        return True
    print(f"ERROR: {row['row_id']} has route {row['action_route']!r}, not one of {sorted(routes)}.", file=sys.stderr)
    return False


def _who(args: argparse.Namespace) -> str | None:
    who = (args.who or "").strip()
    if not who:
        print("ERROR: --who is required: every change is recorded as a decision, with who made it.", file=sys.stderr)
        return None
    if "://" in who or who.startswith("www."):
        # e.g. a PR link given where the name used to go (an older argument order)
        print(f"ERROR: --who {who!r} looks like a link, not a name.", file=sys.stderr)
        return None
    return who


def cmd_gen_ntr(args: argparse.Namespace) -> int:
    row = _row(args.row_id)
    if row is None or not _needs_route(row, GITHUB_ROUTES):
        return 1
    try:
        out_path = ntr_render.write_ntr_draft(row, force=args.force)
    except FileExistsError as e:
        print(f"ERROR: a draft already exists: {e}. Work on it as it is; to start again from a "
              f"blank stub (losing its text), pass --force.", file=sys.stderr)
        return 1
    print(f"NTR draft written: {out_path}")
    print(f"Next: just preview-ntr {out_path}")
    return 0


def cmd_preview_ntr(args: argparse.Namespace) -> int:
    return ntr_preview.preview(args.ntr_file)


def cmd_mark_ntr_filed(args: argparse.Namespace) -> int:
    issue_url = args.issue_url.strip()
    if not ntr_preview.ISSUE_URL_RE.match(issue_url):
        print(
            f"ERROR: {issue_url!r} is not a CL issue URL "
            "(https://github.com/obophenotype/cell-ontology/issues/N).",
            file=sys.stderr,
        )
        return 1
    pr_url = (args.pr_url or "").strip()
    if pr_url and not ntr_preview.PR_URL_RE.match(pr_url):
        print(
            f"ERROR: {pr_url!r} is not a CL PR URL "
            "(https://github.com/obophenotype/cell-ontology/pull/N).",
            file=sys.stderr,
        )
        return 1
    who = _who(args)
    row = _row(args.row_id)
    if who is None or row is None or not _needs_route(row, GITHUB_ROUTES):
        return 1
    problems = findings_store.append_decision({
        "row_id": args.row_id, "date": date.today().isoformat(), "who": who,
        "action": "file_ntr", "issue_url": issue_url,
        "reason": f"Filed to GitHub: {issue_url}" + (f"; PR {pr_url}" if pr_url else ""),
    })
    if problems:
        print(f"ERROR: decision not recorded: {problems}", file=sys.stderr)
        return 1
    if args.row_id in findings_store.work_item_ids():
        output = {"issue_url": issue_url, **({"closing_pr": pr_url} if pr_url else {})}
        problems = records.update("work_item", args.row_id, new_term_request=output)
        if problems:
            print(f"WARNING: work item not updated: {problems}", file=sys.stderr)
    print(f"Decision recorded: {args.row_id} file_ntr by {who}")
    return 0


def cmd_add_new_term(args: argparse.Namespace) -> int:
    """A new_term work item on an existing work item's population, for when a
    label already tracked as a mapping fix turns out to need a new CL term
    (accept refuses a label that is already tracked). The new item takes the
    id <work item>-new-term and is recorded as an add_finding decision."""
    who = _who(args)
    reason = (args.reason or "").strip()
    if who is None:
        return 1
    if not reason:
        print("ERROR: --reason is required: say which term is needed and where the evidence is.", file=sys.stderr)
        return 1
    if args.work_item_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.work_item_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    suffix = (args.suffix or "new-term").strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", suffix):
        print(f"ERROR: --suffix {suffix!r} must be lowercase words joined by hyphens, e.g. basal-term.",
              file=sys.stderr)
        return 1
    new_id = f"{args.work_item_id}-{suffix}"
    if new_id in findings_store.work_item_ids():
        print(f"ERROR: {new_id} already exists.", file=sys.stderr)
        return 1
    # An id with decisions but no work item was retired (or replaced). Reusing
    # it would attach that history, the retire included, to the new item.
    if decisions.for_row(new_id, findings_store.DATA / "decisions.jsonl"):
        print(f"ERROR: {new_id} was used before (it has decisions in the log, e.g. a retired item). "
              f"Choose another id with --suffix, e.g. --suffix basal-term.", file=sys.stderr)
        return 1
    base = yaml.safe_load(records.path_for("work_item", args.work_item_id).read_text())
    if base.get("kind") == "new_term":
        print(f"ERROR: {args.work_item_id} is already a new_term work item.", file=sys.stderr)
        return 1
    assign_to = (args.assign or "").strip()
    if assign_to and assign_to not in vocab.ASSIGNABLE:
        print(f"ERROR: nothing written: {assign_to!r} can't be assigned work items "
              f"(assignable: {', '.join(vocab.ASSIGNABLE)})", file=sys.stderr)
        return 1
    today = date.today().isoformat()
    item = {
        "work_item_id": new_id, "population_id": base["population_id"], "kind": "new_term",
        "found_by": "by_hand", "found_note": reason, "problem": ["new-term-needed"],
        "source_tags": [], "created": today,
    }
    decision = {"row_id": new_id, "date": today, "who": who, "action": "add_finding", "reason": reason}
    # Check both before writing either, so a failure never leaves a work item
    # with no decision behind it.
    problems = records.validate("work_item", item) + decisions.validate(decision)
    if problems:
        print(f"ERROR: nothing written: {'; '.join(problems)}", file=sys.stderr)
        return 1
    try:
        records.write("work_item", item)
    except (ValueError, FileExistsError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    problems = findings_store.append_decision(decision)
    if problems:
        print(f"ERROR: work item written but decision not recorded: {problems}", file=sys.stderr)
        return 1
    print(f"Work item added: {new_id} (new_term, population {base['population_id']})")
    print(f"Decision recorded: {new_id} add_finding by {who}")
    if assign_to:
        problems = findings_store.record_assignment(new_id, who, assign_to)
        if problems:
            print(f"ERROR: work item added but not assigned: {'; '.join(problems)}", file=sys.stderr)
            return 1
        print(f"Assigned: {new_id} to {assign_to}")
    else:
        # A new item starts unassigned, so it doesn't show under anyone's
        # "my tasks" filter. Say so, and who has the item it came from.
        base_assignee = findings_store.get_row(args.work_item_id).get("assigned_to") or ""
        held = f"{args.work_item_id} is assigned to {base_assignee}. " if base_assignee else ""
        print(f"Not assigned: {held}To assign it: just assign {new_id} --to NAME "
              f"(or use --assign NAME next time).")
    print(f"Next: just gen-ntr {new_id}")
    return 0


def cmd_add_cl_change(args: argparse.Namespace) -> int:
    """A cl_change work item for a CL issue already filed by hand: a change to
    existing CL terms that a work item's population needed. The new item sits
    on the same population, takes the id <work item>-cl-change, and the
    filing is recorded as a file_ntr decision."""
    issue_url, pr_url = args.issue_url.strip(), (args.pr_url or "").strip()
    if not ntr_preview.ISSUE_URL_RE.match(issue_url):
        print(f"ERROR: {issue_url!r} is not a CL issue URL "
              "(https://github.com/obophenotype/cell-ontology/issues/N).", file=sys.stderr)
        return 1
    if pr_url and not ntr_preview.PR_URL_RE.match(pr_url):
        print(f"ERROR: {pr_url!r} is not a CL PR URL "
              "(https://github.com/obophenotype/cell-ontology/pull/N).", file=sys.stderr)
        return 1
    who = _who(args)
    reason = (args.reason or "").strip()
    if who is None:
        return 1
    if not reason:
        print("ERROR: --reason is required: say what the CL issue changes and why this population needed it.",
              file=sys.stderr)
        return 1
    if args.work_item_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.work_item_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    new_id = f"{args.work_item_id}-cl-change"
    if new_id in findings_store.work_item_ids():
        print(f"ERROR: {new_id} already exists.", file=sys.stderr)
        return 1
    base = yaml.safe_load(records.path_for("work_item", args.work_item_id).read_text())
    today = date.today().isoformat()
    item = {
        "work_item_id": new_id, "population_id": base["population_id"], "kind": "cl_change",
        "found_by": "by_hand", "found_note": reason, "source_tags": [], "created": today,
        "new_term_request": {"issue_url": issue_url, **({"closing_pr": pr_url} if pr_url else {})},
    }
    decision = {"row_id": new_id, "date": today, "who": who, "action": "file_ntr", "issue_url": issue_url,
                "reason": reason + (f" PR {pr_url}." if pr_url else "")}
    # Check both before writing either, so a failure never leaves a work item
    # with no decision behind it.
    problems = records.validate("work_item", item) + decisions.validate(decision)
    if problems:
        print(f"ERROR: nothing written: {'; '.join(problems)}", file=sys.stderr)
        return 1
    try:
        records.write("work_item", item)
    except (ValueError, FileExistsError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    problems = findings_store.append_decision(decision)
    if problems:
        print(f"ERROR: work item written but decision not recorded: {problems}", file=sys.stderr)
        return 1
    print(f"Work item added: {new_id} (cl_change, population {base['population_id']})")
    print(f"Decision recorded: {new_id} file_ntr by {who}")
    print(f"Next: just sync-tickets {new_id}")
    return 0


def cmd_assign(args: argparse.Namespace) -> int:
    """Record who is working on a work item (assign), or that nobody is
    (unassign). --who defaults to the person assigned: taking it yourself."""
    if args.row_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.row_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    if not args.unassign:
        args.who = args.who or args.to
    who = _who(args)
    if who is None:
        return 1
    problems = findings_store.record_assignment(args.row_id, who, None if args.unassign else args.to,
                                                args.reason or "")
    if problems:
        print(f"ERROR: decision not recorded: {'; '.join(problems)}", file=sys.stderr)
        return 1
    print(f"{args.row_id}: " + (f"unassigned by {who}" if args.unassign else f"assigned to {args.to} by {who}"))
    return 0

def cmd_set_priority(args: argparse.Namespace) -> int:
    """A curator's own priority for a work item; it overrides the focus and
    effort ordering within the item's tier (see ranking.py)."""
    if args.row_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.row_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    who = _who(args)
    if who is None:
        return 1
    if not (args.reason or "").strip():
        print("ERROR: --reason is required: say why this item should move.", file=sys.stderr)
        return 1
    problems = findings_store.append_decision({
        "row_id": args.row_id, "date": date.today().isoformat(), "who": who,
        "action": "set_priority", "priority": args.priority, "reason": args.reason.strip(),
    })
    if problems:
        print(f"ERROR: decision not recorded: {'; '.join(problems)}", file=sys.stderr)
        return 1
    print(f"{args.row_id}: priority {args.priority}, set by {who}")
    return 0


def cmd_set_route(args: argparse.Namespace) -> int:
    """Change how a work item is acted on (a CAP edit, a CL new-term request,
    both, skip or blocked), recorded as a set_route decision. The latest one
    overrides the route the work item's kind implies."""
    if args.row_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.row_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    who = _who(args)
    if who is None:
        return 1
    if not (args.reason or "").strip():
        print("ERROR: --reason is required: say why the route changes.", file=sys.stderr)
        return 1
    problems = findings_store.append_decision({
        "row_id": args.row_id, "date": date.today().isoformat(), "who": who,
        "action": "set_route", "route": args.route, "reason": args.reason.strip(),
    })
    if problems:
        print(f"ERROR: decision not recorded: {'; '.join(problems)}", file=sys.stderr)
        return 1
    print(f"{args.row_id}: route {args.route}, set by {who}")
    return 0


def cmd_reject_proposal(args: argparse.Namespace) -> int:
    """Withdraw a work item's proposed CL mapping, recorded as a
    reject_proposal decision: the item then shows no proposal until a later
    accept_proposal or override. The rejected term goes in the reason."""
    if args.row_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.row_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    who = _who(args)
    if who is None:
        return 1
    reason = (args.reason or "").strip()
    if not reason:
        print("ERROR: --reason is required: say why the proposed term is wrong.", file=sys.stderr)
        return 1
    row = findings_store.get_row(args.row_id)
    current = row.get("proposed_cl_id", "")
    if not current:
        print(f"ERROR: {args.row_id} has no proposed CL mapping to reject.", file=sys.stderr)
        return 1
    problems = findings_store.append_decision({
        "row_id": args.row_id, "date": date.today().isoformat(), "who": who, "action": "reject_proposal",
        "reason": f"Rejects {current} ({row.get('proposed_cl_term', '')}): {reason}",
    })
    if problems:
        print(f"ERROR: decision not recorded: {'; '.join(problems)}", file=sys.stderr)
        return 1
    print(f"{args.row_id}: proposal {current} rejected by {who}")
    return 0


def cmd_accept_proposal(args: argparse.Namespace) -> int:
    """Record a proposed CL mapping for a work item (e.g. the term a
    mapping-check dossier settled on), as an accept_proposal decision. The
    term's name is read from OLS4, never typed in, and an unknown or obsolete
    id is refused."""
    if args.row_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.row_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    who = _who(args)
    if who is None:
        return 1
    reason = (args.reason or "").strip()
    if not reason:
        print("ERROR: --reason is required: say where the proposed term comes from.", file=sys.stderr)
        return 1
    ols = verify.Ols()
    try:
        term = ols.term(args.cl_id)
    except verify.OlsUnreachable as e:
        print(f"ERROR: couldn't check {args.cl_id} in OLS4 ({e}); nothing recorded.", file=sys.stderr)
        return 1
    check = verify.check_term(ols, args.cl_id, "claim", None, "proposed term")
    if check.problems or not term.label:
        print("ERROR: " + "; ".join(check.problems or [f"{args.cl_id} has no name in OLS4"]), file=sys.stderr)
        return 1
    problems = findings_store.append_decision({
        "row_id": args.row_id, "date": date.today().isoformat(), "who": who, "action": "accept_proposal",
        "proposed_cl_id": args.cl_id, "proposed_cl_term": term.label, "reason": reason,
    })
    if problems:
        print(f"ERROR: decision not recorded: {'; '.join(problems)}", file=sys.stderr)
        return 1
    print(f"{args.row_id}: proposal {args.cl_id} {term.label}, accepted by {who}")
    return 0


def cmd_retire(args: argparse.Namespace) -> int:
    """Retire a work item that needs no further action and has no
    replacement: remove its record (and its population, if nothing else uses
    it) and record a retire decision. Its decisions and dossier stay. To
    replace an item with new ones, use `accept --replaces` instead."""
    if args.row_id not in findings_store.work_item_ids():
        print(f"ERROR: no work item {args.row_id!r} under data/work_items/.", file=sys.stderr)
        return 1
    who = _who(args)
    if who is None:
        return 1
    reason = (args.reason or "").strip()
    if not reason:
        print("ERROR: --reason is required: say why the work item is no longer needed.", file=sys.stderr)
        return 1
    old = records.load_all("work_item", findings_store.DATA)[args.row_id]
    try:
        done = accept.retire(old, [], who, reason, findings_store.DATA, date.today().isoformat())
    except accept.Refused as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print("\n".join(done))
    return 0


def cmd_focus(args: argparse.Namespace) -> int:
    """List, add or remove focus areas (data/focus_areas/)."""
    from cap_tracking import verify

    if args.action == "list":
        areas = records.load_all("focus_area")
        if not areas:
            print("No focus areas.")
        for fid, a in areas.items():
            what = f"atlas {a['atlas_id']}" if a.get("atlas_id") else f"{a['cl_id']} {a.get('cl_term', '')} and below"
            print(f"{fid}: {what} -- {a['reason']} ({a['added_by']}, {a['added_on']})")
        return 0
    who = _who(args)
    if who is None or not args.focus_id:
        if not args.focus_id:
            print("ERROR: give the focus area's id, e.g. fibroblast.", file=sys.stderr)
        return 1
    path = records.path_for("focus_area", args.focus_id)
    if args.action == "remove":
        if not path.exists():
            print(f"ERROR: no focus area {args.focus_id!r}.", file=sys.stderr)
            return 1
        path.unlink()
        print(f"Focus area removed: {args.focus_id} (by {who}; the file's history is in git)")
        return 0
    if bool(args.atlas) == bool(args.cl):
        print("ERROR: give --atlas ATLAS_ID or --cl CL:nnnnnnn (one of them).", file=sys.stderr)
        return 1
    if not (args.reason or "").strip():
        print("ERROR: --reason is required: why is this a focus now?", file=sys.stderr)
        return 1
    area = {"focus_id": args.focus_id, "reason": args.reason.strip(), "added_by": who,
            "added_on": date.today().isoformat()}
    if args.atlas:
        if args.atlas not in records.load_all("atlas"):
            print(f"ERROR: no atlas {args.atlas!r} under data/atlases/.", file=sys.stderr)
            return 1
        area["atlas_id"] = args.atlas
    else:
        ols = verify.Ols()
        check = verify.check_term(ols, args.cl, "claim", None, "--cl")
        if check.problems:
            print("ERROR: " + "; ".join(check.problems), file=sys.stderr)
            return 1
        area["cl_id"], area["cl_term"] = args.cl, ols.term(args.cl).label
    try:
        records.write("focus_area", area)
    except (ValueError, FileExistsError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"Focus area added: {args.focus_id} ({area.get('atlas_id') or area['cl_id'] + ' ' + area['cl_term']})")
    return 0


def cmd_set_organoid(args: argparse.Namespace) -> int:
    """Mark an atlas as an organoid atlas (left out of the ranking), or not."""
    if args.atlas_id not in records.load_all("atlas"):
        print(f"ERROR: no atlas {args.atlas_id!r} under data/atlases/.", file=sys.stderr)
        return 1
    problems = records.update("atlas", args.atlas_id, organoid=args.value == "yes")
    if problems:
        print(f"ERROR: {'; '.join(problems)}", file=sys.stderr)
        return 1
    print(f"{args.atlas_id}: organoid = {args.value}")
    return 0


def cmd_gen_cap_note(args: argparse.Namespace) -> int:
    row = _row(args.row_id)
    if row is None or not _needs_route(row, CAP_ROUTES):
        return 1
    try:
        out_path = cap_note.write_cap_note(row, force=args.force)
    except FileExistsError as e:
        print(f"ERROR: a CAP edit note already exists: {e}. Work on it as it is; to start again "
              f"from a blank note (losing its text), pass --force.", file=sys.stderr)
        return 1
    print(f"CAP edit note written: {out_path}")
    print(f"Next: edit CAP by hand, then run: just mark-cap-done {args.row_id} --who \"<your name>\"")
    return 0


def cmd_mark_cap_done(args: argparse.Namespace) -> int:
    who = _who(args)
    row = _row(args.row_id)
    if who is None or row is None or not _needs_route(row, CAP_ROUTES):
        return 1
    problems = findings_store.append_decision({
        "row_id": args.row_id, "date": date.today().isoformat(), "who": who,
        "action": "mark_cap_done", "reason": "CAP edit applied by hand.",
    })
    if problems:
        print(f"ERROR: decision not recorded: {problems}", file=sys.stderr)
        return 1
    print(f"Decision recorded: {args.row_id} mark_cap_done by {who}")
    return 0


def cmd_findings(args: argparse.Namespace) -> int:
    # Read-only: the new store, combined the same way findings_store.get_row()
    # combines it for cap_note.py etc. Nothing here writes anything.
    row_ids = findings_store.known_ids()
    if not row_ids:
        print("No findings or work items under data/.", file=sys.stderr)
        return 1
    if args.row_id:
        if args.row_id not in row_ids:
            print(f"ERROR: no finding or work item {args.row_id!r} under data/.", file=sys.stderr)
            return 1
        row = findings_store.get_row(args.row_id)
        for key in schema.FIELDNAMES:
            if row[key]:
                print(f"{key}: {row[key]}")
        return 0
    for row_id in row_ids:
        row = findings_store.get_row(row_id)
        print(f"{row_id}  [{row['action_route'] or '?'}]  {row['class']}")
    return 0


def cmd_sync_cap(args: argparse.Namespace) -> int:
    # Live reads against CAP and GitHub. Refreshes populations' and work items' cached facts
    # straight away (that part is auto-applied); anything needing a person
    # goes to a proposals file, never straight into decisions.jsonl.
    results = cap_sync.run(args.row_ids or None)
    report = cap_sync.render_report(results)
    out_dir = Path("reports/cap_sync")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f"{date.today().isoformat()}.md").write_text(report)
    proposals_path = cap_sync.write_proposals(results, out_dir)
    print(report)
    print(f"Report: {out_dir / f'{date.today().isoformat()}.md'}")
    print(f"Proposals: {proposals_path}")
    return 0


def cmd_cl_review(args: argparse.Namespace) -> int:
    """List CL changes to review, record a review, or write the weekly issue's files."""
    log_path = Path("data/decisions.jsonl")
    ols = verify.Ols()
    changes = cl_review.collect(ols)
    done = cl_review.reviews(decisions.read_all(log_path))

    if args.issue:
        out = Path(args.issue)
        out.mkdir(parents=True, exist_ok=True)
        title, body, n = cl_review.issue(changes, done, run_url=args.run_url or "")
        previous = Path(args.previous).read_text() if args.previous and Path(args.previous).exists() else ""
        (out / "title.txt").write_text(title + "\n")
        (out / "body.md").write_text(body)
        (out / "count.txt").write_text(f"{n}\n")
        (out / "comment.md").write_text(cl_review.comment(cl_review.new_since(previous, changes, done))
                                        if previous else "")
        print(f"{n} to review -> {out}")
        return 0

    todo = cl_review.to_review(changes, done)
    if not args.cl_ids:
        if not todo:
            print("Nothing to review.")
        for kind in cl_review.KINDS[:-1]:
            group = [c for c in todo if c.kind == kind]
            if group:
                print(f"\n{cl_review.HEADINGS[kind]} ({len(group)})")
                for c in group:
                    print("  " + cl_review.line(c)[2:].replace("**", "").replace("`", ""))
        waiting = [c for c in changes if c.kind == "waiting"]
        if waiting:
            print(f"\n({len(waiting)} terms waiting on a CL release; not for review yet)")
        return 0

    who = _who(args)
    if who is None:
        return 1
    if not args.outcome or not (args.reason or "").strip():
        print("ERROR: recording a review needs --outcome (keep, fixed or follow_up) and --reason.", file=sys.stderr)
        return 1
    ok = True
    for cl_id in args.cl_ids:
        mine = [c for c in todo if c.cl_id == cl_id]
        reviewable = [c for c in mine if c.kind != "proposal"]
        if not reviewable:
            ok = False
            if mine:
                print(f"ERROR: {cl_id} is in a work item's own proposal ({', '.join(sorted(mine[0].uses))}): "
                      "fix it with accept-proposal or reject-proposal; a review doesn't clear it.", file=sys.stderr)
            else:
                print(f"ERROR: nothing to review for {cl_id}. Run `just cl-review` to list what is.", file=sys.stderr)
            continue
        for label in sorted({c.label for c in reviewable}):
            problems = decisions.append({"row_id": cl_id, "date": date.today().isoformat(), "who": who,
                                         "action": "review_cl_change", "reviewed_cl_term": label,
                                         "review_outcome": args.outcome, "reason": args.reason.strip()}, log_path)
            if problems:
                ok = False
                print(f"ERROR: {cl_id}: " + "; ".join(problems), file=sys.stderr)
            else:
                print(f"{cl_id} ({label}): reviewed by {who}, {args.outcome}")
    return 0 if ok else 1


def cmd_review_proposals(args: argparse.Namespace) -> int:
    out_dir = Path("reports/cap_sync")
    if args.date:
        path = out_dir / f"{args.date}_proposals.jsonl"
        if not path.exists():
            print(f"ERROR: no proposals file for {args.date}.", file=sys.stderr)
            return 1
    else:
        files = sorted(out_dir.glob("*_proposals.jsonl"))
        if not files:
            print("No proposals found. Run `just sync-cap` first.", file=sys.stderr)
            return 0
        path = files[-1]

    proposals = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    if not args.row_ids:
        if not proposals:
            print(f"{path}: no proposals.")
        for p in proposals:
            print(f"{p['row_id']}: {p['action']} -- {p['reason']}")
        return 0

    who = _who(args)
    if who is None:
        return 1

    ok = True
    today = date.today().isoformat()
    # Already accepted: the same row and action decided on or after the sync
    # that proposed it. The log is append-only, so a second run must not
    # record it again.
    done = {(d.row_id, d.action, d.get("date")) for d in decisions.read_all(Path("data/decisions.jsonl"))}
    for row_id in args.row_ids:
        matches = [p for p in proposals if p["row_id"] == row_id]
        if not matches:
            print(f"ERROR: no proposal for {row_id!r} in {path}.", file=sys.stderr)
            ok = False
            continue
        for p in matches:
            if any(r == row_id and a == p["action"] and d >= p.get("date", "") for r, a, d in done):
                print(f"Already recorded: {row_id} {p['action']} (skipped)")
                continue
            # Dated the day a person accepted it, not the day the sync proposed it.
            problems = findings_store.append_decision({**p, "who": who, "date": today})
            done.add((row_id, p["action"], today))
            if problems:
                print(f"ERROR accepting {row_id}: {'; '.join(problems)}", file=sys.stderr)
                ok = False
            else:
                print(f"Accepted: {row_id} {p['action']}")
    return 0 if ok else 1


def cmd_atlas_reporter(args: argparse.Namespace) -> int:
    """Pull Atlas-reporter evidence for work items of an atlas not on CAP. Never writes the tracker."""
    for wid in args.row_ids:
        digest = atlas_reporter.run(wid, commit=args.commit)
        print(f"{wid}: {digest}")
    return 0


def cmd_gen_evidence(args: argparse.Namespace) -> int:
    row = _row(args.row_id)
    if row is None:
        return 1
    path, created = evidence.write_header(row)
    if created:
        print(f"Evidence dossier started: {path}")
    else:
        print(f"Evidence dossier already exists, left as is: {path}")
    return 0


def _short(text: str, width: int) -> str:
    return text if len(text) <= width else text[: width - 1] + "…"


def cmd_evidence(args: argparse.Namespace) -> int:
    dossiers = evidence.find_dossiers()
    if args.row_id:
        if args.row_id not in dossiers:
            print(f"ERROR: no evidence dossier for {args.row_id!r} under reports/*/evidence/.", file=sys.stderr)
            return 1
        dossiers = {args.row_id: dossiers[args.row_id]}

    n_problems = 0
    for row_id, path in dossiers.items():
        dossier = evidence.parse_dossier(path.read_text())
        verdicts = dossier.verdicts
        n_problems += dossier.n_problems
        if args.check:
            for problem in evidence.check_file(path):
                print(problem)
            continue
        if args.row_id:
            print(f"{row_id}  ({path})")
            if not verdicts:
                print("  no verdicts yet")
            for v in verdicts:
                print(f"\n  [{v.get('date') or '?'}] {v.step or '?'}")
                for key, reason in (("verdict", ""), ("confidence", "confidence_reason"),
                                    ("assumptions", ""), ("next", "next_reason")):
                    value = v.get(key) + (f" — {v.get(reason)}" if reason and v.get(reason) else "")
                    print(f"    {key + ':':13}{value}")
            for problem in dossier.problem_lines():
                print(f"  PROBLEM: {problem}")
        else:
            last = verdicts[-1] if verdicts else None
            step = last.step if last else "—"
            nxt = last.next_step if last else "—"
            text = _short(last.get("verdict"), 60) if last else "no verdicts yet"
            flag = "  !" if dossier.n_problems else ""
            print(f"{row_id:55} {step:17} next: {nxt:17} {text}{flag}")

    if args.check:
        print(f"Checked {len(dossiers)} dossier(s): {n_problems} problem(s).")
        return 1 if n_problems else 0
    if not args.row_id:
        print(f"\n{len(dossiers)} dossier(s).{' ! = has format problems; run with --check.' if n_problems else ''}")
    return 0


def cmd_triage_labels(args: argparse.Namespace) -> int:
    # Reads the tracker's work items only to hint which labels may already be tracked.
    rows: list[dict] = []
    for url in args.dataset_urls:
        payload = triage.fetch_cas(url, refresh=args.refresh)
        got = triage.flatten(payload, url)
        print(f"{url}: {len(got)} labels ({payload.get('name', '')})", file=sys.stderr)
        rows.extend(got)
    if not args.no_ontology and rows:
        print("Searching CL for each label's name (batched)…", file=sys.stderr)
        for w in triage.ontology_pass(rows):
            print(f"  oq warning: {w}", file=sys.stderr)
    triage.add_signals(rows)
    triage.mark_tracked(rows, records.tracked_labels())

    out = args.out or Path("reports/triage/raw") / (
        f"{date.today().isoformat()}_" + "_".join(r for r in dict.fromkeys(x["dataset_id"] for x in rows)) + ".labels.tsv"
    )
    triage.write_tsv(rows, out)

    counts = Counter(sig.split(":")[0] for r in rows for sig in r["signals"].split())
    print(f"{len(rows)} labels -> {out}")
    for sig, n in counts.most_common():
        print(f"  {sig:30} {n}")
    print(f"  {'already in tracker (by name)':30} {sum(1 for r in rows if r['tracker_rows'])}")
    return 0


def cmd_sync_tickets(args: argparse.Namespace) -> int:
    rows = [findings_store.get_row(r) for r in findings_store.work_item_ids()]
    # A split pair shares one ticket through `continues`, so gate on the route
    # too: only the NTR half owns the issue and may have it written back.
    targets = [r for r in rows if r.get("github_ticket") and r["action_route"] in GITHUB_ROUTES]
    if args.row_id:
        targets = [r for r in targets if r["row_id"] == args.row_id]
        if not targets:
            print(f"ERROR: no work item {args.row_id!r} with a filed CL issue.", file=sys.stderr)
            return 1

    changed = 0
    for row in targets:
        result = gh_sync.fetch_issue_state(row["github_ticket"])
        if not result:
            continue
        # Keep a PR link recorded by hand (mark-ntr-filed) when GitHub reports no linked PR.
        if not result["closing_pr"] and row.get("closing_pr"):
            result["closing_pr"] = row["closing_pr"]
        reason = result.get("github_issue_close_reason", "")
        if (row.get("github_issue_state") != result["github_issue_state"] or row.get("closing_pr") != result["closing_pr"]
                or row.get("github_issue_close_reason", "") != reason):
            output = {"github_issue_state": result["github_issue_state"]}
            if reason:
                output["github_issue_close_reason"] = reason
            if result["closing_pr"]:
                output["closing_pr"] = result["closing_pr"]
            problems = records.update("work_item", row["row_id"], new_term_request=output)
            if problems:
                print(f"WARNING: {row['row_id']} not updated: {problems}", file=sys.stderr)
            else:
                changed += 1
        pr = f"  closing_pr={result['closing_pr']}" if result["closing_pr"] else ""
        why = f" ({reason})" if reason else ""
        print(f"{row['row_id']}: {result['github_issue_state']}{why}{pr}")
    print(f"\nChecked {len(targets)} ticket(s), updated {changed}.")
    return 0


_ROUTE_FILTER_ATTR = {
    "done": "done",
    "outstanding": "outstanding",
    "skip": "no_action",
    "blocked": "needs_decision",
}


def cmd_status(args: argparse.Namespace) -> int:
    rows = findings_store.all_rows()
    report = build_status_report(rows)

    if args.outstanding_only:
        filtered = StatusReport(outstanding=report.outstanding, warnings=report.warnings)
        print(format_report(filtered, total=len(rows)))
        return 0

    if args.route != "all":
        route_rows = [r for r in rows if r.get("action_route") == args.route]
        filtered_report = build_status_report(route_rows)
        print(format_report(filtered_report, total=len(route_rows)))
        return 0

    print(format_report(report, total=len(rows)))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cap_tracking")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("gen-ntr", help="Draft an NTR markdown stub for a github_issue/both row.")
    p.add_argument("row_id")
    p.add_argument("--force", action="store_true", help="Replace an existing draft with a blank stub.")
    p.set_defaults(func=cmd_gen_ntr)

    p = sub.add_parser(
        "preview-ntr", help="Print an NTR file as paste-ready issue text (no network call)."
    )
    p.add_argument("ntr_file", type=Path)
    p.set_defaults(func=cmd_preview_ntr)

    p = sub.add_parser(
        "mark-ntr-filed",
        help="Record a hand-posted CL issue (and optionally its PR) against a row.",
    )
    p.add_argument("row_id")
    p.add_argument("issue_url", help="https://github.com/obophenotype/cell-ontology/issues/N")
    p.add_argument(
        "pr_url", nargs="?", default=None,
        help="Optional: https://github.com/obophenotype/cell-ontology/pull/N",
    )
    p.add_argument(
        "--who", default=None,
        help="Your name (required): recorded with the file_ntr decision in data/decisions.jsonl.",
    )
    p.set_defaults(func=cmd_mark_ntr_filed)

    p = sub.add_parser(
        "add-cl-change",
        help="Record a CL issue (filed by hand) that changes existing CL terms, as a cl_change work item "
             "on the same population as WORK_ITEM_ID.",
    )
    p.add_argument("work_item_id", help="the work item whose population needed the change")
    p.add_argument("issue_url")
    p.add_argument("pr_url", nargs="?", default="", help="the CL PR that closed it, if any")
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="what the issue changes and why (required)")
    p.set_defaults(func=cmd_add_cl_change)

    p = sub.add_parser(
        "add-new-term",
        help="Add a new_term work item on the same population as WORK_ITEM_ID, for a label already "
             "tracked as a mapping fix that turns out to need a new CL term.",
    )
    p.add_argument("work_item_id", help="the existing work item for the label")
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="which term is needed and where the evidence is (required)")
    p.add_argument("--assign", default=None, metavar="NAME",
                   help="also assign the new item to NAME (it starts unassigned otherwise)")
    p.add_argument("--suffix", default="new-term",
                   help="the new id is WORK_ITEM_ID-SUFFIX (default new-term); use another when that id "
                        "was used before, e.g. by a retired item")
    p.set_defaults(func=cmd_add_new_term)

    p = sub.add_parser(
        "assign",
        help="Record who is working on a work item (shown on the dashboard). "
             "Taking it yourself: assign ID --to NAME. Handing it on: add --who YOUR_NAME.",
    )
    p.add_argument("row_id")
    who_to = p.add_mutually_exclusive_group(required=True)
    who_to.add_argument("--to", choices=vocab.ASSIGNABLE, help="who is now working on it")
    who_to.add_argument("--unassign", action="store_true", help="nobody is working on it any more")
    p.add_argument("--who", default=None, help="who is recording this (default: the person assigned)")
    p.add_argument("--reason", default=None, help="optional; a default is recorded if left out")
    p.set_defaults(func=cmd_assign)

    p = sub.add_parser("set-priority", help="A curator's own priority for a work item (ranks it within its tier).")
    p.add_argument("row_id")
    p.add_argument("priority", choices=vocab.PRIORITY)
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="why (required)")
    p.set_defaults(func=cmd_set_priority)

    p = sub.add_parser("set-route", help="Change how a work item is acted on: a CAP edit (cap_comment), "
                                         "a CL new-term request (github_issue), both, skip or blocked.")
    p.add_argument("row_id")
    p.add_argument("route", choices=vocab.ACTION_ROUTE)
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="why (required)")
    p.set_defaults(func=cmd_set_route)

    p = sub.add_parser("reject-proposal", help="Withdraw a work item's proposed CL mapping (e.g. a stale one "
                                               "carried over from the spreadsheet).")
    p.add_argument("row_id")
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="why the proposed term is wrong (required)")
    p.set_defaults(func=cmd_reject_proposal)

    p = sub.add_parser("accept-proposal", help="Record a proposed CL mapping for a work item (e.g. the term "
                                               "its mapping-check settled on); the name is read from OLS4.")
    p.add_argument("row_id")
    p.add_argument("cl_id", help="the CL id, e.g. CL:0000575")
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="where the term comes from, e.g. a dossier (required)")
    p.set_defaults(func=cmd_accept_proposal)

    p = sub.add_parser("retire", help="Retire a work item that needs no further action and has no "
                                      "replacement (to replace it, use accept --replaces).")
    p.add_argument("row_id")
    p.add_argument("--who", default=None, help="your name (required)")
    p.add_argument("--reason", default=None, help="why it is no longer needed (required)")
    p.set_defaults(func=cmd_retire)

    p = sub.add_parser("focus", help="List, add or remove focus areas: atlases or CL cell types ranked first.")
    p.add_argument("action", choices=["list", "add", "remove"])
    p.add_argument("focus_id", nargs="?", help="e.g. fibroblast or kidney")
    p.add_argument("--atlas", help="the atlas in focus")
    p.add_argument("--cl", help="the CL term in focus (it and everything under it)")
    p.add_argument("--who", default=None, help="your name (required to add or remove)")
    p.add_argument("--reason", default=None, help="why it's a focus (required to add)")
    p.set_defaults(func=cmd_focus)

    p = sub.add_parser("set-organoid", help="Mark an atlas as an organoid atlas (left out of the ranking), or not.")
    p.add_argument("atlas_id")
    p.add_argument("value", choices=["yes", "no"])
    p.set_defaults(func=cmd_set_organoid)

    p = sub.add_parser("gen-cap-note", help="Draft a CAP edit note for a cap_comment/both row.")
    p.add_argument("row_id")
    p.add_argument("--force", action="store_true", help="Replace an existing note with a blank one.")
    p.set_defaults(func=cmd_gen_cap_note)

    p = sub.add_parser("mark-cap-done", help="Mark a row's manual CAP edit as done.")
    p.add_argument("row_id")
    p.add_argument(
        "--who", default=None,
        help="Your name (required): recorded with the mark_cap_done decision in data/decisions.jsonl.",
    )
    p.set_defaults(func=cmd_mark_cap_done)

    p = sub.add_parser(
        "sync-cap",
        help="Check populations and work items against live CAP and GitHub. Refreshes cached facts automatically; "
             "writes a proposals file for anything needing a person.",
    )
    p.add_argument("row_ids", nargs="*", help="only these work items or populations (default: all)")
    p.set_defaults(func=cmd_sync_cap)

    p = sub.add_parser(
        "cl-review",
        help="Changes in CL that a person should review (the weekly CL scan's issue): list them, or record a review.",
    )
    p.add_argument("cl_ids", nargs="*", help="record a review of these CL ids; omit to list what needs one")
    p.add_argument("--who", help="required when recording: who reviewed it")
    p.add_argument("--outcome", choices=vocab.CL_REVIEW_OUTCOME,
                   help="keep, fixed or follow_up")
    p.add_argument("--reason", help="required when recording: why")
    p.add_argument("--issue", metavar="DIR", help="write the weekly issue's title, body, count and comment into DIR")
    p.add_argument("--previous", metavar="FILE", help="with --issue: last week's issue body, to say what's new")
    p.add_argument("--run-url", help="with --issue: a link to the scan's run")
    p.set_defaults(func=cmd_cl_review)

    p = sub.add_parser(
        "review-proposals",
        help="List the latest sync-cap proposals, or accept named ones with --who.",
    )
    p.add_argument("row_ids", nargs="*", help="accept the proposal(s) for these rows; omit to just list")
    p.add_argument("--who", help="required when accepting: the curator accepting them")
    p.add_argument("--date", help="which day's proposals file (default: the latest)")
    p.set_defaults(func=cmd_review_proposals)

    p = sub.add_parser(
        "findings",
        help="Read-only: list every finding, or print one row's assembled current state.",
    )
    p.add_argument("row_id", nargs="?", default=None)
    p.set_defaults(func=cmd_findings)

    p = sub.add_parser(
        "atlas-reporter",
        help="Pull Atlas-reporter evidence (labels, markers, co-annotation, preprint) for work items of an "
             "atlas not on CAP, into reports/{atlas}/raw/{row_id}/. Reads the tracker, never writes it.",
    )
    p.add_argument("row_ids", nargs="+")
    p.add_argument("--commit", default=None,
                   help="Read this Atlas-reporter commit instead of the branch's latest (to repeat an earlier pull).")
    p.set_defaults(func=cmd_atlas_reporter)

    p = sub.add_parser(
        "gen-evidence",
        help="Start an evidence dossier for a row (reads the tracker, never writes it).",
    )
    p.add_argument("row_id")
    p.set_defaults(func=cmd_gen_evidence)

    p = sub.add_parser(
        "evidence",
        help="Read-only: latest verdict and next step per dossier, or all verdicts for one row.",
    )
    p.add_argument("row_id", nargs="?", default=None)
    p.add_argument("--check", action="store_true", help="Validate verdict blocks; exit 1 on problems.")
    p.set_defaults(func=cmd_evidence)

    p = sub.add_parser(
        "coverage-sweep",
        help="Read every HCA dataset on CAP, keep saved judgements, list cell sets to judge, snapshot the counts.",
    )
    p.add_argument("atlases", nargs="*", help="only these atlas ids (default: every HCA atlas)")
    p.add_argument("--new-atlas", action="append", default=[], metavar="PROJECT=ATLAS_ID",
                   help="name a CAP project that is in no atlas yet, e.g. 1035=breast (repeatable)")
    p.add_argument("--refresh", action="store_true", help="read CAP again instead of using today's cached copies")
    p.add_argument("--no-hints", action="store_true", help="skip searching CL for each unjudged label's name")
    p.set_defaults(func=lambda a: coverage.sweep(
        a.atlases or None, dict(x.split("=", 1) for x in a.new_atlas), refresh=a.refresh, hints=not a.no_hints))

    p = sub.add_parser(
        "coverage-judge",
        help="Record coverage judgements from a to-judge TSV; checks every better_cl_id in OLS4 first.",
    )
    p.add_argument("judged_file", type=Path, help="reports/coverage/raw/<date>_to_judge.tsv with categories filled in")
    p.add_argument("--who", default="", help="who judged them, e.g. Claude or a curator's name")
    p.set_defaults(func=lambda a: coverage.judge(a.judged_file, a.who))

    p = sub.add_parser(
        "triage-labels",
        help="Flatten CAP datasets' labels with cheap triage signals into a TSV (never writes the tracker).",
    )
    p.add_argument("dataset_urls", nargs="+", metavar="DATASET_URL",
                   help="https://celltype.info/project/<p>/dataset/<d>; check it is current first")
    p.add_argument("--out", type=Path, default=None,
                   help="default: reports/triage/raw/<date>_<dataset ids>.labels.tsv (gitignored)")
    p.add_argument("--no-ontology", action="store_true", help="skip the CL name search")
    p.add_argument("--refresh", action="store_true",
                   help="download CAS JSON again instead of using the cached copy")
    p.set_defaults(func=cmd_triage_labels)

    p = sub.add_parser(
        "sync-tickets",
        help="Read-only: check filed issues' real GitHub state and closing PR.",
    )
    p.add_argument("row_id", nargs="?", default=None, help="Sync just this row (default: all filed).")
    p.set_defaults(func=cmd_sync_tickets)

    p = sub.add_parser("status", help="Audit report: every row in exactly one bucket.")
    p.add_argument(
        "--route",
        choices=["all", *vocab.ACTION_ROUTE],
        default="all",
    )
    p.add_argument("--outstanding-only", action="store_true")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser(
        "accept",
        help="Accept triage candidates: each becomes a population and a work item, with CAP facts pulled live.",
    )
    p.add_argument("candidates_file", type=Path, help="reports/triage/<date>_<atlas>.candidates.tsv")
    p.add_argument("ids", nargs="+", help="candidate ids, e.g. T009 T011")
    p.add_argument("--who", default="", help="the curator accepting them; needed for a dry run too, since new work items are numbered from their own range")
    p.add_argument("--reason", default="", help="why they're worth working on")
    p.add_argument("--atlas-id", help="only for a project not yet in any atlas")
    p.add_argument("--replaces", metavar="WORK_ITEM_ID",
                   help="retire this work item: the candidates replace it and continue its history")
    p.add_argument("--yes", action="store_true", help="write; without it, show what would be written")
    p.set_defaults(func=lambda a: accept.run(a.candidates_file, a.ids, a.who, a.reason, yes=a.yes,
                                             atlas_id=a.atlas_id, replaces=a.replaces))

    p = sub.add_parser(
        "check",
        help="Format and fact checks (schemas, CL ids in OLS4, append-only decisions) on tracker files.",
    )
    which = p.add_mutually_exclusive_group()
    which.add_argument("--all", action="store_true", help="every tracker file in the repo (the default)")
    which.add_argument("--staged", action="store_true", help="files staged for commit (the pre-commit hook)")
    which.add_argument("--since", metavar="REF", help="files this branch changed since it forked from a git ref, e.g. origin/main (CI)")
    p.add_argument("paths", nargs="*", help="particular files instead")
    p.add_argument("--no-facts", action="store_true", help="format checks only; no OLS4 lookups")
    p.add_argument("--github", action="store_true", help="print GitHub Actions annotations")
    p.add_argument("--summary", metavar="FILE", help="append a Markdown report, e.g. $GITHUB_STEP_SUMMARY")
    p.add_argument("--title", default="Tracker checks", help="heading for --summary")
    p.add_argument("--warn-only", action="store_true", help="always exit 0 (report only)")
    p.set_defaults(func=checks.main)

    p = sub.add_parser(
        "update-branch",
        help="Bring the latest base branch (default origin/main) into this branch: decisions from both sides "
             "kept, base's first; any other conflict left to you. Commits the merge, runs CI's checks, never pushes.",
    )
    p.add_argument("base", nargs="?", default="origin/main", help="the branch to bring in (default origin/main)")
    p.set_defaults(func=lambda a: update_branch.run(a.base))

    p = sub.add_parser(
        "generate",
        help="Rebuild everything derived from the LinkML schemas (models, JSON Schema, vocab, skill tables).",
    )
    p.add_argument("--check", action="store_true", help="Write nothing; fail if anything generated is out of date.")
    p.set_defaults(func=lambda args: generate.run(check=args.check))

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
