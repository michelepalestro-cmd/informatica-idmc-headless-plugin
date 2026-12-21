---
type: "IDMC Lesson"
title: "Documented job-history read: cdiinsights-service JobLogEntries (33 days, 500 rows per filter)"
description: "The vendor-documented Operational Insights route is `GET <serverUrl>/cdiinsights-service/api/v1/analytical/Orgs(<orgId>)/JobLogEntries` with `IDS-SESSION-ID` (examples also show icSessionId)."
tags: ["cdi", "route", "500"]
x-idmc-id: "L-CDI-322"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Documented job-history read: cdiinsights-service JobLogEntries (33 days, 500 rows per filter)

The vendor-documented Operational Insights route is `GET <serverUrl>/cdiinsights-service/api/v1/analytical/Orgs(<orgId>)/JobLogEntries` with `IDS-SESSION-ID` (examples also show icSessionId). OData params: `$filter=(endTime ge <ISO>) and (endTime le <ISO>)` (startswith on runtime/agent/asset), a separate non-OData `listFilter=status in (COMPLETED,WARNING,FAILED,END,SUCCESS,STOPPED) and assetType in (MTT,TASKFLOW,MI_TASK,DSS,WORKFLOW,DRS,PCS,DTT,DLT,...)`, `$count=true`, `$top` (max 500), `$skip`, `$orderby`. Only completed jobs, only the last 33 days, at most 500 records for any filter, so slice long windows by endTime. Rows carry logEntryId, assetId, runId, assetName, status, assetType, start/endTime, duration, errorMessage, location, rowsProcessed, successRows, errorRows, runtimeEnvName, startedBy, subtasks, extraData, parent* fields, agentId/agentName, projectName. This is the supported counterpart to the undocumented jls-di JobLogEntries.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
