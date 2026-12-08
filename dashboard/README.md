# Dashboard (prototype)

A live view over the tracker's records (`data/work_items/`, `data/populations/`,
`data/atlases/`) + `data/decisions.jsonl` —
a work queue (what needs doing, grouped by who needs to do it and whether
it's a CAP edit or a CL new-term request) and a progress view. Built with
[Streamlit](https://streamlit.io).

It's a prototype on top of the new, typed store described in
[`../docs/findings_and_decisions.md`](../docs/findings_and_decisions.md) —
not yet the team's primary tool, and not yet wired into `just`.

## Launch it

```sh
cd cap_tracking   # repo root
uv run --with streamlit streamlit run dashboard/app.py
```

This installs Streamlit into a throwaway environment on each run (a few
seconds' delay) rather than adding it as a project dependency, since the
dashboard isn't part of the day-to-day CLI yet.

It opens your browser automatically at `http://localhost:8501`. `Ctrl+C` in
that terminal stops it.

### If the page won't load (macOS)

If the terminal shows the server started (`Uvicorn server started on
:::8501`) but the browser can't connect, or shows a "connection reset"
error, Streamlit defaulted to binding the IPv6 wildcard address, which can
be unreachable at `127.0.0.1` on some Mac network setups (notably behind a
corporate VPN). Force IPv4 explicitly instead:

```sh
uv run --with streamlit streamlit run dashboard/app.py --server.address 127.0.0.1
```

## Sharing it

It runs locally and reads your own checkout's files directly — there's no
built-in way to share a link. Pick one:

- **Same network only**: `--server.address 0.0.0.0` instead, then share the
  "Network URL" Streamlit prints. Only reaches someone on the same
  network/VPN, and only while your machine stays on, connected, and running
  that command.
- **A temporary public tunnel**, e.g.
  [cloudflared](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/do-more-with-tunnels/trycloudflare/):
  `cloudflared tunnel --url http://127.0.0.1:8501` gives a link that works
  from anywhere, dies when you close the tunnel, and isn't access-controlled
  beyond "whoever has the link."
- **Proper hosting** (Streamlit Community Cloud, or internal infrastructure)
  — needs `data/` (work items, populations, atlases, decisions) committed
  somewhere the hosting can read, which is a bigger step than running this
  locally.

## What it reads, and how it stays current

- `data/work_items/` and `data/populations/` — one row per work item, with its
  population's cached CAP facts (mapping, markers, cell counts, community
  feedback) and GitHub issue state, refreshed by `just sync-cap`.
- `data/atlases/` — each atlas and its CAP versions.
- `data/decisions.jsonl` — an append-only log of who decided what and why,
  written by `mark-cap-done`, `mark-ntr-filed`, `review-proposals`, etc.

It only reads, with one exception: in a row's Details you can assign it
(take it, hand it on, let it go). That appends an `assign`/`unassign`
decision to `data/decisions.jsonl` through the same checks as
`just assign`; commit and push it to share it. Nothing else here writes. Status (To do /
Waiting / Done) is computed fresh every time the page loads, never stored.
If two curators are both working against the same repo, `git pull` before
checking the dashboard to see each other's committed changes — the
in-app "How this tracker works" panel covers this in more detail. The
dashboard checks this itself on load (one `git ls-remote` against this
checkout's upstream, cached 60s) and shows a banner if you're behind, rather
than relying on remembering to pull.

## Files

- `queue_data.py` — all the data logic (reads the store, builds the To
  do/Waiting/Done queue, computed from `cap_tracking.findings_store` the
  same way `cap_note.py` etc. do). No Streamlit import; this is where the
  logic lives if it's ever reused elsewhere.
- `app.py` — the Streamlit page itself: layout, filters, and rendering only.
