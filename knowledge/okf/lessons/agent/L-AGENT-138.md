---
type: "IDMC Lesson"
title: "Agent details: onlyStatus=false adds agentConfigs and per-engine agentEngineConfigs; a group id answers 403"
description: "`GET /api/v2/agent/details/<agentId>` without `onlyStatus` equals `onlyStatus=true` (status only); `onlyStatus=false` returns `{\"@type\":\"agentdetails\",\"packages\":[],\"agentConfigs\":[],\"agentEngines\":[{\"agentEngineStatus\"…"
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-138"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent details: onlyStatus=false adds agentConfigs and per-engine agentEngineConfigs; a group id answers 403

`GET /api/v2/agent/details/<agentId>` without `onlyStatus` equals `onlyStatus=true` (status only); `onlyStatus=false` returns `{"@type":"agentdetails","packages":[],"agentConfigs":[],"agentEngines":[{"agentEngineStatus":{...},"agentEngineConfigs":[...]}]}`, a read-only dump of every agent and engine property; passing a runtime-environment (group) id answers 403. `GET /api/v2/agent` ignores `limit` and `skip` (returns all) but honours `basicInfo` and `includeUnassignedOnly`, and its rows carry `federatedId`, `spiUrl`, `serverUrl`, `createTimeUTC`, `updateTimeUTC`. `GET /api/v2/runtimeEnvironment` rows carry `agents[]`, `isShared`, `federatedId`, `orgUUID`, `serverlessConfig` (`{}` when not serverless); create accepts and round-trips `description`. Refines [L-AGENT-135](../agent/L-AGENT-135.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
