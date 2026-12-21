---
type: "IDMC Lesson"
title: "Poll the activity log by runId until the run is terminal"
description: "After `POST /api/v2/job`, poll `GET /api/v2/activity/activityLog?taskId=<id>&rowLimit=1` every 5–10 s until `row[0].runId == runId` and `endTime` is set."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-059"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Poll the activity log by runId until the run is terminal

After `POST /api/v2/job`, poll `GET /api/v2/activity/activityLog?taskId=<id>&rowLimit=1` every 5–10 s until `row[0].runId == runId` and `endTime` is set. State 1 = SUCCESS, 2 = WARNING (rows rejected), 3 = FAILED. Keep `successTargetRows`, `failedTargetRows`, `errorMsg` and the activity id. Time out at about 60 min per task and 2 h per taskflow. Never take the first row blindly: it can be the previous run.

# Evidence

the standard run path of every lane since 2026-09-23; a false failure when rows[0] was used instead[^evidence]

[^evidence]: Field evidence
