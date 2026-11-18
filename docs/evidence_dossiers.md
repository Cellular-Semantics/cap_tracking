# Evidence dossiers

Each finding that is investigated gets one file:

```
reports/{atlas-slug}/evidence/{row_id}.md
```

It holds everything learned about the row, one section per investigation
step, so that each step builds on the ones before. The tracker records *what*
to do; the dossier records *why*.

## Starting one

```sh
just gen-evidence ROW_ID
```

This writes a header with the row as the tracker records it (mapping, class,
markers, rationale, notes). It reads the tracker and never writes it, and it
never overwrites an existing dossier.

## Sections

Steps append a section each, newest last:

````markdown
## mapping-check — 2026-11-18

What was done and found, for people: what the label was taken to mean, the
searches run, the candidates and why each was rejected, how this compares
with the tracker's own class and proposal.

```verdict
step: mapping-check
date: 2026-11-18
verdict: under-specific; CL:0009113 T follicular regulatory cell sits under
  the current CL:0000815 regulatory T cell
confidence: med — lexical and semantic search agree; markers not checked
assumptions: annotation taken at face value
next: stop — label sound on its face; CAP edit
term: CL:0009113 T follicular regulatory cell
class: under-specific
data: none (ontology queries only)
versions: onto-mapping 0.5.0 (onto-query 0.4.0); OLS4 MCP llama-embed-nemotron-8b_pca512
```
````

The `verdict` block is the only part a program reads. Rules:

| Key | Required | Content |
|---|---|---|
| `step` | yes | `triage`, `mapping-check`, `annotation-check` or `literature-check` |
| `date` | yes | `YYYY-MM-DD` |
| `verdict` | yes | The conclusion, in a sentence |
| `confidence` | yes | Starts with `low`, `med` or `high`, then why |
| `assumptions` | yes | What was taken on trust, e.g. `annotation taken at face value`; `none` if nothing |
| `next` | yes | `stop` or the next step's name, then `—` and the reason |
| `data` | no | Paths to raw outputs under `reports/{atlas}/raw/{row_id}/` |
| `versions` | no | Plugin, package and model versions that produced the result |
| other keys | no | Allowed and kept, e.g. `term`, `class` |

A value can continue on following lines indented by two spaces.

Earlier sections are not edited when a later step disagrees. The later
section says what it overturns, and its verdict is the one that counts.

## Reading them

```sh
just evidence             # every dossier: latest step, next step, verdict
just evidence ROW_ID      # every verdict for one row
just evidence --check     # validate the verdict blocks; exit 1 on problems
```

## Raw data

Raw outputs (DE tables, expression, obs extracts) go under
`reports/{atlas}/raw/{row_id}/`, which is gitignored, and are named in the
`data` key. Dossiers themselves are committed.
