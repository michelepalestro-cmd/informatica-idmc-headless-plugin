---
type: "IDMC Lesson"
title: "Agent state is large and lives outside application backups"
description: "A long-lived agent home (for example `/home/infa/infaagent/`) can hold about 27 GB, including Metadata_Platform_Service with several JVMs on ports in the 14xxx range."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-066"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-08"}]
stale_after: "2027-01-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent state is large and lives outside application backups

A long-lived agent home (for example `/home/infa/infaagent/`) can hold about 27 GB, including Metadata_Platform_Service with several JVMs on ports in the 14xxx range. When the agent runs in a container on a named volume, that volume exists only on the OS disk (and its snapshots), not in application-level archives, so deleting the VM destroys the agent registration and state. Check `docker volume ls` and volume sizes before any teardown.

# Evidence

27 GB volume found only in an OS-disk snapshot (2026-09-08)[^evidence]

[^evidence]: Field evidence
