---
type: "IDMC Lesson"
title: "The runtime-environment list reports a stale readyToRun:false; read health per agent"
description: "`GET /api/v2/runtimeEnvironment` returned `agents[].readyToRun: false` for agents that `GET /api/v2/agent/<agentId>` reported as true, reproducibly (3 reads of 3), while the host said READY and one agent JVM ran."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-021"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The runtime-environment list reports a stale readyToRun:false; read health per agent

`GET /api/v2/runtimeEnvironment` returned `agents[].readyToRun: false` for agents that `GET /api/v2/agent/<agentId>` reported as true, reproducibly (3 reads of 3), while the host said READY and one agent JVM ran. The list value is not refreshed per heartbeat. Trust the per-agent read, cross-check with on-host `getstatus`, and confirm with a connection test before diagnosing anything from the list.

# Evidence

3/3 reproductions on one org (2026-07-26); the same false negative on another org's agents (2026-07-04 to 2026-07-09)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-082](../agent/L-AGENT-082.md)
