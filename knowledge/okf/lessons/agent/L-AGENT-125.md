---
type: "IDMC Lesson"
title: "Agent engine readiness: RUNNING is not enough, wait for subState \"0\"; stopped engines vanish from agent details"
description: "In `GET /api/v2/agent/details/<agentId>` a freshly started engine reports `agentEngineStatus.status` RUNNING with `subState` \"-1\" (initializing, about 1-2 minutes; \"2\" also means still starting although the Admin UI sho…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-125"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent engine readiness: RUNNING is not enough, wait for subState "0"; stopped engines vanish from agent details

In `GET /api/v2/agent/details/<agentId>` a freshly started engine reports `agentEngineStatus.status` RUNNING with `subState` "-1" (initializing, about 1-2 minutes; "2" also means still starting although the Admin UI shows a warning) before it flips to "0" (operational). Transitional statuses seen: NEED_RUNNING, NEED_STOP, DEPLOYING, STARTING, STOPPING. A stopped service disappears from `agentEngines[]` entirely, so 'stopped' is detected by absence and the details call cannot list stoppable/startable services. A safe restart is: stop, poll until the engine is gone, start, poll until RUNNING with subState 0, under one overall deadline (default 300 s, poll 10 s). Refines [L-AGENT-012](../agent/L-AGENT-012.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
