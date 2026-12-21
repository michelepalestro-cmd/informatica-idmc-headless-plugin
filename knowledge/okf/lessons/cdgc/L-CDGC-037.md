---
type: "IDMC Lesson"
title: "Poll one job at observable/v1/jobs/<jobId>; list jobs at observable/api/v1/jobs"
description: "Poll one job: `GET https://idmc-api.<domain>.informaticacloud.com/data360/observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY` returns `status` (CREATED, QUEUED, SUBMITTED, STARTING, RUNNING, then COMPLETED, PARTIA…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-037"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Poll one job at observable/v1/jobs/<jobId>; list jobs at observable/api/v1/jobs

Poll one job: `GET https://idmc-api.<domain>.informaticacloud.com/data360/observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY` returns `status` (CREATED, QUEUED, SUBMITTED, STARTING, RUNNING, then COMPLETED, PARTIAL_COMPLETED, FAILED, CANCELLED or ABORTED) and `tasks[]` with each capability's `name` and `status`. List jobs: `GET .../data360/observable/api/v1/jobs?limit=N` (the `/api/` infix is required on the list; the list form without it 404s) with `metadata.totalElements`. The run response's `trackingURI` points at the single-job route. Poll every 20-40 s.

# Evidence

List 200 with totalElements=463 (2026-07-10); single-job polls to COMPLETED (2026-06-28, 2026-09-24, 2026-09-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-135](../cdgc/L-CDGC-135.md)
