---
type: "IDMC Lesson"
title: "CDGC asset export to file: search/export, then an observable job, then outputProperties/files"
description: "`POST /data360/search/export/v1/assets?knowledgeQuery=..&segments=..` with body `{\"filterSpec\":..,\"summaryViewMode\":\"SUMMARY\"}` or `{\"fileType\":\"CSV\"}` (and `/data360/search/export/v1/assets/details` with an id array) r…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-242"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC asset export to file: search/export, then an observable job, then outputProperties/files

`POST /data360/search/export/v1/assets?knowledgeQuery=..&segments=..` with body `{"filterSpec":..,"summaryViewMode":"SUMMARY"}` or `{"fileType":"CSV"}` (and `/data360/search/export/v1/assets/details` with an id array) returns a jobId. Poll `GET /data360/observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY&expandChildren=OUTPUT-PROPERTIES` (repeat the key), then download with `GET /data360/observable/v1/jobs/<jobId>/outputProperties/files/<outputPropertyKey>` (the key comes from the job's outputProperties).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
