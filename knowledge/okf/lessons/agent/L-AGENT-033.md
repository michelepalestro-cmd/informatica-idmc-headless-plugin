---
type: "IDMC Lesson"
title: "Bootstrap from zero to a running job"
description: "1 log in and pick the plane; 2 confirm org and pod (`GET /api/v2/org`); 3 read the gate (agents, `agentEngines[]`, per-agent `readyToRun`); 4 get the install token; 5 size the host, install and register (needs a shell);…"
tags: ["agent", "process"]
x-idmc-id: "L-AGENT-033"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bootstrap from zero to a running job

1 log in and pick the plane; 2 confirm org and pod (`GET /api/v2/org`); 3 read the gate (agents, `agentEngines[]`, per-agent `readyToRun`); 4 get the install token; 5 size the host, install and register (needs a shell); 6 read the runtime environment the agent created; 7 select services, then connectors (headless since 2026-09-28, [L-AGENT-039](../agent/L-AGENT-039.md)), then stage drivers; 8 create and test connections against tables that hold rows; 9 create or clone tasks and schedules; 10 run with `POST /api/v2/job`; 11 monitor with activityLog/activityMonitor. All steps except 5 are REST.

# Evidence

Run on a new sub-org (2026-07-25/26); step 7 made headless (2026-09-28)[^evidence]

[^evidence]: Field evidence
