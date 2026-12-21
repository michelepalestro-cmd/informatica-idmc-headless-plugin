---
type: "IDMC Lesson"
title: "File listener REST lives on mftsaas: CRUD, start/stop, status and activityLog"
description: "Base `<serverUrl>/mftsaas/api/v1/` with `IDS-SESSION-ID`."
tags: ["dbmi-cdc", "route"]
x-idmc-id: "L-DBMI-068"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# File listener REST lives on mftsaas: CRUD, start/stop, status and activityLog

Base `<serverUrl>/mftsaas/api/v1/` with `IDS-SESSION-ID`. `GET filelisteners[/<listenerId>]`; create/update/delete on `filelisteners` (body fields include name, agentGroup, connectionType, connection, folderPath, filePattern, patternType, recursive, scheduleDefinition{type, timezone, startDate, endDate, runIndefinitely, startsAt, endsAt, frequency, frequencyUnit}, listenerEvents, stopWhenRulesMet, checkFileStability, notifyExistingFiles). Run control: `POST filelisteners/<id>/start` and `/stop`; status `GET filelisteners/job/<jobId>/status`; run details `GET filelisteners/<runId>/activityLog`. These mftsaas routes are the documented ones; v2 fileListener mounts per pod and licence.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
