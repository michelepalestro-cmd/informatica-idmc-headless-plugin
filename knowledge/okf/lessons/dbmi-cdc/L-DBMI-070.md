---
type: "IDMC Lesson"
title: "File ingestion history and per-file events: mftsaas mitasks/activityLog v1 (taskId or runId) and v2 (all jobs, file events)"
description: "On the pod host (no /saas) with IDS-SESSION-ID: `GET /mftsaas/api/v1/mitasks/activityLog?taskId=<id>|runId=<id>&offset=<n>&rowLimit=<n>` (one of taskId or runId required; rowLimit default 25, max 100)."
tags: ["dbmi-cdc", "route"]
x-idmc-id: "L-DBMI-070"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# File ingestion history and per-file events: mftsaas mitasks/activityLog v1 (taskId or runId) and v2 (all jobs, file events)

On the pod host (no /saas) with IDS-SESSION-ID: `GET /mftsaas/api/v1/mitasks/activityLog?taskId=<id>|runId=<id>&offset=<n>&rowLimit=<n>` (one of taskId or runId required; rowLimit default 25, max 100). The v2 form `GET /mftsaas/api/v2/mitasks/activityLog` lists all file ingestion jobs and adds `jobType`, `fetchFileEvents=true` and `fileEventsLimit` (default 100, max 1000) to return the per-file transfer events; the response carries totaljobCount for paging. Job logs: `GET /mftsaas/api/v1/job/<runId>/logs`. Refines [L-DBMI-061](../dbmi-cdc/L-DBMI-061.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
