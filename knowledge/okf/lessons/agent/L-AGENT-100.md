---
type: "IDMC Lesson"
title: "Agent log signatures of a flapping Process Server and a looping service, and two monitor-parser traps"
description: "A flapping Process Server shows `/process-engine/status` returning 404, then agentcore logs `[LCM_10012] ..."
tags: ["agent", "gotcha", "LCM_10012"]
x-idmc-id: "L-AGENT-100"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent log signatures of a flapping Process Server and a looping service, and two monitor-parser traps

A flapping Process Server shows `/process-engine/status` returning 404, then agentcore logs `[LCM_10012] ... Status script return code: EXITED_NONZERO` and restarts it. Cloud Integration Hub writes the same LCM_10012 lines, so count restarts per engine name, not per message. The Data Access Management agent/proxy loop of an org without DAM ([L-AGENT-091](../agent/L-AGENT-091.md)) ends each cycle with `ProcessSupervisor ... state[EXITED] ... exit code: 133` about 3.5 min after 'Application status set to running'. `agentcore.log` timestamps are 'YYYY-MM-DD HH:MM:SS' with a space, so a time filter built with the ISO 'T' silently matches nothing. A monitor that parses the agent's status output must skip its trailing blank line: reading the last line as the state raised false alerts.

# Evidence

Log reads on two agents with about 17 services selected; false alerts stopped after the parser fix[^evidence]

[^evidence]: Field evidence
