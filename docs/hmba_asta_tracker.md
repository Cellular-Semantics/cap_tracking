# HMBA ASTA tracker project

Instructions for the HMBA ASTA query tracker. Moved here from `CLAUDE.md`,
which now covers the CAP findings work and points here.

## Files
- `data/HMBA_ASTA_query_tracker.xlsx`: tracker. Sheets: Query Plan, Run Log, Templates, Lists, Dashboard.
- `asta_runs/<region>/<species>/<tier>/`: raw ASTA outputs, named by Run ID (`<QueryID>-R<n>`).
  Asta web reports: Asta's own Markdown export as `<QueryID>-R<n>.md` (run header prepended,
  report body unedited) plus the PDF export as `<QueryID>-R<n>.pdf`. Do not make text copies
  by converting the PDF; the extraction is unreadable.
- `run_asta.py`: looks up a Query ID's text and run number in the tracker and saves the output
  with a header. The ASTA key only reaches Semantic Scholar search tools (no report API), so
  full reports are run on the Asta website.

## Tracker rules
- Edit with openpyxl, never pandas to_excel (it destroys formatting and formulas).
- Load without data_only=True when saving.
- Only write to yellow input cells. Never overwrite grey formula cells
  (Query Plan I, K, O; Run Log A, C, D, E, F; whole Dashboard).
- Run Log: write Query ID (B), Run # (G), Date (H), Run by (I), Output path (J),
  species drift (K), markers (L), datasets/accessions (M), Review status (O) = "Not reviewed".
- Run # = existing Run Log rows for that Query ID + 1.
- Append to the first empty Run Log row (first row where column B is blank).
- Query text comes from Query Plan column O (do not retype it).
- After saving, recalculate (LibreOffice recalc) and confirm there are no formula errors.
  Keep the recalculated file as the tracker: openpyxl drops cached formula values, and
  `run_asta.py` reads the cached query text in Query Plan column O.

## Extraction rules
- Raw output is saved first, unedited, with query text, date and run number at the top
  (for Asta web reports, prepended to the Markdown export). Run Log column J points to the
  output file.
- Markers: only what the output states. Label each as protein / transcript / transgene
  and give the anatomical context. If not stated, write "context not stated".
- Accessions: copy exactly as cited. Never infer or complete an accession.
- Do not mark anything "Checked vs primary papers" or beyond. That is for a human.
- Flag species drift (rat, human or primate in a mouse run, and vice versa).

## CAP data pulls
- Before pulling any data for a specific CAP (celltype.info) dataset, run the
  `cap-current-dataset` skill on its link or ID first. That covers `cap-degs`,
  `cap-gene-expression`, `cap-feedback`, `remote-h5ad-obs` and any `cap_sc_client` or
  GraphQL query. CAP republishes atlases under new project, dataset and label IDs, and
  old links keep working without warning.
- If the link isn't current (superseded, needs a choice, or not found), report the old
  and new IDs and stop. The user decides which version to query; don't switch silently.
- Match labels across versions by labelset and label name, never by label ID.
