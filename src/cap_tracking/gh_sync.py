"""Read-only sync of a filed issue's actual GitHub state (open/closed) and,
once resolved, the PR that closed it. Never posts or modifies anything on
GitHub — only `gh api graphql` reads.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys

from cap_tracking.generated import vocab


_ISSUE_URL_RE = re.compile(
    r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/]+)/issues/(?P<number>\d+)$"
)

_QUERY = """
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      state
      stateReason
      closedByPullRequestsReferences(first: 5) {
        nodes { number url state merged }
      }
    }
  }
}
"""


def parse_issue_url(url: str) -> tuple[str, str, int]:
    m = _ISSUE_URL_RE.match(url.strip())
    if not m:
        raise ValueError(f"Not a recognizable GitHub issue URL: {url!r}")
    return m["owner"], m["repo"], int(m["number"])


def fetch_issue_state(github_ticket: str) -> dict:
    """Returns {"github_issue_state": "open"|"closed", "github_issue_close_reason":
    "completed"|"not_planned"|"duplicate"|"" (only for a closed issue), "closing_pr": url-or-""}."""
    owner, repo, number = parse_issue_url(github_ticket)

    cmd = [
        "gh", "api", "graphql",
        "-f", f"query={_QUERY}",
        "-f", f"owner={owner}",
        "-f", f"name={repo}",
        "-F", f"number={number}",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR checking {github_ticket}: {result.stderr.strip()}", file=sys.stderr)
        return {}

    data = json.loads(result.stdout)
    issue = data["data"]["repository"]["issue"]
    state = issue["state"].lower()  # "OPEN" / "CLOSED" -> "open" / "closed"
    # GitHub's stateReason: COMPLETED / NOT_PLANNED / DUPLICATE (REOPENED on a reopened, open issue).
    reason = (issue.get("stateReason") or "").lower() if state == "closed" else ""
    if reason not in vocab.GITHUB_ISSUE_CLOSE_REASON:
        reason = ""

    closing_pr = ""
    for pr in issue["closedByPullRequestsReferences"]["nodes"]:
        if pr.get("merged"):
            closing_pr = pr["url"]
            break
    else:
        nodes = issue["closedByPullRequestsReferences"]["nodes"]
        if nodes:
            closing_pr = nodes[0]["url"]

    return {"github_issue_state": state, "github_issue_close_reason": reason, "closing_pr": closing_pr}
