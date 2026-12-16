---
type: "IDMC Lesson"
title: "ClickHouse query_log tables[] lists the tables a query reads as well as the one it writes: filter on query_kind and the target before calling a login a writer"
description: "When auditing who writes a table, `system.query_log` rows whose `tables` array contains the table include every SELECT and every INSERT ..."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-116"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse query_log tables[] lists the tables a query reads as well as the one it writes: filter on query_kind and the target before calling a login a writer

When auditing who writes a table, `system.query_log` rows whose `tables` array contains the table include every SELECT and every INSERT ... SELECT that only reads it, so readers show up as 'writers'. Filter on `query_kind IN ('Insert','Alter','Drop','Create','Rename')` and on the statement's target, and use `initial_user` (not `user`) when a remote() or proxy hop is involved. The same audit, done correctly, showed the gold table was written by the publisher login and by the shared admin login; see the 'one door into gold' candidate.

# Evidence

Liveness/writer inventory of 2,437 tables (2026-10-29)[^evidence]

[^evidence]: Field evidence
