---
name: cap-current-dataset
description: Check that a CAP (celltype.info) dataset or label link points at the current published version before pulling any data from it. CAP republishes atlases under new project, dataset and label IDs, and old links keep working silently, so data pulled from them is out of date. Run this first, before cap-degs, cap-gene-expression, cap-feedback, cap-datasets follow-ups, remote-h5ad-obs or any cap_sc_client / GraphQL query on a specific dataset, and whenever a celltype.info link comes from a report, an Asta output, a paper or the tracker's cap_url column, even if the user only says "pull the DEGs for this link" or "check expression in dataset 3400".
---

# cap-current-dataset

CAP stores each published version of a project as a separate copy with its own
project, dataset and label IDs. When an atlas is republished, links to the old
copy still open and still return data, with no warning. A DE table, expression
check or feedback read from them describes a version the curators have moved
on from. Example: the gut atlas link `project/1030/dataset/3400` (v4.0) was
replaced by `project/1070/dataset/3548` (v5.0), and the label
Contractile Pericytes went from 895707 to 952181.

So before querying CAP for a specific dataset, confirm the ID is current.

## Command

From the repo root, with one or more links or bare dataset IDs:

```sh
uv run python .claude/skills/cap-current-dataset/scripts/resolve_dataset.py \
    https://celltype.info/project/1030/dataset/3400/label/895707
```

Add `--json` for machine-readable output (for example to check many tracker
rows). It's read-only and needs network access to celltype.info. Each dataset
checked opens a CAP session, so a link with several candidates takes ~10-30 s.
Requests are serial; don't run several copies at once against the public endpoint.

## How it decides

It opens the dataset in the link, then searches CAP for its title. CAP's search
lists only current copies, so a superseded dataset is missing from its own
search. A candidate is only accepted as the same atlas if it has the same title
**and** either the same description or ≥80% of the same label names. This stops
a generic title from matching an unrelated atlas. A label in the link is matched
to the new copy **by labelset and label name**; label IDs never carry over.

## What to do with each result

The user has chosen: **report and stop** for anything that isn't current. Don't
silently switch to the new ID and carry on. They decide which version a finding
should use, because tracker findings may deliberately cite the version that was
current at the time.

- **CURRENT** → go ahead with the requested skill or query, using the IDs as given.
- **SUPERSEDED** → stop. Report the old and new project/dataset IDs and versions,
  the mapped label (new ID, ontology term, cell count, and any change flagged)
  and the current link. Ask which one to query.
- **NEEDS A CHOICE** → the dataset isn't listed and no current copy has the same
  title (titles do change: "Stromal Lineage" became "Stroma"). Show the
  candidates with their label overlap and description match. The best is usually
  obvious (e.g. 0.97 overlap, same description), but say so and let the user pick.
- **NOT FOUND** → stop. The dataset may be unpublished, private or withdrawn.
  Say so; don't guess at a replacement.
- **ERROR** → report the message. A login or permission error means the dataset
  isn't public; don't try to authenticate.

Once the user picks a dataset, pass its full current URL (from `current link`)
to the downstream skill. The cap-tools skills need the full URL, not a bare ID.

## Reporting

Keep it short and lead with the verdict, for example:

> The link is out of date. Dataset 3400 (project 1030, v4.0) was replaced by
> dataset 3548 (project 1070, v5.0). Your label 895707 "Contractile Pericytes"
> is label 952181 there, with the same ontology term (CL:0000669) and cell count
> (1,313). Current link: https://celltype.info/project/1070/dataset/3548/label/952181.
> Which version should I pull the DEGs from?

If the user then picks the old version, that's a valid choice (e.g. to reproduce
what a finding was based on). Note the version in the output.

## Limits

- The "search shows only current copies" rule comes from one republished atlas
  (HGCA gut, Nov 2026). If a result looks wrong, check by hand at
  celltype.info/search/datasets.
- A changed title is never auto-confirmed. That's deliberate, not a bug.
- It compares labels by name. A label renamed between versions shows as "no
  label named …"; look for it in the new dataset by ontology term.
