"""Every format and fact check on tracker files, in one place.

One entry point for every place checks run, so they can't drift apart:
- the Claude Code hook (.claude/hooks/check_written_file.py), on each edit;
  and its Bash twin (check_bash_changes.py), on files a shell command changed;
- the git pre-commit hook (.githooks/pre-commit), on staged files;
- CI (.github/workflows/test.yml), on what a pull request changes;
- the weekly CL scan (.github/workflows/cl-scan.yml), on everything.

Format: is the file well formed against its schema (work items,
populations, atlases, decisions, dossiers, everything generated from the schemas)? Facts: is what it says
real (cap_tracking.verify: CL ids in OLS4, verdict data paths)? Plus two
whole-repo checks: every decision points at a finding, and decisions.jsonl
only ever grows (append-only).

`just check` runs it; see `python -m cap_tracking check --help`.
"""

from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from cap_tracking import verify

REPO = Path(__file__).resolve().parents[2]
DECISIONS = Path("data/decisions.jsonl")
# Every kind of one-file-per-record tracker record (records.KINDS).
RECORD_KINDS = ("atlas", "population", "work_item", "focus_area", "coverage", "coverage_snapshot")
# The `who` of decisions the 2026-12-03 migration copied from the retired
# spreadsheet. Their CL-id fact checks warn rather than block (check_file).
MIGRATION_WHO = "migration"

# Decisions whose finding was deliberately retired. Their history stays in
# the append-only log; nothing else may point at a finding that isn't there.
RETIRED_FINDINGS = {
    "045_retina_on-sac-off-sac": "split into 115_retina_on-sac and 116_retina_off-sac (2026-12-01)",
    "046_retina_db4a-db4b": "split into 113_retina_db4a and 114_retina_db4b (2026-12-01)",
}

FACT_DIRS = {"evidence", "cl_term_requests", "cap_edit_notes"}


@dataclass
class Report:
    # path (repo-relative) -> messages
    problems: dict[str, list[str]] = field(default_factory=dict)
    warnings: dict[str, list[str]] = field(default_factory=dict)
    checked: int = 0

    def add(self, path: str, result: verify.Result) -> None:
        if result.problems:
            self.problems.setdefault(path, []).extend(result.problems)
        if result.warnings:
            self.warnings.setdefault(path, []).extend(result.warnings)

    @property
    def n_problems(self) -> int:
        return sum(map(len, self.problems.values()))

    @property
    def n_warnings(self) -> int:
        return sum(map(len, self.warnings.values()))

    def text(self) -> str:
        out = []
        for path, msgs in sorted(self.problems.items()):
            out += [f"PROBLEM {m}" for m in msgs]
        for path, msgs in sorted(self.warnings.items()):
            out += [f"warning {m}" for m in msgs]
        out.append(f"{self.checked} files checked: {self.n_problems} problems, {self.n_warnings} warnings.")
        return "\n".join(out)

    def github_annotations(self) -> str:
        """GitHub Actions workflow commands: each message shows on the PR's changed file."""
        esc = lambda s: s.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        out = [f"::error file={p}::{esc(m)}" for p, ms in sorted(self.problems.items()) for m in ms]
        out += [f"::warning file={p}::{esc(m)}" for p, ms in sorted(self.warnings.items()) for m in ms]
        return "\n".join(out)

    def markdown(self, title: str) -> str:
        out = [f"## {title}", "", f"{self.checked} files checked: **{self.n_problems} problems**, "
               f"{self.n_warnings} warnings.", ""]
        for heading, group in (("Problems", self.problems), ("Warnings", self.warnings)):
            if group:
                out += [f"### {heading}", ""]
                out += [f"- {m}" for _, ms in sorted(group.items()) for m in ms]
                out.append("")
        return "\n".join(out) + "\n"


