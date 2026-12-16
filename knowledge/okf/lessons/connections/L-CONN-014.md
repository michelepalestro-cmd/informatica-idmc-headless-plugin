---
type: "IDMC Lesson"
title: "Test a connection with GET /api/v2/connection/test/<connId>: a free metadata handshake"
description: "`GET <serverUrl>/api/v2/connection/test/<connId>` (header `icSessionId`; some native CCI tests append `?type=TOOLKIT_CCI`, and one July record got 400 without it) returns 200 'test successful' or an error such as 403 AP…"
tags: ["connections", "route", "400", "403", "500", "APP_105060", "APP_21000"]
x-idmc-id: "L-CONN-014"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Test a connection with GET /api/v2/connection/test/<connId>: a free metadata handshake

`GET <serverUrl>/api/v2/connection/test/<connId>` (header `icSessionId`; some native CCI tests append `?type=TOOLKIT_CCI`, and one July record got 400 without it) returns 200 'test successful' or an error such as 403 APP_105060. It is a read-only metadata handshake: no data run, 0 IPU, so it is the tool for reachability matrices across runtime environments. `POST /api/v2/connection/test` returned 500 (APP_21000 seen) and `/api/v2/connection/<connId>/test` 404. The managed MCP `connectionmanagement.test_connection_by_id` is a reliable alternative. `GET /api/v2/connection/<connId>` carries a cached `status` of the last test (success, failed, or absent).

# Evidence

200 'test successful' on dozens of connections (2026-06-27 to 2026-09-28); POST variants 500/404[^evidence]

[^evidence]: Field evidence
