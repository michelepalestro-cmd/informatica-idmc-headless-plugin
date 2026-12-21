---
type: "IDMC Lesson"
title: "A real readyToRun:false: two agent JVMs fighting the singleton lock"
description: "When the per-agent `readyToRun` really is false, the agent can be registered and READY on the host while its package manifest holds no DI packages and no error is raised; `ls <agent_home>/apps/` shows what was delivered."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-008"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A real readyToRun:false: two agent JVMs fighting the singleton lock

When the per-agent `readyToRun` really is false, the agent can be registered and READY on the host while its package manifest holds no DI packages and no error is raised; `ls <agent_home>/apps/` shows what was delivered. A known cause is two agent JVMs fighting the lock (`SingularApplicationLock: Cannot acquire lock, there is probably another instance running`), for example a systemd unit with `Restart=on-failure` respawning against a manual start. Keep one supervisor.

# Evidence

Observed during an install (2026-07-26)[^evidence]

[^evidence]: Field evidence
