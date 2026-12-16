---
type: "IDMC Lesson"
title: "Activity-log logEntryItemAttrs is a string map holding compute units, serverless flag and session log name"
description: "In `GET /api/v2/activity/activityLog` entries, `logEntryItemAttrs` is an object of string values, not an array, for example `{\"CONSUMED_COMPUTE_UNITS\":\"0.0\",\"REQUESTED_COMPUTE_UNITS\":\"0.0\",\"IS_SERVER_LESS\":\"false\",\"ERRO…"
tags: ["ipu-licensing", "fact"]
x-idmc-id: "L-IPU-067"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Activity-log logEntryItemAttrs is a string map holding compute units, serverless flag and session log name

In `GET /api/v2/activity/activityLog` entries, `logEntryItemAttrs` is an object of string values, not an array, for example `{"CONSUMED_COMPUTE_UNITS":"0.0","REQUESTED_COMPUTE_UNITS":"0.0","IS_SERVER_LESS":"false","ERROR_CODE":"0","Session Log File Name":"s_mtt_<...>.log"}`; parse the numbers yourself. `transformationEntries[]` items are `{"@type":"transformationLogEntry","txName","txType" (SOURCE/TARGET),"successRows","failedRows","affectedRows"}`, and `state` is 1 SUCCESS, 2 ERRORS (warning), 3 FAILED, 4 NOT STARTED. Use CONSUMED_COMPUTE_UNITS and IS_SERVER_LESS to attribute serverless runs.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
