---
type: "IDMC Lesson"
title: "Cancel a running or stuck catalog job: POST ccgf-orchestration-management-api-server jobs/<jobId>/operations/cancel, from the UI or a script; timing depends on the running task"
description: "The Cancel Job button (Metadata Command Center > Monitor > <job>) sends `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/jobs/<jobId>/operations/cancel` with an empty…"
tags: ["cdgc", "route", "406"]
x-idmc-id: "L-CDGC-225"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cancel a running or stuck catalog job: POST ccgf-orchestration-management-api-server jobs/<jobId>/operations/cancel, from the UI or a script; timing depends on the running task

The Cancel Job button (Metadata Command Center > Monitor > <job>) sends `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/jobs/<jobId>/operations/cancel` with an empty body, and it answers 200. The same call from a script, with the session used for other cdgc-api calls, also answered 200. The job shows CANCEL_REQUESTED at once. If the running task was Test Connection, it reached CANCELLED within 1-2 minutes and released the source lock, so the next run was accepted instead of 406 'Job is in progress'. One cancel was sent while Catalog Source Extraction was running; that job stayed CANCEL_REQUESTED for more than 50 minutes, with Bulk Ingestion STARTING, and kept its source locked. Poll for CANCELLED before you start the next job, and cancel before extraction starts when you can. Find the job id with `GET .../data360/observable/api/v1/jobs?limit=N` ([L-CDGC-037](../cdgc/L-CDGC-037.md)), or with `GET .../ccgf-orchestration-management-api-server/api/v1/jobs?metadataOnly=false&offset=<total-60>&limit=60` (oldest first). Supersedes [L-CDGC-221](../cdgc/L-CDGC-221.md): the script replay is proven, and the cancel time depends on the running task.

# Evidence

UI cancel captured: 200, CANCELLED in about 2 min. Script cancels: 200, CANCELLED about 30-60 s after the request (Test Connection running); another 200, still CANCEL_REQUESTED after 2,974 s (Catalog Source Extraction running) (2026-10-26)[^evidence]

[^evidence]: Field evidence
