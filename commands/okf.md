---
description: "Look up IDMC lessons and guides in the OKF knowledge bundle: trust tier, freshness, evidence"
argument-hint: "<words, error code or lesson id>"
---

Use the informatica-idmc-headless skill. The user asks about: $ARGUMENTS

1. `python "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" search "$ARGUMENTS"` (or `get <id>` for one lesson `L-...` or guide `G:...`). Show the top 3: id, title, trust tier
   (unverified / machine-confirmed / human-reviewed), freshness (fresh / stale + review date), and whether it is retired.
2. Prefer current, fresh lessons. A stale lesson is a lead, not a fact: offer to re-probe it in the user's org and
   record the proof with `python "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/ct.py" verify <id> --evidence "..."`.
3. For the bundle as a whole: `python "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" stats`; to check conformance with the OKF v0.3 spec: `python "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" validate`.
