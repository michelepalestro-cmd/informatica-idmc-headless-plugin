---
description: "Open the Control Tower: a live local dashboard of what the agent is doing in IDMC and why"
---

Use the informatica-idmc-headless skill. Goal: the user sees the agent's work live, each step with the lesson that justified it.

1. Start the dashboard in the background (it binds 127.0.0.1 only and needs no install):
   `python "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/tower.py" --open` (default port 8765; if it is taken, pass `--port 8770`). Tell the user the address: http://127.0.0.1:8765/#runs (the org dashboard with the left sidebar; never any other Control Tower copy). Every page and feature: `knowledge/14-working-with-claude/07-control-tower.md`.
   The **Your IDMC org** page (`/org`) is a live, read-only dashboard of the signed-in org: Secure Agents, runtimes,
   connections, projects, job runs and IPU usage, plus Governance from the data catalog: every cataloged asset,
   the data dictionary (glossary), lineage in and out of any asset, and data quality scores, all linked. It uses the login file and refreshes every 60 s.
2. If no run is open, start one for the user's current goal: `python "${CLAUDE_PLUGIN_ROOT}/toolkit/okf_tower/ct.py" goal "<goal>"`. While a run is open the
   plugin's hooks also record every IDMC, Salesforce and mapgen command you run (secrets masked).
3. Explain the page in three lines: the timeline (what and why, with proof), the lesson chips (OKF trust tier and
   freshness; stale ones are flagged amber), and the human sign-off button on each lesson.
