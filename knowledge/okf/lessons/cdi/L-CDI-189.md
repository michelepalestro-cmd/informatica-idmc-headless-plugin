---
type: "IDMC Lesson"
title: "REST-started agent jobs start on a ~3-minute job-poll cadence"
description: "On the agents used from 2026-09-23, dispatch took about 5 s and a task's fixed cost was about 20 s."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-189"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-121.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REST-started agent jobs start on a ~3-minute job-poll cadence

On the agents used from 2026-09-23, dispatch took about 5 s and a task's fixed cost was about 20 s. Treat minutes-long dispatch as an agent problem to investigate. Was believed 2026-08-20 (one agent; 15 serial tasks ≈ 45 min); overturned by [L-CDI-121](../cdi/L-CDI-121.md).

# Evidence

Was believed 2026-08-20 (one agent; 15 serial tasks ≈ 45 min); overturned by L-CDI-121[^evidence]

[^evidence]: Field evidence
