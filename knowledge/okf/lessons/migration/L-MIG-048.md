---
type: "IDMC Lesson"
title: "Task-level schedules survive a workflow-only unbind"
description: "A mapping task can carry its own `scheduleId`, and `GET /api/v2/mttask` (the list) does not return it."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-048"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Task-level schedules survive a workflow-only unbind

A mapping task can carry its own `scheduleId`, and `GET /api/v2/mttask` (the list) does not return it. At one cutover a task-level binding was missed and the task ran once more in the old org. Scan every task's detail GET for `scheduleId` before and after the cutover, and move those bindings too.

# Evidence

the missed binding ran once in the old org and was fixed about 40 minutes after the cutover finished (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
