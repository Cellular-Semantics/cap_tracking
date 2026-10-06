"""Load/save the tracker spreadsheet. The xlsx is the single source of truth."""

from __future__ import annotations

import os
import re
from pathlib import Path

from openpyxl import load_workbook

from cap_tracking.slugify import slug
from cap_tracking.xlsx_export import export_xlsx

DEFAULT_XLSX_PATH = Path("data/findings_tracker.xlsx")
SHEET_NAME = "findings"

_ROW_ID_SEQ_RE = re.compile(r"^(\d+)_")


def load_rows(path: Path = DEFAULT_XLSX_PATH) -> list[dict]:
    wb = load_workbook(path, data_only=True)
    ws = wb[SHEET_NAME] if SHEET_NAME in wb.sheetnames else wb.active
    rows_iter = ws.iter_rows(values_only=True)
    header = [str(h) for h in next(rows_iter)]
    rows = []
    for values in rows_iter:
        if all(v is None for v in values):
            continue
        rows.append({header[i]: ("" if values[i] is None else str(values[i])) for i in range(len(header))})
    return rows


def save_rows(rows: list[dict], path: Path = DEFAULT_XLSX_PATH) -> None:
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    export_xlsx(rows, tmp_path)
    os.replace(tmp_path, path)


def get_row(rows: list[dict], row_id: str) -> dict:
    for row in rows:
        if row["row_id"] == row_id:
            return row
    raise KeyError(f"row_id not found: {row_id!r}")


def update_row(rows: list[dict], row_id: str, **updates: str) -> dict:
    row = get_row(rows, row_id)
    row.update(updates)
    return row


def assign_missing_ids(rows: list[dict]) -> int:
    """Fill blank row_id cells in place. Returns the number of rows newly assigned.

    Existing row_id values are never altered, so filenames already generated
    under reports/ stay valid across repeated runs.
    """
    max_seq = 0
    for row in rows:
        m = _ROW_ID_SEQ_RE.match(row.get("row_id") or "")
        if m:
            max_seq = max(max_seq, int(m.group(1)))

    assigned = 0
    for row in rows:
        if row.get("row_id"):
            continue
        max_seq += 1
        atlas_part = slug(row["atlas"])
        label_part = slug(row["label"])
        row["row_id"] = f"{max_seq:03d}_{atlas_part}_{label_part}"
        assigned += 1
    return assigned
