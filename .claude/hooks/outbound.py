"""Which shell commands send something out of the repo: a push, a post to
GitHub, a write to a web service. Used by guard_outbound.py.

CLAUDE.md: never push, never open a PR, never post to GitHub or edit CAP
unless the user's current message asks for it. Those are the only things
Claude does here that can't be undone, so they get a person's yes first.

Reading is never stopped: `git fetch`, `gh pr view`, `gh api` GETs,
GraphQL queries (not mutations), plain `curl` downloads, and anything sent
to this machine (localhost) go through. A command is read as words (shlex), one
piece of a chain (&&, ||, ;, |, newlines) at a time, and inside `bash -c`.
Code that sends from inside a script (Python's urllib, say) isn't seen.
"""

from __future__ import annotations

import re
import shlex

# gh subcommands that change something on GitHub. Anything else (view, list,
# status, diff, checks, checkout, search, auth status...) only reads.
GH_WRITES = {
    "pr": {"create", "merge", "comment", "review", "edit", "close", "reopen", "ready", "lock", "unlock"},
    "issue": {"create", "comment", "edit", "close", "reopen", "delete", "transfer", "lock", "unlock",
              "pin", "unpin", "develop"},
    "release": {"create", "edit", "delete", "upload", "delete-asset"},
    "repo": {"create", "delete", "edit", "fork", "rename", "archive", "unarchive", "sync"},
    "gist": {"create", "edit", "delete"},
    "label": {"create", "edit", "delete", "clone"},
    "workflow": {"run", "enable", "disable"},
    "run": {"rerun", "cancel", "delete"},
    "secret": {"set", "delete"},
    "variable": {"set", "delete"},
    "project": {"create", "edit", "delete", "item-add", "item-edit", "item-delete", "item-create"},
}
# Phrases in the user's latest message that ask for each kind of action
# (guard_outbound.py, when permission prompts are off). Phrases, not single
# words: "check PR 3947" must not allow a push, "work on this issue" must
# not open one, "draft a comment" must not post it. Opening a PR needs a
# push, so asking for a PR allows the push too. A merge is always the
# user's own: it needs their yes to the exact command.
_ARTICLE = r"(?:\s+(?:an?|the|this|that|it|my|our|new|draft))*"
_PR = rf"(?:open|make|create|raise|submit|file){_ARTICLE}\s+(?:pr|prs|pull requests?)\b"
ASKED = {
    "push": rf"\bpush\b|{_PR}",
    "pr create": _PR,
    "merge": r"(?!)",
    "comment": rf"\bpost\b|(?:leave|add|submit|send){_ARTICLE}\s+(?:comment|reply|review)\b|"
               r"\b(?:reply|respond|comment)\s+on\b|\bapprove\b",
    "issue create": rf"(?:open|file|raise|create|make|post){_ARTICLE}\s+(?:issues?|tickets?)\b",
    "edit": rf"\b(?:close|reopen|label|rename|delete|lock|pin){_ARTICLE}\s+(?:issues?|prs?|pull requests?|#\d+)",
    "send": r"\b(?:post|send|publish|upload|submit)\b",
}
GH_KIND = {"pr create": "pr create", "pr merge": "merge", "pr comment": "comment", "pr review": "comment",
           "issue create": "issue create", "issue comment": "comment"}

GH_API_FIELDS = {"-f", "-F", "--field", "--raw-field", "--input"}
CURL_SENDS = {"-d", "--data", "--data-raw", "--data-binary", "--data-urlencode", "--data-ascii",
              "-F", "--form", "--form-string", "-T", "--upload-file", "--json"}
WGET_SENDS = {"--post-data", "--post-file", "--body-data", "--body-file", "--method"}
READ_METHODS = {"GET", "HEAD", "OPTIONS"}
SHELLS = {"bash", "sh", "zsh"}

LOCAL = re.compile(r"^(https?://)?(localhost|127\.0\.0\.1|\[::1\]|0\.0\.0\.0)([:/]|$)")


def _graphql_read(words: list[str]) -> bool:
    """A GraphQL request (sent as a POST) that only reads: a query, not a
    mutation. GitHub's and CAP's GraphQL APIs are read this way."""
    to_graphql = any(w == "graphql" or w.rstrip("/").endswith("/graphql") for w in words)
    return to_graphql and not any("mutation" in w for w in words)


SEPARATORS = re.compile(r"&&|\|\||[;|\n&]")
ENV_ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")


def _words(piece: str) -> list[str]:
    try:
        return shlex.split(piece, comments=True)
    except ValueError:  # unbalanced quotes: fall back to plain splitting
        return piece.split()


