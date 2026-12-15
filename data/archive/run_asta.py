"""
ARCHIVED (2026-12-15) with the rest of the HMBA ASTA work; see
docs/hmba_asta_tracker.md. Paths below are inside data/archive/.

Run one HMBA Query Plan query against ASTA and save the raw output.

Looks up the query text in the Query Plan sheet (column O) of the tracker,
sends it to the ASTA MCP server declared in .mcp.json, and writes the
response verbatim to:

    data/archive/asta_runs/<region>/<species>/<tier>/<QueryID>-R<run#>.md

with a header carrying the Query ID, query text, date and run number.

Run # = existing Run Log rows for that Query ID + 1 (same rule the tracker
uses). The tracker is only read here, never written; if an output file for
that run number already exists, the previous run hasn't been logged yet and
the script stops rather than overwrite it.

Requires ASTA_API_KEY in the environment.

Usage (from the repo root):
    uv run python data/archive/run_asta.py AMY-M-T1
    uv run python data/archive/run_asta.py AMY-M-T1 --tool snippet_search --limit 20
    uv run python data/archive/run_asta.py AMY-M-T1 --dry-run     # show query + path only
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

import openpyxl

ARCHIVE = Path(__file__).resolve().parent  # data/archive/
REPO = ARCHIVE.parents[1]
sys.path.insert(0, str(REPO / "src"))
from cap_tracking.slugify import slug  # noqa: E402

TRACKER = ARCHIVE / "HMBA_ASTA_query_tracker.xlsx"
RUNS_DIR = ARCHIVE / "asta_runs"
ASTA_MCP_URL = "https://asta-tools.allen.ai/mcp/v1"

FIRST_DATA_ROW = 5
# Query Plan columns (1-based): A id, B region, C species, D tier, O query text
QP_ID, QP_REGION, QP_SPECIES, QP_TIER, QP_QUERY = 1, 2, 3, 4, 15
RL_QUERY_ID = 2  # Run Log column B


def lookup_query(query_id: str) -> dict:
    # data_only=True reads the cached result of the column O formula. Read-only:
    # this workbook object is never saved.
    wb = openpyxl.load_workbook(TRACKER, data_only=True, read_only=True)
    plan = next(
        (
            row
            for row in wb["Query Plan"].iter_rows(min_row=FIRST_DATA_ROW, values_only=True)
            if row[QP_ID - 1] == query_id
        ),
        None,
    )
    if plan is None:
        sys.exit(f"Query ID {query_id!r} not found in Query Plan column A.")
    query_text = plan[QP_QUERY - 1]
    if not query_text:
        sys.exit(
            f"Query Plan column O is empty for {query_id}. If the workbook was "
            "last saved by openpyxl, recalculate it in LibreOffice/Excel first."
        )
    logged = sum(
        1
        for row in wb["Run Log"].iter_rows(min_row=FIRST_DATA_ROW, values_only=True)
        if row[RL_QUERY_ID - 1] == query_id
    )
    wb.close()
    return {
        "region": plan[QP_REGION - 1],
        "species": plan[QP_SPECIES - 1],
        "tier": plan[QP_TIER - 1],
        "query_text": query_text,
        "run_number": logged + 1,
    }


class AstaMCP:
    """Minimal MCP streamable-HTTP client (JSON-RPC over POST, JSON or SSE replies)."""

    def __init__(self, url: str, api_key: str):
        self.url = url
        self.api_key = api_key
        self.session_id: str | None = None
        self._id = 0

    def _post(self, payload: dict) -> dict | None:
        headers = {
            "x-api-key": self.api_key,
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        }
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        req = urllib.request.Request(
            self.url, data=json.dumps(payload).encode(), headers=headers, method="POST"
        )
        with urllib.request.urlopen(req, timeout=600) as resp:
            self.session_id = resp.headers.get("Mcp-Session-Id", self.session_id)
            body = resp.read().decode()
            if "id" not in payload:  # notification: no reply expected
                return None
            if resp.headers.get("Content-Type", "").startswith("text/event-stream"):
                for line in body.splitlines():
                    if line.startswith("data:"):
                        msg = json.loads(line[5:])
                        if msg.get("id") == payload["id"]:
                            return msg
                raise RuntimeError(f"No reply to request {payload['id']} in SSE stream")
            return json.loads(body)

    def request(self, method: str, params: dict) -> dict:
        self._id += 1
        msg = self._post({"jsonrpc": "2.0", "id": self._id, "method": method, "params": params})
        if "error" in msg:
            raise RuntimeError(f"ASTA {method} failed: {msg['error']}")
        return msg["result"]

    def connect(self) -> None:
        self.request(
            "initialize",
            {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "run_asta", "version": "0.1"},
            },
        )
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def call_tool(self, name: str, arguments: dict) -> str:
        result = self.request("tools/call", {"name": name, "arguments": arguments})
        if result.get("isError"):
            raise RuntimeError(f"ASTA tool {name} returned an error: {result.get('content')}")
        # Raw output: every text block exactly as returned, nothing reformatted.
        return "\n".join(c["text"] for c in result.get("content", []) if c.get("type") == "text")


def output_path(info: dict, query_id: str) -> Path:
    return (
        RUNS_DIR
        / slug(info["region"])
        / slug(info["species"])
        / slug(info["tier"])
        / f"{query_id}-R{info['run_number']}.md"
    )


def header(query_id: str, info: dict, run_date: str, tool: str) -> str:
    return (
        f"# ASTA run {query_id}-R{info['run_number']}\n\n"
        f"- Query ID: {query_id}\n"
        f"- Run #: {info['run_number']}\n"
        f"- Date: {run_date}\n"
        f"- ASTA tool: {tool}\n\n"
        f"## Query text\n\n{info['query_text']}\n\n"
        f"## Raw ASTA output (verbatim, unedited)\n\n"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query_id")
    ap.add_argument("--tool", default="snippet_search", help="ASTA MCP tool to call")
    ap.add_argument("--limit", type=int, default=20, help="result limit passed to the tool")
    ap.add_argument("--dry-run", action="store_true", help="print query and output path, call nothing")
    args = ap.parse_args()

    info = lookup_query(args.query_id)
    out = output_path(info, args.query_id)
    if out.exists():
        sys.exit(
            f"{out.relative_to(REPO)} already exists: run {info['run_number']} of "
            f"{args.query_id} is saved but not yet in the Run Log. Log it before running again."
        )

    run_date = date.today().isoformat()
    if args.dry_run:
        print(header(args.query_id, info, run_date, args.tool))
        print(f"Would write: {out.relative_to(REPO)}")
        return

    api_key = os.environ.get("ASTA_API_KEY")
    if not api_key:
        sys.exit("ASTA_API_KEY is not set (see README, 'Literature search (ASTA)').")

    client = AstaMCP(ASTA_MCP_URL, api_key)
    client.connect()
    raw = client.call_tool(args.tool, {"query": info["query_text"], "limit": args.limit})

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(header(args.query_id, info, run_date, args.tool) + raw + "\n", encoding="utf-8")
    print(f"Saved {out.relative_to(REPO)} (run {info['run_number']} of {args.query_id})")


if __name__ == "__main__":
    main()
