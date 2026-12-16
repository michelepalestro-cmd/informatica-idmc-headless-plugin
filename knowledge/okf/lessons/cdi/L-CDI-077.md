---
type: "IDMC Lesson"
title: "At cutover, scan every task's detail for a task-level schedule"
description: "Mapping tasks can be bound to a schedule directly, and the v2 task list does not return `scheduleId`."
tags: ["cdi", "law"]
x-idmc-id: "L-CDI-077"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# At cutover, scan every task's detail for a task-level schedule

Mapping tasks can be bound to a schedule directly, and the v2 task list does not return `scheduleId`. Before a cutover, or before moving or deleting schedules, scan every task's detail as well as every workflow. Otherwise a task keeps running in the old org.

# Evidence

a task-level binding missed by a workflow-only unbind ran once more in the old org; a scan of 159 details found only that one[^evidence]

[^evidence]: Field evidence
