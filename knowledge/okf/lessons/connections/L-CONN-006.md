---
type: "IDMC Lesson"
title: "Update a connection by POSTing the full body to /api/v2/connection/<connId>"
description: "`GET /api/v2/connection/<connId>`, change the fields, strip `createTime`, `updateTime`, `createdBy` and `updatedBy`, and POST the whole body back to `/api/v2/connection/<connId>` (there is no PUT on this resource)."
tags: ["connections", "route", "REPO_10200"]
x-idmc-id: "L-CONN-006"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Update a connection by POSTing the full body to /api/v2/connection/<connId>

`GET /api/v2/connection/<connId>`, change the fields, strip `createTime`, `updateTime`, `createdBy` and `updatedBy`, and POST the whole body back to `/api/v2/connection/<connId>` (there is no PUT on this resource). `POST /api/v2/connection` without the id is create-only and fails with REPO_10200 (name already exists) for an existing connection. Read the connection back after the update: a 200 whose value reverts is a silent rejection.

# Evidence

REPO_10200 without the id, 200 with it (2026-08-20); 8 connections updated and tested (2026-09-28)[^evidence]

[^evidence]: Field evidence