def kind(path: Path) -> str | None:
    """What sort of tracker file this is, by where it lives (path relative to the repo)."""
    parts = path.parts
    if path.suffix == ".md" and len(parts) >= 3 and parts[0] == "reports" and path.parent.name in FACT_DIRS:
        return "dossier" if path.parent.name == "evidence" else "draft"
    from cap_tracking import records

    if (rk := records.kind_of(path)) is not None:
        return rk
    if path == DECISIONS:
        return "decisions"
    if parts[:2] == ("src", "cap_tracking") and (
        (path.suffix == ".yaml" and path.parent.name == "schemas") or "generated" in parts
    ):
        return "schema_derived"
    if path.suffix == ".md" and not path.is_absolute() and (REPO / path).exists() \
            and "<!-- BEGIN GENERATED" in (REPO / path).read_text():
        return "schema_derived"
    if parts and parts[0] == "data" and path.suffix in (".yaml", ".yml"):
        return "data_yaml"
    return None


ANCHORS = ("data", "reports", "src", ".claude")


def _rel(path: Path) -> Path:
    """The path as the tracker sees it: relative to the repo, or, for a copy
    somewhere else (e.g. a test's temporary folder), from its data/ or
    reports/ folder on."""
    path = Path(path)
    if not path.is_absolute():
        return path
    if REPO in path.resolve().parents:
        return path.resolve().relative_to(REPO)
    parts = path.parts
    for i in range(len(parts) - 1, -1, -1):
        if parts[i] in ANCHORS:
            return Path(*parts[i:])
    return path


def _full(path: Path) -> Path:
    path = Path(path)
    return path if path.is_absolute() else REPO / path


def check_file(path: Path, ols: verify.Ols | None = None, facts: bool = True,
               decisions_from: int | set[int] | None = None) -> verify.Result:
    """Format and fact checks for one file.

    decisions_from: for decisions.jsonl, check only the new lines: those
    from this 1-based line on, or exactly these line numbers (a set, when
    new lines sit between old ones after a merge); None checks every line's
    format and the last line's facts, the way the edit hook does.
    """
    from cap_tracking import decisions, evidence

    rel, full = _rel(path), _full(path)
    res = verify.Result()
    k = kind(rel)
    if k is None or not full.exists():
        return res
    ols = ols or verify.Ols()

    if k == "dossier":
        res.problems += [f"{rel}: {p}" for p in evidence.parse_dossier(full.read_text()).problem_lines()]
    elif k == "decisions":
        res.problems += decisions.check_file(full) if decisions_from is None else [
            f"{rel}:{d.line}: {p}" for d in decisions.read_all(full) if _is_new(d.line, decisions_from)
            for p in d.problems]
    elif k == "schema_derived":
        res.extend(check_generated())
    elif k in RECORD_KINDS:
        from cap_tracking import records

        res.problems += [f"{rel}: {p}" for p in records.check_file(full, k)]

    if k == "draft":
        res.warnings += atlas_reporter_evidence(full)

    if facts and k in ("dossier", "draft", "data_yaml", *RECORD_KINDS):
        res.extend(verify.check_file(full, ols))
    elif facts and k == "decisions":
        lines = full.read_text().splitlines()
        start = len([ln for ln in lines if ln.strip()]) if decisions_from is None else decisions_from
        for n, text in enumerate(lines, 1):
            if _is_new(n, start) and text.strip():
                try:
                    record = json.loads(text)
                except ValueError:
                    continue  # the format check reports it
                found = verify.check_record(record, ols, f"{rel} line {n}")
                if record.get("who") == MIGRATION_WHO:
                    # Copied from the retired spreadsheet, not claimed by anyone
                    # now, and never editable: report, don't block. A person
                    # corrects it by appending a new decision.
                    found.warnings += [f"{p} (copied from the old spreadsheet by the migration)"
                                       for p in found.problems]
                    found.problems = []
                res.extend(found)
    return res


_AR_COMMIT = re.compile(r"Atlas-reporter commit [0-9a-f]{7}")


