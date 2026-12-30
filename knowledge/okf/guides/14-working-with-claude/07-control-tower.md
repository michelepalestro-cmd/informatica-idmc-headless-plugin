---
type: "IDMC Guide"
title: "Control Tower: the local dashboard of your org and of what Claude is doing"
description: "Where is the Control Tower and how do I open it on Windows? What does each page show, where does the data come from, and what do I do when a page is empty?"
tags: ["claude-method", "guide"]
x-idmc-id: "G:14-working-with-claude/07-control-tower"
x-idmc-source: "knowledge/14-working-with-claude/07-control-tower.md"
generated: {"by": "idmc-mp/kb"}
sources: [{"id": "source", "resource": "knowledge/14-working-with-claude/07-control-tower.md", "title": "Source document (edit this, then rebuild)"}]
---

# Control Tower: the local dashboard of your org and of what Claude is doing

**Answers:** Where is the Control Tower and how do I open it on Windows? What does each page show, where does the data
come from, and what do I do when a page is empty?

**Read when:** showing a customer their org, watching Claude work live, finding which assets have end-to-end lineage,
or a Control Tower page looks wrong.

**Key rules:**
- It runs on your own PC only, at **http://127.0.0.1:8765** (it never binds another address). It is read-only toward IDMC.
- One login per start, from your login file; a failed login is never retried (lockout guard).
- After changing its Python files, restart it: the pages reload from disk, the API routes do not (L-ENV-146).

## Open it (Windows)

In Git Bash, PowerShell or a Claude session, from the plugin folder:

```
python toolkit/okf_tower/tower.py --open
```

| Option | Meaning |
|---|---|
| `--port 8770` | another port, if 8765 is taken (the address becomes http://127.0.0.1:8770) |
| `--open` | opens your default browser at the address |
| `--no-watch` | do not watch the local folder and the IDMC folder for changes |

Or say `/informatica-idmc-headless:control-tower` in Claude. Keep the window open: closing it stops the server.
Is it running? `netstat -ano | findstr 8765` shows a LISTENING line. To stop it, close the window or end that process id.

## Addresses

| Address | Page |
|---|---|
| http://127.0.0.1:8765/ (or `/org`) | **Your IDMC org**: the org dashboard (sidebar pages below) |
| http://127.0.0.1:8765/#lineage | jump straight to a sidebar page: `#overview`, `#runs`, `#running`, `#pipelines`, `#projects`, `#agents`, `#connections`, `#ipu`, `#catalog`, `#dictionary`, `#lineage`, `#dq` |
| http://127.0.0.1:8765/#lineage/<asset id> | the full pipeline of one catalog asset |
| http://127.0.0.1:8765/pipeline (or `#timeline`) | **Agent timeline**: what Claude is doing and why |

## Features

**Monitor**
- **Overview:** job runs succeeded / failed, Secure Agents up, pipeline count, IPUs this month and the month's forecast, jobs per day, and what needs attention.
- **Job runs:** the last 200 runs, newest first, filtered by status. Shows rows written and failed, and how long each run took.
- **Running now:** jobs IDMC is running at this moment, the agent or runtime each runs on, and rows so far. Refreshes every minute.

**Build**
- **Pipelines:** every mapping task, taskflow and CAI process, with its project / folder, recent runs, failures and last change. Filter by type.
- **Projects:** each project's mappings, tasks, taskflows, DQ rules and CAI processes, most recently changed first.

**Platform**
- **Secure Agents:** each agent's status, platform, version and status age, plus the runtime environments and how many agents each has.
- **Connections:** every connection and its system type, most recently changed first.
- **IPU usage:** month to date, forecast for the month, last and next 30 days, IPUs per day, and where the IPUs go by meter. Read from IDMC metering every 6 hours, in the background (the export takes about 3 minutes).

**Governance** (from the data catalog, CDGC, read-only)
- **Catalog:** every cataloged asset by kind (sources, tables, views, Salesforce objects, files, fields, mappings, reports), with search. Reference-source stubs are left out of the source count (L-CDGC-280).
- **Data dictionary:** the business glossary by domain. Click a term to see the data it is linked to.
- **Lineage, "End-to-end pipelines":** a table of every asset whose lineage runs the whole way. Each row gives the asset, where its pipeline starts (a source nothing feeds), the IDMC tasks it passes through, and where it ends (a target table or a Tableau workbook). Filters: Source to report / Source to target, and the asset type. Click a row for its **Full pipeline**: every asset in columns from the start to the end (grey = data, amber = IDMC, green = report), then the one-step-either-side view, its glossary terms and DQ scores. The first scan reads every dataset-level asset once (about 3 minutes); it is cached for a day, and "Scan again now" re-reads it (L-CDGC-278, L-CDGC-279).
- **Data quality:** the catalog's DQ scores, lowest first, with the rule type and asset. Click one to open the asset's lineage.

**Claude: Agent timeline** (`/pipeline`)
- Each step Claude takes, live, with why it took it and the proof. Each step shows lesson chips with their trust tier and freshness; stale ones are amber. A reviewer can confirm a lesson, which records a human verification.
- While a run is open (`python toolkit/okf_tower/ct.py goal "<goal>"`), the plugin hooks record every IDMC, Salesforce and mapgen command (secrets masked).

## Pipeline walkthrough (`/walk/`)

Sidebar **DQ walkthrough**. Pick a pipeline and one of its runs: the page shows the run's real steps (IDMC activity
log) and every Salesforce record that run changed, before -> after. Nothing is copied or stored; it reads live.

