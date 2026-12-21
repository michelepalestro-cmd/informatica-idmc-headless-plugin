---
type: "IDMC Lesson"
title: "The activity log is not a complete run history: a busy project's log held about 1,000 entries, so counts read from it are lower bounds"
description: "A full read of `GET /api/v2/activity/activityLog?rowLimit=1000&offset=<n>` returned 1,076 entries reaching back three weeks for a project with 354 tasks that started more than 500 jobs a day, and each v2 task carries `m…"
tags: ["cdi", "fact", "500"]
x-idmc-id: "L-CDI-288"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The activity log is not a complete run history: a busy project's log held about 1,000 entries, so counts read from it are lower bounds

A full read of `GET /api/v2/activity/activityLog?rowLimit=1000&offset=<n>` returned 1,076 entries reaching back three weeks for a project with 354 tasks that started more than 500 jobs a day, and each v2 task carries `maxLogs: 10` (GET /api/v2/mttask/<id>). Run and row totals taken from the activity log are therefore lower bounds. If you need run history (billing proxies, reconciliation, 'who wrote this row'), write your own ledger at completion: task id, run id, start and end in UTC (the *Utc fields, [L-AUTH-014](../auth/L-AUTH-014.md)), success and failed rows and error text, and stamp the same run id into the rows written ($CurrentTaskId / $CurrentRunId, [L-CDI-265](../cdi/L-CDI-265.md)).

# Evidence

Activity-log census (1,076 entries, oldest three weeks back) against 563 jobs in the last 24 hours; mttask GET showing maxLogs 10 (2026-11-01)[^evidence]

[^evidence]: Field evidence
