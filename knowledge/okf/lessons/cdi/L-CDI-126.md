---
type: "IDMC Lesson"
title: "Measured staged lanes at concurrency 4 on a shared 4-vCPU host"
description: "With at most 4 concurrent task jobs on a 4-vCPU host shared by two agents: a 16-task lane went from 462 s to 215–279 s, a 19-task lane from 357 s to 240–267 s, and a new record reached the golden table in 93 s instead o…"
tags: ["cdi", "perf", "462"]
x-idmc-id: "L-CDI-126"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measured staged lanes at concurrency 4 on a shared 4-vCPU host

With at most 4 concurrent task jobs on a 4-vCPU host shared by two agents: a 16-task lane went from 462 s to 215–279 s, a 19-task lane from 357 s to 240–267 s, and a new record reached the golden table in 93 s instead of about 5 min. Cap concurrency near the host's vCPU count when agents share a host.

# Evidence

staged runs 16/16 and 19/19 SUCCESS[^evidence]

[^evidence]: Field evidence
