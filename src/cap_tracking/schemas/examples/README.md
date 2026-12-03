# Examples: old findings converted to Population/WorkItem

Hand-converted from three of the old tracker's finding files (retired 2026-12-03), to show what the
migration will produce. Not live data: nothing reads these, and the source
files are unchanged. `tests/test_schema_examples.py` validates them against
`population.yaml`/`work_item.yaml` so they can't drift from the schema.

| Source | Shows |
|---|---|
| `039_retina_db5` | A mapping fix; the same label in two datasets, with the same comment filed on each |
| `055_kidney_vsmc-ren-vsmc-ren` | A legitimate bundle (Q12): one set of cells under two labelsets, with `bundle_reason` |
| `080_human-reproductive-system-cell-atlas_stromal-cell-of-endometrial-functionalis` | A new term; label known by name only (no CAP ids yet); NTR filed and merged but not yet in a CL release |

What decides where each old field went:

- **CAP facts** (locators, current term, cells, markers, rationale,
  synonyms, ontology assessment, community feedback) go on each
  `PopulationLabel` -- per label, per dataset, the way CAP holds them.
  The `Population` itself keeps only its id, atlas, labels and, for a
  bundle, why.
- **Our work** (kind, where it was found, what's wrong, what we filed) goes
  to the `WorkItem`.
- **Decisions** (route, accepted term, done) stay in `data/decisions.jsonl`,
  keyed by `work_item_id`. They aren't copied into either file, the same
  way today's finding files don't hold them.

New ids: `atlas_id` is set once per atlas; `population_id` is `pop-` plus
the old row number, so it's stable and carries no label slug;
`work_item_id` keeps the old `row_id`, because dossiers and drafts are
named after it.
