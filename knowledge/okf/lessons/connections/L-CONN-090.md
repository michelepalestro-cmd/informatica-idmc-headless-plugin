---
type: "IDMC Lesson"
title: "PostgreSQL 15+ logs 'trailing junk after numeric literal' for the connector's foreign-key metadata query: log noise, the run still succeeds"
description: "When the PostgreSQL connector reads table metadata it sends a JDBC-style foreign-key query (`SELECT distinct null as pkcat, n.nspname as pkschema, ..."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-090"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL 15+ logs 'trailing junk after numeric literal' for the connector's foreign-key metadata query: log noise, the run still succeeds

When the PostgreSQL connector reads table metadata it sends a JDBC-style foreign-key query (`SELECT distinct null as pkcat, n.nspname as pkschema, ... CASE f.confdeltype WHEN 'c' THEN 0WHEN 'n' THEN 2 ...`) with a missing space before one WHEN. PostgreSQL 15 and later reject a number followed directly by letters, so the database log shows `ERROR: trailing junk after numeric literal at or near "0WHEN" at character 352` plus the STATEMENT, in bursts of identical pairs about 0.5 s apart, each time the connector reads metadata. The connector carries on without the foreign-key information: in the recorded case the mapping task still succeeded and wrote its rows. Treat these lines as noise, not as the cause of a failure: keep the '0WHEN' text out of database error alerts, and look for another error when a run really fails.

# Evidence

4 ERROR lines on a PostgreSQL 16 server during one mapping-task run that succeeded and wrote its rows (2026-10-04); the same statement and error in bursts of 6 and 16 lines on a second PostgreSQL server (2026-09-30, 2026-10-01)[^evidence]

[^evidence]: Field evidence
