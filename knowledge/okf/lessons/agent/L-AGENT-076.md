---
type: "IDMC Lesson"
title: "'No running service ... of type Data_Integration_Server' (also PROFILE_SVC_00014) means the DIS engine is missing or down"
description: "If every connection test on one runtime environment fails with 'No running service found of type Data_Integration_Server <ver>.* service for AgentGroup: <reId>' (often inside 403 APP_105060), DIS is not selected, still…"
tags: ["agent", "error", "403", "APP_105060"]
x-idmc-id: "L-AGENT-076"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'No running service ... of type Data_Integration_Server' (also PROFILE_SVC_00014) means the DIS engine is missing or down

If every connection test on one runtime environment fails with 'No running service found of type Data_Integration_Server <ver>.* service for AgentGroup: <reId>' (often inside 403 APP_105060), DIS is not selected, still deploying, or down on that agent. The connection definitions are fine. Select the service or restart the agent before touching individual connections; a changing engine name in the message is deployment progress. Profiling shows the same condition as `PROFILE_SVC_00014` 'No running service found of type Data_Integration_Server' on profile create or run. Engines left in ERROR after a memory thrash (profiling DTMs filling a capped cgroup, [L-DQ-098](../dq-profiling/L-DQ-098.md)) did not recover by themselves: Data_Integration_Server, Common_Integration_Components, Connector_Service and MassIngestionRuntime stayed in ERROR for about two hours until one restart of the agent's unit (`systemctl restart <agent-unit>`) brought every engine back to RUNNING in about 8 minutes. Poll `GET /api/v2/agent/details/<agentId>` until every engine you need reads RUNNING, and remove the cause first (stop or shrink the profiling run, free memory) or the engines fall over again.

# Evidence

All connections on two runtime environments failed until DIS came back (2026-07-08); three connections before DI was selected (2026-07-26); engines in ERROR about two hours until a unit restart, all RUNNING about 8 min later, profile create failing with PROFILE_SVC_00014 before and a profile COMPLETED after (2026-10-03)[^evidence]

[^evidence]: Field evidence