def atlas_reporter_evidence(draft: Path) -> list[str]:
    """A warning when a new-term request for an atlas not on CAP is being
    drafted without its Atlas-reporter evidence (issue #119): no
    annotation-check verdict in the dossier whose versions cite an
    Atlas-reporter commit. Requests already filed or done are left alone:
    nothing can be done about them now. Never blocks: a CL-change ticket,
    or a draft started before the evidence, can be legitimate."""
    from cap_tracking import atlas_reporter, evidence, findings_store, records

    if not draft.name.endswith("_ntr.md"):
        return []
    row_id = draft.name[: -len("_ntr.md")]
    root = draft.parents[3]          # reports/{atlas}/cl_term_requests/{file}
    data = root / "data"
    item = records.load_all("work_item", data).get(row_id)
    if not item:
        return []
    pop = records.load_all("population", data).get(item["population_id"], {})
    if pop.get("atlas_id") not in atlas_reporter.SOURCES:
        return []
    row = findings_store.get_row(row_id, data, data / "decisions.jsonl", root / "reports")
    if row["github_issue_status"] in ("filed", "done"):
        return []
    dossier = evidence.evidence_path(row, root / "reports")
    if dossier.exists() and any(v.step == "annotation-check" and _AR_COMMIT.search(v.get("versions"))
                                for v in evidence.parse_dossier(dossier.read_text()).verdicts):
        return []
    return [f"{_rel(draft)}: no Atlas-reporter evidence for {row_id} yet (no annotation-check in "
            f"{_rel(dossier)} citing an Atlas-reporter commit). Run the atlas-reporter skill "
            f"(`just atlas-reporter {row_id}`) before this request is filed."]


_generated_result: verify.Result | None = None


def check_generated() -> verify.Result:
    """Is everything derived from the schemas current? Run once per process."""
    global _generated_result
    if _generated_result is None:
        from cap_tracking import generate

        res = verify.Result()
        try:
            stale = generate.stale(generate.expected())
            res.problems += [f"out of date with the schemas: {p.relative_to(generate.REPO)}" for p in stale]
        except generate.SchemaError as e:
            res.problems.append(str(e))
        if res.problems:
            res.problems.append("Run `just generate`. Never edit generated files or GENERATED blocks by hand.")
        _generated_result = res
    return _generated_result


def check_references(decisions_path: Path = DECISIONS) -> verify.Result:
    """Every decision points at a work item that exists, an old row id one
    carries on (`continues`), or a row deliberately retired; every work
    item's population and every population's atlas exist."""
    from cap_tracking import decisions, records

    res = verify.Result()
    data_dir = REPO / "data"
    items = records.load_all("work_item", data_dir)
    pops = records.load_all("population", data_dir)
    atlases = records.load_all("atlas", data_dir)
    continued = {old for item in items.values() for old in (item or {}).get("continues", [])}
    log = decisions.read_all(REPO / decisions_path)
    retired = {d.row_id for d in log if d.get("action") == "retire"}
    known = set(items) | continued | retired | set(RETIRED_FINDINGS)
    for d in log:
        if d.action == "review_cl_change":
            # About a CL term, not a work item (`just cl-review`).
            if not re.fullmatch(r"CL:\d{7}", d.row_id):
                res.problems.append(f"{decisions_path}:{d.line}: a review_cl_change decision's row_id must be "
                                    f"the CL id it reviewed, not {d.row_id!r}")
            continue
        if d.row_id and d.row_id not in known:
            res.problems.append(f"{decisions_path}:{d.line}: decision for {d.row_id!r}, which is no work item")
    for wid, item in items.items():
        if (item or {}).get("population_id") not in pops:
            res.problems.append(f"data/work_items/{wid}.yaml: population {(item or {}).get('population_id')!r} doesn't exist")
    for pid, pop in pops.items():
        if (pop or {}).get("atlas_id") not in atlases:
            res.problems.append(f"data/populations/{pid}.yaml: atlas {(pop or {}).get('atlas_id')!r} doesn't exist")
    return res


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=True).stdout


def base_text(path: Path, ref: str) -> str | None:
    """A file's content at a git ref (":" for the index), or None if it didn't exist there."""
    try:
        return git("show", f"{ref}:{path.as_posix()}")
    except subprocess.CalledProcessError:
        return None


