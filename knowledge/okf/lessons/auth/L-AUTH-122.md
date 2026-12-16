---
type: "IDMC Lesson"
title: "v2 audit log pages with batchSize and batchId, newest batch first; default is the latest 200 entries"
description: "`GET /api/v2/auditlog` (header `icSessionId`) returns the most recent 200 entries when called without parameters; page with `batchSize=<n>` and `batchId=<k>`, where batchId is a 0-based batch number and 0 is the newest…"
tags: ["auth", "route", "404"]
x-idmc-id: "L-AUTH-122"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 audit log pages with batchSize and batchId, newest batch first; default is the latest 200 entries

`GET /api/v2/auditlog` (header `icSessionId`) returns the most recent 200 entries when called without parameters; page with `batchSize=<n>` and `batchId=<k>`, where batchId is a 0-based batch number and 0 is the newest batch. Rows carry `id`, `username`, `category` (AGENT, AUTH, CONNECTION, USER...), `event` (CREATE, DELETE, UPDATE, RUN, PUBLISH...), `eventParam` (up to 1,024 characters), `objectId`, `objectName`, `entryTime`, `entryTimeUTC`, `message`, `orgId` and `version`. It covers object and admin actions, while securityLog is the v3 canonical log; probe the route on your org first, since [L-AUTH-075](../auth/L-AUTH-075.md) records it as 404 on some orgs.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
