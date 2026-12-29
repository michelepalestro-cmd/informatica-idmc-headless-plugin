---
description: Save something you learned about IDMC as a reusable lesson on your machine
argument-hint: "<what you learned>"
---

Use the informatica-idmc-headless skill. On Windows, use `python` (or `py`) where these steps say `python3`. Save this as a lesson: $ARGUMENTS

1. Check it is new: `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" search "<key words or error code>" --all`. If it repeats a lesson, say which one and
   stop. If it adds to one, say `Refines <id>` in the text. If it re-proves a lesson, record that instead:
   `okf.py verify <id> --evidence "<what you saw>"`.
2. Write it in generic form: no org ids, hosts, pod names, people, customer names, emails or secrets (use `<org>`,
   `<pod>`, `<host>`, `<connection>`). Include the exact verb, path, setting or error code, the cause, the fix and how
   to verify it.
3. Save it as an OKF lesson: `python3 "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/okf.py" save --domain <area: cdi, mdm, cai, connections, ...> --kind <GOTCHA|PATTERN|PROCESS|WALL> --title "..." --text "..." --evidence "<run id, count or API answer>"`.
   It is written to `~/.idmc_toolkit/okf-local/lessons/local/L-LOCAL-<n>.md` with a trust tier and review date, and
   every skill's `okf.py search` finds it. Never write into the plugin folder: it is replaced on every update.
4. Show the saved lesson, and tell the user they can share it with everyone through an issue or pull request on the
   plugin's GitHub repo.
