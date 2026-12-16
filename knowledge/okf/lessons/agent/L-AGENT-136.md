---
type: "IDMC Lesson"
title: "Agent health monitor in CAI: count RUNNING engines per agent against an expected list"
description: "A scheduled process calls `GET <serverUrl>/api/v2/agent/details` (all agents) or `/api/v2/agent/details/<agentId>` and flags an agent when `active` is not true or when `count(agentEngines[agentEngineStatus/status='RUNNI…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-136"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent health monitor in CAI: count RUNNING engines per agent against an expected list

A scheduled process calls `GET <serverUrl>/api/v2/agent/details` (all agents) or `/api/v2/agent/details/<agentId>` and flags an agent when `active` is not true or when `count(agentEngines[agentEngineStatus/status='RUNNING'])` differs from the number of services the configuration expects. The connector builds the URL with an XQuery template, `url="{if (empty($agent_id)) then concat($base_url,'/api/v2/agent/details') else concat($base_url,'/api/v2/agent/details/',$agent_id)}"`, where `base_url` is the login's `serverUrl`. Run it from a thin `SCH-` wrapper process so the schedule and the logic deploy separately. Refines [L-AGENT-020](../agent/L-AGENT-020.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