- **Before/after comes from Salesforce Field History Tracking.** Turn it on (Setup > Object Manager > object >
  Fields & Relationships > Set History Tracking) for the objects and fields your pipeline cleans, up to 20 per
  object. Only runs after that point have a before and after.
- **Salesforce login:** your own Salesforce CLI login. `sf org login web --alias <name>`, then start the Control
  Tower with `TOWER_SF_ORG=<name>`. The plugin stores no Salesforce credentials.
- **Time window:** history rows from the run's start to its end plus 2 minutes. IDMC's activity log `startTime` is the
  pod's local time marked `Z`; the Control Tower uses `startTimeUtc` / `endTimeUtc`.
- A standard lookup change (Account, Owner) is logged twice, by name and by record id; the page shows the names.
- `TOWER_WALK_DIR=<folder with index.html>` still overrides the page with your own static walkthrough.

## Where the data comes from

| Data | Source | Refresh |
|---|---|---|
| Org pages | IDMC v2/v3 REST (agents, runtimes, connections, objects, activity log and monitor) | every 60 s on the page; Refresh to force |
| IPU usage | the metering export job (L-IPU-021) | every 6 h, cached in `~/.idmc_toolkit/ct_metering.json` |
| Governance | CDGC search and asset reads | summary on demand; search index hourly |
| End-to-end lineage | one asset read per dataset-level asset | daily, cached in `~/.idmc_toolkit/tower/lineage_e2e.json` |
| Agent timeline | `~/.idmc_toolkit/tower/events.jsonl` (ct.py and the hooks) and the OKF lesson bundle | live stream |

The JSON behind each page is at `/api/org`, `/api/catalog/summary`, `/api/catalog/search?q=`, `/api/catalog/asset?id=`,
`/api/catalog/term?id=`, `/api/catalog/e2e`, `/api/catalog/chain?loc=`, `/api/events` and `/api/okf`. Use them for checks.

## When a page looks wrong

| Symptom | Cause and fix |
|---|---|
| A tab is blank; `/api/...` answers 404 "no such path" | the server is older than the code: restart it (L-ENV-146) |
| "Cannot read your org" | the login file is wrong or missing; fix it and restart. It will not retry a failed login |
| Running now: empty "Runs on" | fixed in 2.7.0: agent and runtime names come from their ids (L-CDI-335) |
| End-to-end table smaller than last time | catalog throttling. The page names the assets it could not read; press "Scan again now" (L-CDGC-279) |
| The browser cannot reach the page | the window running tower.py was closed, or another port was used. Check `netstat -ano | findstr 8765` |

# Lessons cited

* [L-CDGC-278](../../lessons/cdgc/L-CDGC-278.md)
* [L-CDGC-279](../../lessons/cdgc/L-CDGC-279.md)
* [L-CDGC-280](../../lessons/cdgc/L-CDGC-280.md)
* [L-CDI-335](../../lessons/cdi/L-CDI-335.md)
* [L-ENV-146](../../lessons/environment-ops/L-ENV-146.md)
* [L-IPU-021](../../lessons/ipu-licensing/L-IPU-021.md)
