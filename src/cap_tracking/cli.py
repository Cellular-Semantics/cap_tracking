"""cap_tracking CLI entrypoint: `python -m cap_tracking <command> ...`"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

from cap_tracking import (
    accept,
    cap_note,
    cap_sync,
    checks,
    evidence,
    findings,
    findings_store,
    generate,
    records,
    gh_sync,
    import_findings,
    migrate_populations,
    ntr_preview,
    ntr_render,
    schema,
    triage,
    xlsx_store,
)
from cap_tracking.generated import vocab
from cap_tracking.schema import CAP_ROUTES, GITHUB_ROUTES
from cap_tracking.status import StatusReport, build_status_report, format_report


def cmd_assign_ids(args: argparse.Namespace) -> int:
    rows = xlsx_store.load_rows()
    assigned = xlsx_store.assign_missing_ids(rows)
    xlsx_store.save_rows(rows)
    print(f"Assigned row_id to {assigned} row(s). Total rows: {len(rows)}.")
    return 0


def cmd_gen_ntr(args: argparse.Namespace) -> int:
    rows = xlsx_store.load_rows()
    row = xlsx_store.get_row(rows, args.row_id)
    if row["action_route"] not in GITHUB_ROUTES:
        print(
            f"ERROR: row {args.row_id} has action_route={row['action_route']!r}, "
            f"not one of {sorted(GITHUB_ROUTES)}.",
            file=sys.stderr,
        )
        return 1
    out_path = ntr_render.write_ntr_draft(row)
    if row.get("github_issue_status") == "not_started":
        xlsx_store.update_row(rows, args.row_id, github_issue_status="drafted")
        xlsx_store.save_rows(rows)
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

    rows = xlsx_store.load_rows()
    row = xlsx_store.get_row(rows, args.row_id)
    if row["action_route"] not in GITHUB_ROUTES:
        print(
            f"ERROR: row {args.row_id} has action_route={row['action_route']!r}, "
            f"not one of {sorted(GITHUB_ROUTES)}.",
            file=sys.stderr,
        )
        return 1
    updates = {"github_ticket": issue_url, "github_issue_status": "filed"}
    if pr_url:
        updates["closing_pr"] = pr_url
    xlsx_store.update_row(rows, args.row_id, **updates)
    xlsx_store.save_rows(rows)
    summary = ", ".join(f"{k}={v}" for k, v in updates.items())
    print(f"Tracker updated: {args.row_id} -> {summary}")

    who = (args.who or "").strip()
    if who:
        if args.row_id in findings.find_findings():
            problems = findings_store.append_decision({
                "row_id": args.row_id, "date": date.today().isoformat(), "who": who,
                "action": "file_ntr", "issue_url": issue_url,
                "reason": f"Filed to GitHub: {issue_url}",
            })
            if problems:
                print(f"WARNING: decision not recorded in data/decisions.jsonl: {problems}", file=sys.stderr)
            else:
                print(f"Decision recorded: {args.row_id} file_ntr by {who}")
        else:
            print(
                f"NOTE: no data/findings/{args.row_id}.yaml yet, so no decision was recorded "
                "there -- only the xlsx was updated.",
                file=sys.stderr,
            )
    else:
        print("NOTE: no --who given, so nothing was recorded in data/decisions.jsonl.", file=sys.stderr)
    return 0


def cmd_gen_cap_note(args: argparse.Namespace) -> int:
    rows = xlsx_store.load_rows()
    row = xlsx_store.get_row(rows, args.row_id)
    if row["action_route"] not in CAP_ROUTES:
        print(
            f"ERROR: row {args.row_id} has action_route={row['action_route']!r}, "
            f"not one of {sorted(CAP_ROUTES)}.",
            file=sys.stderr,
        )
        return 1
    out_path = cap_note.write_cap_note(row)
    if row.get("comment_status") == "not_started":
        xlsx_store.update_row(rows, args.row_id, comment_status="drafted")
        xlsx_store.save_rows(rows)
    print(f"CAP edit note written: {out_path}")
    print(f"Next: edit CAP by hand, then run: just mark-cap-done {args.row_id}")
    return 0


def cmd_mark_cap_done(args: argparse.Namespace) -> int:
    rows = xlsx_store.load_rows()
    row = xlsx_store.get_row(rows, args.row_id)
    if row["action_route"] not in CAP_ROUTES:
        print(
            f"ERROR: row {args.row_id} has action_route={row['action_route']!r}, "
            f"not one of {sorted(CAP_ROUTES)}.",
            file=sys.stderr,
        )
        return 1
    xlsx_store.update_row(rows, args.row_id, comment_status="done")
    xlsx_store.save_rows(rows)
    print(f"{args.row_id}: comment_status -> done")

    who = (args.who or "").strip()
    if who:
        if args.row_id in findings.find_findings():
            problems = findings_store.append_decision({
                "row_id": args.row_id, "date": date.today().isoformat(), "who": who,
                "action": "mark_cap_done", "reason": "CAP edit applied by hand.",
            })
            if problems:
                print(f"WARNING: decision not recorded in data/decisions.jsonl: {problems}", file=sys.stderr)
            else:
                print(f"Decision recorded: {args.row_id} mark_cap_done by {who}")
        else:
            print(
                f"NOTE: no data/findings/{args.row_id}.yaml yet, so no decision was recorded "
                "there -- only the xlsx was updated.",
                file=sys.stderr,
            )
    else:
        print("NOTE: no --who given, so nothing was recorded in data/decisions.jsonl.", file=sys.stderr)
    return 0


def cmd_import_findings(args: argparse.Namespace) -> int:
    # Reads the tracker; never writes it. Never overwrites an existing
    # data/findings/*.yaml either -- rerunning is always safe.
    results = import_findings.import_all()
    report = import_findings.render_report(results)
    out_dir = Path("reports/import_findings")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{date.today().isoformat()}.md"
    out_path.write_text(report)
    print(report)
    print(f"Report written: {out_path}")
    return 1 if any(r.status == "invalid" for r in results) else 0


def cmd_findings(args: argparse.Namespace) -> int:
    # Read-only: the new store, combined the same way findings_store.get_row()
    # combines it for cap_note.py etc. Nothing here writes anything.
    row_ids = sorted(findings.find_findings())
    if not row_ids:
        print("No findings yet. Run `just import-findings` first.", file=sys.stderr)
        return 1
    if args.row_id:
        if args.row_id not in row_ids:
            print(f"ERROR: no finding for {args.row_id!r} under data/findings/.", file=sys.stderr)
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
    # Live reads against CAP and GitHub. Refreshes a finding's cached facts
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

    if not args.who:
        print("ERROR: --who is required when accepting proposals -- who is accepting them?", file=sys.stderr)
        return 1

    ok = True
    for row_id in args.row_ids:
        matches = [p for p in proposals if p["row_id"] == row_id]
        if not matches:
            print(f"ERROR: no proposal for {row_id!r} in {path}.", file=sys.stderr)
            ok = False
            continue
        for p in matches:
            problems = findings_store.append_decision({**p, "who": args.who})
            if problems:
                print(f"ERROR accepting {row_id}: {'; '.join(problems)}", file=sys.stderr)
                ok = False
            else:
                print(f"Accepted: {row_id} {p['action']}")
    return 0 if ok else 1


def cmd_gen_evidence(args: argparse.Namespace) -> int:
    # Reads the tracker; never writes it.
    rows = xlsx_store.load_rows()
    row = xlsx_store.get_row(rows, args.row_id)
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
    # Reads the tracker only to hint which labels may already be tracked.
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
    triage.mark_tracked(rows, xlsx_store.load_rows() + records.tracked_labels())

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
    rows = xlsx_store.load_rows()
    targets = [r for r in rows if r.get("github_ticket")]
    if args.row_id:
        targets = [r for r in targets if r["row_id"] == args.row_id]
        if not targets:
            print(f"ERROR: no row with row_id={args.row_id!r} and a github_ticket set.", file=sys.stderr)
            return 1

    changed = 0
    for row in targets:
        result = gh_sync.fetch_issue_state(row["github_ticket"])
        if not result:
            continue
        # Keep a PR link recorded by hand (mark-ntr-filed) when GitHub reports no linked PR.
        if not result["closing_pr"] and row.get("closing_pr"):
            result["closing_pr"] = row["closing_pr"]
        if (
            row.get("github_issue_state") != result["github_issue_state"]
            or row.get("closing_pr") != result["closing_pr"]
        ):
            xlsx_store.update_row(rows, row["row_id"], **result)
            changed += 1
        state = result["github_issue_state"]
        pr = f"  closing_pr={result['closing_pr']}" if result["closing_pr"] else ""
        print(f"{row['row_id']}: {state}{pr}")

    if changed:
        xlsx_store.save_rows(rows)
    print(f"\nChecked {len(targets)} ticket(s), updated {changed}.")
    return 0


def cmd_export_xlsx(args: argparse.Namespace) -> int:
    rows = xlsx_store.load_rows()
    xlsx_store.save_rows(rows, args.out_path)
    print(f"Wrote {args.out_path} ({len(rows)} rows)")
    return 0


_ROUTE_FILTER_ATTR = {
    "done": "done",
    "outstanding": "outstanding",
    "skip": "no_action",
    "blocked": "needs_decision",
}


def cmd_status(args: argparse.Namespace) -> int:
    rows = xlsx_store.load_rows()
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

    sub.add_parser("assign-ids", help="Fill blank row_id cells in the tracker.").set_defaults(
        func=cmd_assign_ids
    )

    p = sub.add_parser("gen-ntr", help="Draft an NTR markdown stub for a github_issue/both row.")
    p.add_argument("row_id")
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
        help="Your name. When given and the row has a data/findings/*.yaml, also records a "
             "file_ntr decision in data/decisions.jsonl so this is attributed, not just filed.",
    )
    p.set_defaults(func=cmd_mark_ntr_filed)

    p = sub.add_parser("gen-cap-note", help="Draft a CAP edit note for a cap_comment/both row.")
    p.add_argument("row_id")
    p.set_defaults(func=cmd_gen_cap_note)

    p = sub.add_parser("mark-cap-done", help="Mark a row's manual CAP edit as done.")
    p.add_argument("row_id")
    p.add_argument(
        "--who", default=None,
        help="Your name. When given and the row has a data/findings/*.yaml, also records a "
             "mark_cap_done decision in data/decisions.jsonl so this is attributed, not just done.",
    )
    p.set_defaults(func=cmd_mark_cap_done)

    p = sub.add_parser(
        "import-findings",
        help="Migrate findings_tracker.xlsx into data/findings/*.yaml and data/decisions.jsonl. "
             "Reads the xlsx, never writes it; never overwrites an existing finding file.",
    )
    p.set_defaults(func=cmd_import_findings)

    p = sub.add_parser(
        "sync-cap",
        help="Check findings against live CAP and GitHub. Refreshes cached facts automatically; "
             "writes a proposals file for anything needing a person.",
    )
    p.add_argument("row_ids", nargs="*", help="only these (default: every finding with a resolved CAP link)")
    p.set_defaults(func=cmd_sync_cap)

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

    p = sub.add_parser(
        "export-xlsx",
        help="Rebuild/reformat the tracker in place (table, frozen bold header, color-coded rows).",
    )
    p.add_argument(
        "out_path",
        type=Path,
        nargs="?",
        default=Path("data/findings_tracker.xlsx"),
    )
    p.set_defaults(func=cmd_export_xlsx)

    p = sub.add_parser("status", help="Audit report: every row in exactly one bucket.")
    p.add_argument(
        "--route",
        choices=["all", *vocab.ACTION_ROUTE],
        default="all",
    )
    p.add_argument("--outstanding-only", action="store_true")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser(
        "migrate-populations",
        help="Dry run: convert data/findings/ into atlases/populations/work_items in OUT_DIR (never data/), with a report.",
    )
    p.add_argument("out_dir", type=Path)
    p.add_argument("--live", action="store_true",
                   help="Replace the old copy with CAP's current facts (current datasets only) and report differences.")
    p.set_defaults(func=lambda args: migrate_populations.run(args.out_dir, live=args.live))

    p = sub.add_parser(
        "accept",
        help="Accept triage candidates: each becomes a population and a work item, with CAP facts pulled live.",
    )
    p.add_argument("candidates_file", type=Path, help="reports/triage/<date>_<atlas>.candidates.tsv")
    p.add_argument("ids", nargs="+", help="candidate ids, e.g. T009 T011")
    p.add_argument("--who", default="", help="the curator accepting them")
    p.add_argument("--reason", default="", help="why they're worth working on")
    p.add_argument("--atlas-id", help="only for a project not yet in any atlas")
    p.add_argument("--yes", action="store_true", help="write; without it, show what would be written")
    p.set_defaults(func=lambda a: accept.run(a.candidates_file, a.ids, a.who, a.reason, yes=a.yes, atlas_id=a.atlas_id))

    p = sub.add_parser(
        "check",
        help="Format and fact checks (schemas, CL ids in OLS4, append-only decisions) on tracker files.",
    )
    which = p.add_mutually_exclusive_group()
    which.add_argument("--all", action="store_true", help="every tracker file in the repo (the default)")
    which.add_argument("--staged", action="store_true", help="files staged for commit (the pre-commit hook)")
    which.add_argument("--since", metavar="REF", help="files changed since a git ref, e.g. origin/main (CI)")
    p.add_argument("paths", nargs="*", help="particular files instead")
    p.add_argument("--no-facts", action="store_true", help="format checks only; no OLS4 lookups")
    p.add_argument("--github", action="store_true", help="print GitHub Actions annotations")
    p.add_argument("--summary", metavar="FILE", help="append a Markdown report, e.g. $GITHUB_STEP_SUMMARY")
    p.add_argument("--title", default="Tracker checks", help="heading for --summary")
    p.add_argument("--warn-only", action="store_true", help="always exit 0 (report only)")
    p.set_defaults(func=checks.main)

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
