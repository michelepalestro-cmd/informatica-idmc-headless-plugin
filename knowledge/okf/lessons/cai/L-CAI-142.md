---
type: "IDMC Lesson"
title: "The restadmin scheduler stored a schedule for an agent-run process but never ran it; the agent's own scheduler answered 401 or 403"
description: "`POST .../active-bpel/restadmin/scheduler/schedules` for a process published to a Secure Agent answered 204, but the stored item stayed `enabled: false` with `planId: -1` and never ran, also after a `PUT` with `enabled:…"
tags: ["cai", "wall", "401", "403"]
x-idmc-id: "L-CAI-142"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The restadmin scheduler stored a schedule for an agent-run process but never ran it; the agent's own scheduler answered 401 or 403

`POST .../active-bpel/restadmin/scheduler/schedules` for a process published to a Secure Agent answered 204, but the stored item stayed `enabled: false` with `planId: -1` and never ran, also after a `PUT` with `enabled: true`. On the agent, `GET http://<agentHost>:7080/process-engine/restadmin/scheduler/schedules` answered 401 to `INFA-SESSION-ID` and 403 to `IDS-SESSION-ID` (authenticated, a role missing; compare [L-CAI-048](../cai/L-CAI-048.md)). The documented scheduler route ([L-CAI-045](../cai/L-CAI-045.md)) therefore did not cover a process published to an agent. For agent-run timer processes grant the user the scheduler role on the agent, or start them from the agent host: a system timer that posts to the agent's anonymous endpoint every minute, with a lock per process that plays the scheduler's 'skip if running'.

# Evidence

one 1-minute schedule created, read back enabled false and planId -1 with no run in 3 min, then deleted; agent scheduler probes 401 and 403 (2026-10-09)[^evidence]

[^evidence]: Field evidence
