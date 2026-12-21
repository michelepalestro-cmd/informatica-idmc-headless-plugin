---
type: "IDMC Lesson"
title: "A stale AIAgentRuntime gunicorn.pid can kill agentcore after a host reboot"
description: "After a reboot, the AI Agent Runtime status script read a gunicorn.pid left from the previous boot, decided its Python process was gone, and its stop script killed that PID's process group."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-095"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A stale AIAgentRuntime gunicorn.pid can kill agentcore after a host reboot

After a reboot, the AI Agent Runtime status script read a gunicorn.pid left from the previous boot, decided its Python process was gone, and its stop script killed that PID's process group. Once the PID number had been reused, that took agentcore down about 40 s after every start. With no agent processes alive (a pre-start hook), every app `.pid` file is stale: move them aside before starting the agent (for example in the systemd ExecStartPre reaper).

# Evidence

Agent died twice about 40 s after start; clean start once the stale pid file was moved (2026-09-30)[^evidence]

[^evidence]: Field evidence
