---
type: "IDMC Lesson"
title: "Check that no IDMC run is active before re-arming a cron or restarting an orchestrator"
description: "Before uncommenting a cron that was paused \"for an IDMC run\", confirm with `GET /api/v2/activity/activityMonitor` (0 running jobs) and on the agent host (no DTM process) that the run finished, then run it once."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-059"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check that no IDMC run is active before re-arming a cron or restarting an orchestrator

Before uncommenting a cron that was paused "for an IDMC run", confirm with `GET /api/v2/activity/activityMonitor` (0 running jobs) and on the agent host (no DTM process) that the run finished, then run it once. Restarting the service that tails and finalizes runs orphans any active run (the worker finishes, the orchestrator never records the terminal state): check for active runs first and give the orchestrator a reconcile step for orphans.

# Evidence

A pause outlived its run; a restart froze a run at RUNNING 42%[^evidence]

[^evidence]: Field evidence
