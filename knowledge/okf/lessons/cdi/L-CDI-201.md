---
type: "IDMC Lesson"
title: "Tasks run inside a taskflow appear only as activity-log sub-entries"
description: "In `/api/v2/activity/activityLog`, a mapping task started by a taskflow is not a top-level row."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-201"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tasks run inside a taskflow appear only as activity-log sub-entries

In `/api/v2/activity/activityLog`, a mapping task started by a taskflow is not a top-level row. It appears only under the taskflow entry, in `entries[]` (and recursively `subTaskEntries`) with `type: MTT` and its `objectName`. A 'last run per task' built from top-level rows marks every taskflow member as never-run, and that is dangerous input for a delete list. Walk the sub-entries (and query `?taskId=` per task when in doubt). As with any count, check the unit, for example task vs task×target, against one known object.

# Evidence

Taskflow members reported never-run until the sub-entries were walked (2026-09-30)[^evidence]

[^evidence]: Field evidence
