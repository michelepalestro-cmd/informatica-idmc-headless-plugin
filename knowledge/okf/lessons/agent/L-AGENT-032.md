---
type: "IDMC Lesson"
title: "Preflight in five calls, then read the verdict off the branch"
description: "Before any agent work: `POST https://<domain>.informaticacloud.com/saas/public/core/v3/login` (org, pod); `GET /api/v2/org` (both id shapes); `GET /api/v2/agent` (any agents?); `GET /api/v2/agent/<agentId>` (per-agent `…"
tags: ["agent", "process", "403", "APP_105060"]
x-idmc-id: "L-AGENT-032"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Preflight in five calls, then read the verdict off the branch

Before any agent work: `POST https://<domain>.informaticacloud.com/saas/public/core/v3/login` (org, pod); `GET /api/v2/org` (both id shapes); `GET /api/v2/agent` (any agents?); `GET /api/v2/agent/<agentId>` (per-agent `readyToRun`); `GET /api/v2/agent/details/<agentId>` (`agentEngines[]`). Verdicts: `agents: []` = entitlement unresolved, install an agent; only `OpsInsightsDataCollector` = telemetry only, agent-bound calls fail 403 APP_105060, select services; `Data_Integration_Server` DEPLOYING = wait, a rotating error is progress; DI RUNNING but the connection test fails = adapter or driver gate; `readyToRun:false` from the list = re-read per agent.

# Evidence

Used on two orgs (2026-07-26)[^evidence]

[^evidence]: Field evidence
