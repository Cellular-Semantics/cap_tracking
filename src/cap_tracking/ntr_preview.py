"""
Render a drafted CL new term request markdown file as paste-ready issue text
for obophenotype/cell-ontology. Adapted from evidencell's `cl_post.py`.

This repo never posts to GitHub. The curator copies the printed title and
body into a new CL issue by hand, then records the result with
`just mark-ntr-filed ROW_ID ISSUE_URL [PR_URL] --who NAME`.

Usage:
    python -m cap_tracking.ntr_preview {ntr_md_file}
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CL_REPO = "obophenotype/cell-ontology"
ISSUE_LABEL = "new term request"

ISSUE_URL_RE = re.compile(
    r"^https://github\.com/obophenotype/cell-ontology/issues/\d+$"
)
PR_URL_RE = re.compile(
    r"^https://github\.com/obophenotype/cell-ontology/pull/\d+$"
)


_THEMATIC_BREAK_RE = re.compile(r"^(-{3,}|\*{3,}|_{3,})$")


def unwrap_paragraphs(text: str) -> str:
    """Collapse hard-wrapped prose into single flowing lines.

    GitHub renders a bare `\\n` inside an issue body as a literal `<br>`
    (unlike CommonMark's soft-break-as-space), so a paragraph manually
    wrapped across multiple lines for source-file readability renders as a
    choppy column of forced short lines instead of flowing text.

    Only multi-line *prose* bodies get reflowed. Left untouched: blank lines
    (block boundaries), `**bold label**` lines (kept on their own line, same
    as the template's label-then-answer layout), bullet list items (one line
    each), and standalone thematic-break lines (`---`) — joining any of
    these into the surrounding text would change the rendered structure, not
    just the wrapping.
    """
    output: list[str] = []
    buffer: list[str] = []

    def flush() -> None:
        if not buffer:
            return
        if all(line.lstrip().startswith("- ") for line in buffer):
            output.extend(buffer)
        else:
            output.append(" ".join(line.strip() for line in buffer))
        buffer.clear()

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            flush()
            output.append("")
        elif _THEMATIC_BREAK_RE.match(stripped):
            flush()
            output.append(line)
        elif stripped.startswith("**"):
            flush()
            output.append(line)
        else:
            buffer.append(line)
    flush()

    return "\n".join(output)


def split_title_body(md_text: str) -> tuple[str, str]:
    """
    First top-level `# Title` line becomes the issue title (without the `# `).
    Everything after that line is the body. Title MUST be on the first
    non-blank line; otherwise the file is rejected as malformed.
    """
    lines = md_text.splitlines()
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        if not line.startswith("# "):
            raise ValueError(
                f"NTR file must start with a '# Title' heading; first non-blank line was: {line!r}"
            )
        title = line[2:].strip()
        body = "\n".join(lines[i + 1 :]).lstrip("\n")
        return title, body
    raise ValueError("NTR file is empty.")


def preview(ntr_path: Path) -> int:
    if not ntr_path.is_file():
        print(f"ERROR: file not found: {ntr_path}", file=sys.stderr)
        return 2

    title, body = split_title_body(ntr_path.read_text())
    body = unwrap_paragraphs(body)

    print(f"Post by hand at: https://github.com/{CL_REPO}/issues/new")
    print(f"Label:  {ISSUE_LABEL}")
    print(f"Title:  {title}")
    print("Body:")
    print("─" * 60)
    print(body)
    print("─" * 60)
    print()
    print(
        "After posting, record it with: "
        f"just mark-ntr-filed {row_id_from_ntr_path(ntr_path)} ISSUE_URL [PR_URL] --who \"<your name>\""
    )
    return 0


def row_id_from_ntr_path(ntr_path: Path) -> str:
    name = ntr_path.name
    if not name.endswith("_ntr.md"):
        raise ValueError(f"Expected an NTR filename ending in '_ntr.md', got: {name!r}")
    return name[: -len("_ntr.md")]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ntr_path", type=Path, help="Path to NTR markdown file")
    args = parser.parse_args(argv)
    return preview(args.ntr_path)


if __name__ == "__main__":
    sys.exit(main())
