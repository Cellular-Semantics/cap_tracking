"""Retrieve all label feedback for the "snRNA-seq of human retina" datasets on CAP (celltype.info)."""
import sys

import pandas as pd
from cap_sc_client import CapClient

SEARCH = "snRNA-seq of human retina"


def feedback_rows(client, dataset_id):
    # CapClient has no public feedback method; feedback is nested in the dataset initial-state query.
    # Read the raw response, as the client's pydantic models drop the author's displayName.
    _client = client._CapClient__client
    response = _client.execute(
        query="",
        operation_name="DatasetInitialStateQuery",
        variables={"datasetId": dataset_id},
    )
    ds = _client.get_data(response)["dataset"]
    for ls in ds["labelsets"]:
        for label in ls["labels"]:
            for fb in label["feedbacks"]:
                expl = fb.get("explanation") or {}
                data = dict(expl.get("data") or {})
                data.pop("__typename", None)
                user = fb.get("user") or {}
                yield {
                    "dataset_id": ds["id"],
                    "dataset": ds["name"],
                    "labelset": ls["name"],
                    "label_id": label["id"],
                    "label": label["name"],
                    "type": expl.get("type"),
                    "score": fb.get("score"),
                    "author": user.get("displayName"),
                    "author_uid": user.get("uid"),
                    "is_updated": fb.get("isUpdated"),
                    "created_at": fb.get("createdAt"),
                    "comment": data.pop("comment", None),
                    "details": data or None,
                }


def main():
    client = CapClient()
    datasets = client.search_datasets(search=SEARCH, limit=50)
    datasets = datasets[datasets["name"].str.startswith(SEARCH + " -")]
    rows = []
    for _, d in datasets.iterrows():
        n = len(rows)
        rows.extend(feedback_rows(client, d["id"]))
        print(f"{d['id']}  {d['name']}: {len(rows) - n} feedback items", file=sys.stderr)
    df = pd.DataFrame(rows)
    out = sys.argv[1] if len(sys.argv) > 1 else "retina_feedback.csv"
    df.to_csv(out, index=False)
    print(f"wrote {len(df)} rows to {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
