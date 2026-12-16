---
type: "IDMC Lesson"
title: "Start the import on `/import/<jobId>` (not `/import/package/<jobId>`), then poll and read the log"
description: "`POST /public/core/v3/import/<jobId>` with `{\"name\":\"<name>\",\"importSpecification\":{\"defaultConflictResolution\":\"REUSE\",\"includeObjects\":[]}}` (or `OVERWRITE`) starts the staged import; `POST /import/package/<jobId>` is…"
tags: ["migration", "route", "404"]
x-idmc-id: "L-MIG-010"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Start the import on `/import/<jobId>` (not `/import/package/<jobId>`), then poll and read the log

`POST /public/core/v3/import/<jobId>` with `{"name":"<name>","importSpecification":{"defaultConflictResolution":"REUSE","includeObjects":[]}}` (or `OVERWRITE`) starts the staged import; `POST /import/package/<jobId>` is 404 'No static resource'. Poll `GET /public/core/v3/import/<jobId>` until `status.state` leaves IN_PROGRESS, QUEUED or NOT_STARTED (then SUCCESSFUL, FAILED or PARTIAL). The success envelope has `objects:null` unless you add `?expand=objects`, which returns per-object `sourceObject`, `targetObject` and `status` ('Create object' or 'Reuse existing object'); `targetObject.id` came back null, so read target ids from the target's objects list. `GET /public/core/v3/import/<jobId>/log` (Accept `*/*`) returns the log; a 214-object import ran about 3.5 minutes.

# Evidence

import SUCCESSFUL with 180 created and 34 reused (2026-09-28)[^evidence]

[^evidence]: Field evidence
