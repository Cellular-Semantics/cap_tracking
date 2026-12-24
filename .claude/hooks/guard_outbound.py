"""PreToolUse hook on Bash: a person says yes before anything leaves the repo.

A push, a PR, a GitHub comment or issue, or any write to a web service
(outbound.py says which commands count) can't be undone. CLAUDE.md says
Claude does these only when the user's current message asks for them; this
hook makes that more than a promise.

- Permission prompts on (default, acceptEdits, plan): the hook answers
  "ask", so Claude Code shows the user the command and the reason, and the
  user decides.
- Permission prompts off (bypassPermissions, dontAsk, auto), where an "ask"
  may never reach the user: the command runs only if the user's latest
  message asks for that kind of action (outbound.ASKED: "push", "PR",
  "comment"...). Otherwise it is denied, and Claude is told to ask. The
  hook notes what it denied (.cache/outbound_guard/), so a plain "yes" in
  the user's next message then allows exactly that.

It reads the user's latest message from the session transcript. If it
can't, it denies: when in doubt, nothing goes out.
"""

from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from outbound import asked_for, outbound  # noqa: E402

PROMPTS_ON = {"default", "acceptEdits", "plan"}
YES = re.compile(r"\b(yes|yep|yeah|ok|okay|go ahead|do it|please do|confirmed?|approved?|sure)\b", re.I)
PENDING_TTL = 24 * 3600


def latest_user_message(transcript: str) -> tuple[str, str] | None:
    """(text, id) of the last message a person typed; None if not found.
    Tool results, notifications and summaries are not typed by a person."""
    try:
        lines = Path(transcript).read_text().splitlines()
    except (OSError, TypeError):
        return None
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isCompactSummary"):
            continue
        origin = (entry.get("origin") or {}).get("kind")
        if origin and origin != "human":
            continue
        content = (entry.get("message") or {}).get("content")
        if isinstance(content, list):
            if any(b.get("type") == "tool_result" for b in content if isinstance(b, dict)):
                continue
            content = " ".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
        if isinstance(content, str) and content.strip():
            return content, entry.get("promptId") or entry.get("uuid") or ""
    return None


def pending_path(cwd: str, session: str) -> Path:
    return Path(cwd) / ".cache" / "outbound_guard" / f"{session or 'session'}.json"


def read_pending(path: Path) -> dict:
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return {}
    return data if time.time() - data.get("at", 0) < PENDING_TTL else {}


def decide(hook: dict) -> dict | None:
    """The hook's answer as Claude Code's JSON, or None to let it run."""
    found = outbound(hook.get("tool_input", {}).get("command", ""))
    if not found:
        return None
    what = "; ".join(why for why, _ in found)
    kinds = sorted({kind for _, kind in found})

    if hook.get("permission_mode", "default") in PROMPTS_ON:
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": "ask",
            "permissionDecisionReason": f"This sends something out of the repo ({what}). "
                                        "Allow it only if you asked for it."}}

    root = hook.get("cwd") or "."
    pending = pending_path(root, hook.get("session_id", ""))
    message = latest_user_message(hook.get("transcript_path", ""))
    if message:
        text, msg_id = message
        if all(asked_for(k, text) for k in kinds):
            return {"systemMessage": f"Outbound, allowed because your latest message asks for it: {what}"}
        held = read_pending(pending)
        if held and held.get("message_id") != msg_id and YES.search(text) and set(kinds) <= set(held.get("kinds", [])):
            pending.unlink(missing_ok=True)
            return {"systemMessage": f"Outbound, allowed after you said yes: {what}"}
        pending.parent.mkdir(parents=True, exist_ok=True)
        pending.write_text(json.dumps({"kinds": kinds, "message_id": msg_id, "command": what, "at": time.time()}))
        why = "The user's latest message doesn't ask for this."
    else:
        why = "Couldn't read the user's latest message, so can't tell whether they asked for this."
    return {"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": "deny",
        "permissionDecisionReason": (
            f"Blocked: this sends something out of the repo ({what}). {why} CLAUDE.md: never push, "
            "open a PR, post to GitHub or write to CAP unless the user's current message asks for it. "
            "Don't work around this. Tell the user exactly what you want to send and ask; if they "
            "say yes, run the same command again.")}}


def main() -> int:
    try:
        hook = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    answer = decide(hook)
    if answer:
        print(json.dumps(answer))
    return 0


if __name__ == "__main__":
    sys.exit(main())
