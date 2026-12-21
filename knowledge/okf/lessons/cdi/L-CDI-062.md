---
type: "IDMC Lesson"
title: "The activity monitor says what is running and which child step it is on"
description: "`GET /api/v2/activity/activityMonitor` (add `?details=true` for taskflows) lists running jobs with `taskName`, `taskId`/`objectId` and `subTaskName` or `currentTaskName`."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-062"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The activity monitor says what is running and which child step it is on

`GET /api/v2/activity/activityMonitor` (add `?details=true` for taskflows) lists running jobs with `taskName`, `taskId`/`objectId` and `subTaskName` or `currentTaskName`. 0 rows means nothing is running. Use it before starting a task that may already be running, to adopt a schedule-started taskflow, and to show live progress. Do not trust derived "jobs running" gauges.

# Evidence

used before every lane start; a derived gauge read 17 while the monitor had 0 rows[^evidence]

[^evidence]: Field evidence
