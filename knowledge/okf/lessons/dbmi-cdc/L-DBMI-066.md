---
type: "IDMC Lesson"
title: "DBMI per-table metrics: POST /dbmi/public/api/v2/job/metrics; stateFilter must be an array"
description: "`POST https://<pod>-ing.<domain>.informaticacloud.com/dbmi/public/api/v2/job/metrics` with `{\"jobId\":<n>,\"parameters\":{\"metricsOptions\":{\"stateFilter\":[\"FAILED\"],\"sort\":[\"srcTable\",\"asc\"],\"search\":\"\",\"limit\":25,\"offset\"…"
tags: ["dbmi-cdc", "route", "409", "500"]
x-idmc-id: "L-DBMI-066"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI per-table metrics: POST /dbmi/public/api/v2/job/metrics; stateFilter must be an array

`POST https://<pod>-ing.<domain>.informaticacloud.com/dbmi/public/api/v2/job/metrics` with `{"jobId":<n>,"parameters":{"metricsOptions":{"stateFilter":["FAILED"],"sort":["srcTable","asc"],"search":"","limit":25,"offset":0}}}` returns `jobInfo` plus `metricsInfo[]`: per task recordsRead/recordsWritten and `subTasks[]` with srcName, tgtName and state, and for CDC inserts/updates/deletes. It also returns `counts.statusCounts` and `currentThroughput`. A bare string stateFilter answers 500 (Jackson ArrayList deserialization). 409 means the job is not in a state that has stats.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
