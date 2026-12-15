# HMBA ASTA tracker project (archived)

**Archived on 2026-12-15 by Courtney.** The HMBA ASTA work is finished
here. Its files are kept, read-only, under `data/archive/`, and nothing
else in this repo uses them. The rules below are kept for reference, and
apply if the work is ever picked up again.

This is separate from the ASTA literature searches used when drafting CL
new-term requests: those call the ASTA server directly (`.mcp.json`) and
are still in use.

Instructions for the HMBA ASTA query tracker. Moved here from `CLAUDE.md`,
which now covers the CAP findings work and points here.

## Files
All under `data/archive/`:
- `HMBA_ASTA_query_tracker.xlsx`: tracker. Sheets: Query Plan, Run Log, Templates, Lists, Dashboard.
  The output paths in Run Log column J (`asta_runs/...`) are relative to `data/archive/`.
- `asta_runs/<region>/<species>/<tier>/`: raw ASTA outputs, named by Run ID (`<QueryID>-R<n>`).
  Asta web reports: Asta's own Markdown export as `<QueryID>-R<n>.md` (run header prepended,
  report body unedited) plus the PDF export as `<QueryID>-R<n>.pdf`. Do not make text copies
  by converting the PDF; the extraction is unreadable.
  Two PDF exports in `asta_runs/hypothalamus/mouse/1-region/` (`Mouse POA Galanin Neuron
  Atlas.pdf`, `SF-1_Nr5a1 Neurons of the Mouse VMH.pdf`, 2026-12-04) were never logged in the
  Run Log, have no Markdown export and keep Asta's own titles as names.
- `run_asta.py`: looks up a Query ID's text and run number in the tracker and saves the output
  with a header. Run it from the repo root: `uv run python data/archive/run_asta.py <QueryID>`.
  The ASTA key only reaches Semantic Scholar search tools (no report API), so full reports are
  run on the Asta website.
- The Tier 2 mouse amygdala runs (`asta_runs/amygdala/mouse/2-type/`: `AMY-M-01-R1`, `-R2`,
  `AMY-M-02-R1`, 2026-11-10) and the tracker version that logs them (Run Log rows 14-16, and the
  Query Plan revised after checking Tier 2 against Tier 1) came from PR #12, closed unmerged.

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