def check_append_only(ref: str, new_text: str | None = None, path: Path = DECISIONS) -> tuple[verify.Result, int]:
    """decisions.jsonl must start with exactly its lines at `ref`; new lines go at the end.

    Returns the result and the first new line number (1-based), so only new
    lines need fact checks.
    """
    old = base_text(path, ref)
    new = new_text if new_text is not None else (REPO / path).read_text()
    return append_only(old, new, path)


def append_only(old: str | None, new: str, path: Path = DECISIONS) -> tuple[verify.Result, int]:
    """check_append_only against old text in hand (None: the file is new)."""
    res = verify.Result()
    if old is None:
        return res, 1
    old_lines, new_lines = old.splitlines(), new.splitlines()
    for n, line in enumerate(old_lines, 1):
        if n > len(new_lines):
            res.problems.append(f"{path}: line {n} and after were removed; the log is append-only")
            break
        if new_lines[n - 1] != line:
            res.problems.append(f"{path}:{n}: an existing decision was changed; the log is append-only. "
                                f"Record a new decision instead.")
            break
    return res, len(old_lines) + 1


def merging() -> bool:
    """Is a merge being committed (git has a MERGE_HEAD)?"""
    try:
        git("rev-parse", "-q", "--verify", "MERGE_HEAD")
        return True
    except subprocess.CalledProcessError:
        return False


def _is_new(line: int, new: int | set[int]) -> bool:
    """Is this decisions.jsonl line one of the new ones: from line `new` on,
    or in the set `new`?"""
    return line in new if isinstance(new, set) else line >= new


def keeps_in_order(old: str | None, new: str, path: Path = DECISIONS) -> tuple[verify.Result, set[int]]:
    """decisions.jsonl after a branch merged in its base: every line of the
    old log must still be there, unchanged and in the same order. New lines
    may sit before, between or after them, as git's union merge leaves them
    when a branch merges main in (its own lines first).

    Returns the result and the new lines' numbers (1-based), for fact checks.
    """
    res = verify.Result()
    new_lines = new.splitlines()
    if old is None:
        return res, set(range(1, len(new_lines) + 1))
    old_lines, j, added = old.splitlines(), 0, set()
    for n, line in enumerate(new_lines, 1):
        if j < len(old_lines) and line == old_lines[j]:
            j += 1
        else:
            added.add(n)
    if j < len(old_lines):
        res.problems.append(f"{path}: line {j + 1} of the base log is missing or changed; the log is "
                            "append-only. Record a new decision instead.")
    return res, added


def check_merge_append_only(refs: tuple[str, ...] = ("HEAD", "MERGE_HEAD"), new_text: str | None = None,
                            path: Path = DECISIONS) -> tuple[verify.Result, int]:
    """For a merge of two append-only logs: every line from each side must still
    be there, unchanged and in the same order (the two sides' new lines may
    interleave, nothing may be lost or altered). Returns the result and the
    first line that differs from the first ref, for fact checks."""
    res = verify.Result()
    new_lines = (new_text if new_text is not None else (REPO / path).read_text()).splitlines()
    first_new = len(new_lines) + 1
    for i, ref in enumerate(refs):
        old = base_text(path, ref)
        if old is None:
            continue
        old_lines, j = old.splitlines(), 0
        for line in new_lines:
            if j < len(old_lines) and line == old_lines[j]:
                j += 1
        if j < len(old_lines):
            res.problems.append(f"{path}: line {j + 1} of {ref}'s log is missing or changed after the merge; "
                                "a merge must keep every decision from both sides")
        if i == 0:
            same = next((n for n, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b), min(len(old_lines), len(new_lines)))
            first_new = same + 1
    return res, first_new


def all_files() -> list[Path]:
    """Every tracked or new tracker file this checks."""
    files = git("ls-files", "--cached", "--others", "--exclude-standard").splitlines()
    return [Path(f) for f in files if kind(Path(f))]