def _pieces(command: str) -> list[list[str]]:
    """The simple commands in a chain, as words, with leading VAR=x, sudo,
    env, time and command dropped. Separators inside quotes are kept, so a
    commit message with '&&' in it isn't split."""
    out, buf, quote = [], "", None
    i = 0
    while i < len(command):
        ch = command[i]
        if quote:
            buf += ch
            if ch == quote:
                quote = None
            elif ch == "\\" and quote == '"' and i + 1 < len(command):
                buf += command[i + 1]
                i += 1
        elif ch in "'\"":
            quote = ch
            buf += ch
        elif SEPARATORS.match(command, i):
            sep = SEPARATORS.match(command, i).group()
            out.append(buf)
            buf = ""
            i += len(sep)
            continue
        else:
            buf += ch
        i += 1
    out.append(buf)
    result = []
    for piece in out:
        words = _words(piece)
        while words and (ENV_ASSIGN.match(words[0]) or words[0] in {"sudo", "env", "time", "command", "exec", "nohup"}):
            words = words[1:]
        if words:
            result.append(words)
    return result


def _option_value(words: list[str], names: set[str]) -> str | None:
    """The value of the first of these options (-X POST, -XPOST, --method=POST)."""
    for i, w in enumerate(words):
        for n in names:
            if w == n and i + 1 < len(words):
                return words[i + 1]
            if n.startswith("--") and w.startswith(n + "="):
                return w.split("=", 1)[1]
            if not n.startswith("--") and w.startswith(n) and len(w) > len(n):
                return w[len(n):]
    return None


def _git(words: list[str]) -> tuple[str, str] | None:
    rest = words[1:]
    while rest and rest[0].startswith("-"):
        rest = rest[2:] if rest[0] in {"-C", "-c", "--git-dir", "--work-tree"} else rest[1:]
    if rest and rest[0] == "push":
        return "git push: sends commits to a remote", "push"
    return None


def _gh(words: list[str]) -> tuple[str, str] | None:
    rest = [w for w in words[1:]]
    # Global flags before the subcommand, e.g. gh --repo x pr create.
    while rest and rest[0].startswith("-"):
        rest = rest[2:] if rest[0] in {"-R", "--repo"} else rest[1:]
    if not rest:
        return None
    group = rest[0]
    if group == "api":
        if _graphql_read(rest):
            return None
        method = _option_value(rest, {"-X", "--method"})
        if method:
            return None if method.upper() in READ_METHODS else (f"gh api {method.upper()}: writes to GitHub", "send")
        if any(w in GH_API_FIELDS or any(w.startswith(f + "=") for f in GH_API_FIELDS if f.startswith("--"))
               for w in rest):
            return "gh api with fields: sends a POST to GitHub", "send"
        return None
    sub = rest[1] if len(rest) > 1 else ""
    if sub in GH_WRITES.get(group, set()):
        return f"gh {group} {sub}: changes something on GitHub", GH_KIND.get(f"{group} {sub}", "edit")
    return None


def _curl(words: list[str]) -> tuple[str, str] | None:
    if _graphql_read(words) or any(LOCAL.match(w) for w in words[1:]):
        return None
    method = _option_value(words, {"-X", "--request"})
    if method and method.upper() not in READ_METHODS:
        return f"curl {method.upper()}: sends to a web service", "send"
    if any(w in CURL_SENDS or any(w.startswith(f + "=") for f in CURL_SENDS if f.startswith("--"))
           for w in words[1:]):
        return "curl with data: sends to a web service", "send"
    return None


def _wget(words: list[str]) -> tuple[str, str] | None:
    if _graphql_read(words) or any(LOCAL.match(w) for w in words[1:]):
        return None
    method = _option_value(words, {"--method"})
    if method and method.upper() in READ_METHODS:
        return None
    if any(w in WGET_SENDS or any(w.startswith(f + "=") for f in WGET_SENDS) for w in words[1:]):
        return "wget with data: sends to a web service", "send"
    return None


def outbound(command: str, depth: int = 0) -> list[tuple[str, str]]:
    """Each outbound piece of this command: (what it does, in words; its kind
    in ASKED). [] if none."""
    found = []
    for words in _pieces(command):
        prog = words[0].rsplit("/", 1)[-1]
        if prog in SHELLS and depth < 3:
            script = _option_value(words, {"-c"})
            if script is None:
                for i, w in enumerate(words[1:], 1):  # bash -lc "...", bash -l -c "..."
                    if re.fullmatch(r"-[a-z]*c[a-z]*", w) and i + 1 < len(words):
                        script = words[i + 1]
                        break
            if script:
                found += outbound(script, depth + 1)
            continue
        why = {"git": _git, "gh": _gh, "curl": _curl, "wget": _wget}.get(prog, lambda w: None)(words)
        if why:
            found.append(why)
    return found


def asked_for(kind: str, message: str) -> bool:
    """Does the user's message ask for this kind of action?"""
    return bool(re.search(ASKED[kind], message, re.I))
