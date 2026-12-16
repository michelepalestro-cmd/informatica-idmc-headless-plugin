---
type: "IDMC Lesson"
title: "Connection data preview and field routes; database objects need DB/SCHEMA/TABLE"
description: "`GET <serverUrl>/api/v2/connection/{source|target}/{<connId>|name/<connName>}/{datapreview|field}/<objectName>` returns sample rows or field metadata."
tags: ["connections", "route", "403"]
x-idmc-id: "L-CONN-147"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connection data preview and field routes; database objects need DB/SCHEMA/TABLE

`GET <serverUrl>/api/v2/connection/{source|target}/{<connId>|name/<connName>}/{datapreview|field}/<objectName>` returns sample rows or field metadata. For database connectors (Snowflake) objectName must be the qualified `DB/SCHEMA/TABLE`: a bare table name answers 403 'Invalid Object Path Format'. A target datapreview is a cheap read-only smoke test after a credential or key-pair change: it opens a real session through the connection without running a job.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