def merge_base(ref: str) -> str:
    """Where this branch forked from `ref`. The ref's own tip is the wrong
    baseline: commits made on it since the fork would read as changes of ours,
    and decisions.jsonl, which only ever grows at the end, would look rewritten
    when it is the other side that appended. Falls back to the ref itself when
    there is no common commit (unrelated histories, a shallow clone)."""
    try:
        return git("merge-base", ref, "HEAD").strip() or ref
    except subprocess.CalledProcessError:
        return ref


def changed_files(since: str) -> list[Path]:
    """Files changed between `since` and the working tree that this checks (deleted ones dropped)."""
    files = git("diff", "--name-only", "--diff-filter=d", since).splitlines()
    files += git("ls-files", "--others", "--exclude-standard").splitlines()
    return [Path(f) for f in dict.fromkeys(files) if kind(Path(f)) and (REPO / f).exists()]


def staged_files() -> list[Path]:
    files = git("diff", "--cached", "--name-only", "--diff-filter=d").splitlines()
    return [Path(f) for f in files if kind(Path(f))]


def partly_staged(paths: list[Path]) -> verify.Result:
    """The checks read files from disk. For a commit that is only right when
    each staged file on disk is exactly what is staged, so a file with
    unstaged edits as well is stopped rather than checked against the wrong
    content."""
    res = verify.Result()
    unstaged = set(git("diff", "--name-only").splitlines())
    for p in paths:
        if p.as_posix() in unstaged:
            res.problems.append(f"{p}: has unstaged changes as well as staged ones, so the checks can't tell "
                                "what is being committed. Stage them (git add) or stash them, then commit again.")
    return res


def run_checks(paths: list[Path], facts: bool = True, since: str | None = None,
               whole_repo: bool = True, ols: verify.Ols | None = None,
               interleave: bool = False) -> Report:
    """Check these files. With `since`, decisions.jsonl must be append-only
    against that ref and only its new lines get fact checks. New lines must
    come at the end, unless `interleave`: then they may sit between the
    ref's lines (a branch that merged its base in), as long as every line of
    the ref's is still there, unchanged and in order."""
    report = Report()
    ols = ols or verify.Ols()
    decisions_from = None
    if since == "HEAD" and DECISIONS in paths and merging():
        res, decisions_from = check_merge_append_only()
        report.add(str(DECISIONS), res)
    elif since and DECISIONS in paths and interleave:
        res, decisions_from = keeps_in_order(base_text(DECISIONS, since), (REPO / DECISIONS).read_text())
        report.add(str(DECISIONS), res)
    elif since and DECISIONS in paths:
        res, decisions_from = check_append_only(since)
        report.add(str(DECISIONS), res)
    elif DECISIONS in paths:
        decisions_from = 1  # no base to compare with: check every line
    for p in paths:
        report.checked += 1
        report.add(str(p), check_file(p, ols, facts=facts, decisions_from=decisions_from if p == DECISIONS else None))
    if whole_repo:
        report.add(str(DECISIONS), check_references())
    return report


def main(args) -> int:
    if args.all or not (args.staged or args.since or args.paths):
        paths, since = all_files(), None
    elif args.staged:
        paths, since = staged_files(), "HEAD"
    elif args.since:
        since = merge_base(args.since)
        paths = changed_files(since)
    else:
        paths, since = [_rel(Path(p)) for p in args.paths], None
    # A branch is compared with where it forked from its base (--since, as
    # CI does): if it has merged the base in, git's union merge put its own
    # decisions before the base's, so new lines may sit between old ones.
    # A commit (--staged) still appends at the end.
    report = run_checks(paths, facts=not args.no_facts, since=since, whole_repo=not args.paths,
                        interleave=bool(args.since))
    if args.staged:
        report.add("staged files", partly_staged(paths))
    print(report.github_annotations() if args.github else report.text())
    if args.github:
        print(f"{report.checked} files checked: {report.n_problems} problems, {report.n_warnings} warnings.")
    if args.summary:
        with open(args.summary, "a") as f:
            f.write(report.markdown(args.title))
    return 0 if args.warn_only or not report.n_problems else 1
