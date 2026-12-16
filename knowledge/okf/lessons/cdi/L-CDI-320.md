---
type: "IDMC Lesson"
title: "Poll a code task job: CodeTask/JobStatus, then logservice logs and callback"
description: "`GET <serverUrl>/disnext/api/v1/CodeTask/JobStatus/<jobId>` (IDS-SESSION-ID) returns executionState (QUEUED, RUNNING, SUCCEEDED, FAILED, CANCELLED), sessionLogUrl, firstErrorMessage and, on serverless, assignedServerles…"
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-320"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Poll a code task job: CodeTask/JobStatus, then logservice logs and callback

`GET <serverUrl>/disnext/api/v1/CodeTask/JobStatus/<jobId>` (IDS-SESSION-ID) returns executionState (QUEUED, RUNNING, SUCCEEDED, FAILED, CANCELLED), sessionLogUrl, firstErrorMessage and, on serverless, assignedServerlessComputeUnits / consumedServerlessComputeUnits. Session logs: `GET <serverUrl>/logservice/api/v1/jobs/<jobId>/logs`; Spark task result: `GET <serverUrl>/logservice/api/v1/jobs/<jobId>/callback`, whose callbackBody is an escaped JSON string carrying taskId, executionId, sessionLogUrl and executionState. Parse callbackBody twice.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
