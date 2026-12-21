---
type: "IDMC Lesson"
title: "Tasks inside a linear taskflow log under the taskflow's entry (entries[])"
description: "When a linear taskflow runs, `GET /api/v2/activity/activityLog?taskId=<childTaskId>` does not show that run."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-061"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tasks inside a linear taskflow log under the taskflow's entry (entries[])

When a linear taskflow runs, `GET /api/v2/activity/activityLog?taskId=<childTaskId>` does not show that run. The children are the `entries[]` of the taskflow's own row (`objectName`, `state`, `successTargetRows`, `errorMsg`, `startTimeUtc`, `runId`). Mirror child states from `entries[]` after the taskflow finishes; children missing after a stop did not run (`stopOnError`). Outer activity-log rows are batches, so flatten `entries[]` for per-run rows.

# Evidence

monitoring code changed to mirror children from the workflow entry; the console fix verified[^evidence]

[^evidence]: Field evidence
