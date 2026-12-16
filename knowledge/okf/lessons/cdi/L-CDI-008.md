---
type: "IDMC Lesson"
title: "The v2 mapping-task list omits frsGuid and scheduleId; read each task's detail"
description: "`GET /api/v2/mttask` and `GET /api/v2/task?type=MTT` return names and ids but not `frsGuid` and not `scheduleId`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-008"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v2 mapping-task list omits frsGuid and scheduleId; read each task's detail

`GET /api/v2/mttask` and `GET /api/v2/task?type=MTT` return names and ids but not `frsGuid` and not `scheduleId`. Anything that needs the v3 id, or needs to know whether a task has its own schedule, must `GET /api/v2/mttask/<id>` for every task.

# Evidence

a scan of 159 task details found a task-level binding the list did not show[^evidence]

[^evidence]: Field evidence
