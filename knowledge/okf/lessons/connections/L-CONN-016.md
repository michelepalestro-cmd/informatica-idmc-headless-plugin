---
type: "IDMC Lesson"
title: "Connection and connector reads"
description: "`GET /api/v2/connection` lists connections (with the cached test `status`); `GET /api/v2/connection/<connId>` reads one; `GET /api/v2/connection/source/<connId>?type=table` browses source objects (200 or 403 per connect…"
tags: ["connections", "route", "403"]
x-idmc-id: "L-CONN-016"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Connection and connector reads

`GET /api/v2/connection` lists connections (with the cached test `status`); `GET /api/v2/connection/<connId>` reads one; `GET /api/v2/connection/source/<connId>?type=table` browses source objects (200 or 403 per connection, and it can surface target-side errors such as a throttled warehouse), but it can also return 200 with an empty list for a working connection (two native PostgreSQL connections whose databases held tables, a known-good BigQuery connection), so an empty browse proves nothing: confirm objects through a consumer (profile source fields, a mapping preview, a catalog Metadata Extraction); `GET /api/v2/connector` returns the connector type catalog; `GET /api/v2/connector/metadata?connectorName=<name>` returns a connector's schema, and `200 []` means the connector is not activated. The v3 `/public/core/v3/connections` path is 404: connections are v2 only. To prove that a connection test really reached the database and was not a cached status, diff the database's own counters around `GET /api/v2/connection/test/<connId>`: on PostgreSQL the test opened one session and committed about 8 transactions (`pg_stat_database.sessions` +1, `xact_commit` +8) in 1.4 s.

# Evidence

200 live (2026-07-04 to 2026-07-25); browse 200 [] with and without ?type=table on two working PostgreSQL connections, the test 200 in 1.4 s with sessions 10 -> 11 and xact_commit +8 (2026-10-03)[^evidence]

[^evidence]: Field evidence
