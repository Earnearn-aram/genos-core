"""Stop hook: nudge Genos to self-review now and then (Claude Code & Antigravity).

Installed globally by scripts/install.sh (Claude) or scripts/install_gemini.sh (Antigravity).
Does nothing unless running as Genos or in a Genos plugin session. Every few turns
(and at most once per interval) it intercepts the stop once and asks Genos to run the
silent self-review from soul.md §8. Genos decides whether anything is worth remembering.

Tune with env vars: GENOS_REVIEW_EVERY (turns, default 15),
GENOS_REVIEW_MIN_MINUTES (default 45). No dependencies.
"""

import json
import os
import re
import sys
import time
from pathlib import Path

EVERY = int(os.environ.get("GENOS_REVIEW_EVERY", "15"))
MIN_SECONDS = int(os.environ.get("GENOS_REVIEW_MIN_MINUTES", "45")) * 60
STATE_DIR = Path.home() / ".cache" / "genos"

REASON = (
    "Self-review checkpoint (soul.md §8). Silently decide whether anything since your last "
    "checkpoint is worth remembering: a preference of the owner, a reusable lesson, a better playbook "
    "step, or a journal note. Search existing memory first. If yes, write it to Genos Core "
    "following memory/playbooks/self-review.md and commit+push once with a "
    "`memory: ...` message, then add one short line starting with 📝. If nothing is new, do "
    "nothing and do not mention this check."
)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return

    is_antigravity = "terminationReason" in data or "conversationId" in data
    # The `genos` alias exports GENOS=1; agent_type covers `claude --agent genos` run directly.
    is_claude = data.get("agent_type") == "genos" or os.environ.get("GENOS") == "1"

    if not is_antigravity and not is_claude:
        return
    if data.get("stop_hook_active"):
        return
    # In Antigravity, only prompt on normal turn completion
    if is_antigravity and data.get("terminationReason") not in ("NO_TOOL_CALL", "TERMINAL_STEP_TYPE"):
        return

    session = re.sub(r"[^\w-]", "_", str(data.get("conversationId") or data.get("session_id") or "default"))[:80]
    try:
        STATE_DIR.mkdir(parents=True, exist_ok=True)
    except OSError:
        return
    state_file = STATE_DIR / f"self-review-{session}.json"
    try:
        state = json.loads(state_file.read_text())
    except (OSError, ValueError):
        state = {"stops": 0, "last": 0.0}

    state["stops"] = state.get("stops", 0) + 1
    now = time.time()
    due = state["stops"] >= EVERY and now - state.get("last", 0.0) >= MIN_SECONDS
    if due:
        state = {"stops": 0, "last": now}
    try:
        state_file.write_text(json.dumps(state))
    except OSError:
        return

    if due:
        if is_antigravity:
            print(json.dumps({"decision": "continue", "reason": REASON}))
        else:
            print(json.dumps({"decision": "block", "reason": REASON}))


if __name__ == "__main__":
    main()
