---
type: "IDMC Lesson"
title: "Agent health comes from the v2 agent routes, not from v3 objects"
description: "On `<serverUrl>` with `icSessionId`: `GET /api/v2/runtimeEnvironment` lists runtime environments with nested `agents[]`; `GET /api/v2/agent` lists agents; `GET /api/v2/agent/<agentId>` gives `active`, `readyToRun`, `ver…"
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-020"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent health comes from the v2 agent routes, not from v3 objects

On `<serverUrl>` with `icSessionId`: `GET /api/v2/runtimeEnvironment` lists runtime environments with nested `agents[]`; `GET /api/v2/agent` lists agents; `GET /api/v2/agent/<agentId>` gives `active`, `readyToRun`, `version` (agent core, for example 76.x), `upgradeStatus`, `lastUpgradeCheck` and `packages[]`; `GET /api/v2/agent/details/<agentId>` gives `agentEngines[]` with `agentEngineStatus.status`, `desiredStatus`, `appname`, `displayName`, `subState` and the engine version. No v3 object type returns live agent status or version. A health script should be read-only and exit with the number of unhealthy agents.

# Evidence

200 on several orgs; 25 engine rows captured per snapshot (2026-07-04 to 2026-07-26)[^evidence]

[^evidence]: Field evidence
