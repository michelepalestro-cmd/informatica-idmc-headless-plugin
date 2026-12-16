---
type: "IDMC Lesson"
title: "Monitor jobs of every type from jls-di JobLogEntries with the session as a USER_SESSION cookie plus a double-submit XSRF_TOKEN"
description: "`GET https://<pod>.<domain>.informaticacloud.com/jls-di/api/v1/Orgs('<orgUuid>')/JobLogEntries?$top=<n>&$skip=<m>&$orderby=<f>&$filter=(status eq 'RUNNING' or status eq 'QUEUED') and (assetType eq 'MTT') and (contains(a…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-306"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Monitor jobs of every type from jls-di JobLogEntries with the session as a USER_SESSION cookie plus a double-submit XSRF_TOKEN

`GET https://<pod>.<domain>.informaticacloud.com/jls-di/api/v1/Orgs('<orgUuid>')/JobLogEntries?$top=<n>&$skip=<m>&$orderby=<f>&$filter=(status eq 'RUNNING' or status eq 'QUEUED') and (assetType eq 'MTT') and (contains(assetName,'<x>')) and (startTime ge <ts>) and (contains(runtimeEnvName,'<re>'))` returns `{value:[...]}` for all job types, taskflows included. Auth in the CLI: `Cookie: USER_SESSION=<v3 sessionId>; XSRF_TOKEN=<random>` plus the header `XSRF_TOKEN: <same random>`, an alternative to the KB's `IDS-SESSION-ID`. Pre-encode `$filter` in the URL. Each row's `extraData` is a JSON string: `pid` is the process id for a TASKFLOW, and `saasTaskId` is the v2 task id otherwise. Other filterable fields: `errorMessage`, `location`. The CLI marks this as experimental and unsupported. Refines [L-DQ-106](../dq-profiling/L-DQ-106.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
