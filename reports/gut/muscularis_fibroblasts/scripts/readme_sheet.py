"""Write README.md into the workbook's first sheet; the markdown table becomes a bordered Excel table."""
import sys, re, openpyxl
from openpyxl.styles import Border, Side, Font, Alignment, PatternFill

xlsx, md = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(xlsx)
if "README" in wb.sheetnames:
    del wb["README"]
ws = wb.create_sheet("README", 0)
thin = Side(style="thin"); box = Border(left=thin, right=thin, top=thin, bottom=thin)
r = 0; header_done = False
for line in open(md).read().splitlines():
    if line.startswith("|"):
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue  # markdown separator row
        r += 1
        for j, v in enumerate(cells, 1):
            c = ws.cell(r, j, v.replace("**", ""))
            c.border = box
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if not header_done:
                c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="D9E1F2")
        header_done = True
    else:
        r += 1
        ws.cell(r, 1, line)
ws.column_dimensions["A"].width = 6
ws.column_dimensions["B"].width = 75
ws.column_dimensions["C"].width = 55
# sheet order: README, comparisons, then numbered sheets in order (1, 1b, 2, 3a, ... 6)
def sheet_key(ws):
    if ws.title == "README":
        return (0, 0, "", 0)
    if ws.title == "comparisons":
        return (1, 0, "", 0)
    m = re.match(r"(\d+)([a-z]?)\s", ws.title)
    return (2, int(m.group(1)), m.group(2), 0) if m else (3, 0, "", 0)
wb._sheets.sort(key=sheet_key)  # stable sort keeps the order within each number
wb.active = 0
wb.save(xlsx)
