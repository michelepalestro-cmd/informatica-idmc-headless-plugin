---
type: "IDMC Lesson"
title: "Measure CDC landing latency per table: `APPENDS()` for inserts, change counters against `__TABLES__` for updates"
description: "Read each row's landed time from BigQuery's `APPENDS()` change-history function on the CDC tables and compare it with the source commit time."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-029"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measure CDC landing latency per table: `APPENDS()` for inserts, change counters against `__TABLES__` for updates

Read each row's landed time from BigQuery's `APPENDS()` change-history function on the CDC tables and compare it with the source commit time. DBMI did not persist its commit timestamp (`OP_CMT_TIME`) and `track_commit_timestamp` was off, so the source row's `created_at` served as the commit proxy. A cheaper check compares the newest source `created_at` with the table's `last_modified_time`. Two methods. (1) Inserts: per row, BigQuery `APPENDS()` `_CHANGE_TIMESTAMP` minus the source `created_at`, excluding rows copied by the initial load. (2) Update-heavy traffic, where insert-based probes see nothing: sample PostgreSQL `pg_stat_user_tables` every 2 s (`n_tup_ins + n_tup_upd + n_tup_del` per table) and note when each counter first moves; poll `<dataset>.__TABLES__` `last_modified_time` every 3 s; the first last-modified after the change is the apply time. A cycle applies tables one after another ([L-DBMI-019](../dbmi-cdc/L-DBMI-019.md)), so report every table, not one, and prove catch-up separately (an audit table's max id equal at the source and in the warehouse). Measured: one task 15-35 s per table; after the hot/cold split 10.7-22.7 s; over 24 h with the split, inserts on five tables landed in an average 25.9 s (fastest 10.0 s, n=305; 20.5 s on the hot table, 26.6-28.9 s on four transaction tables), with a 10-11 s floor on every table; new-entity inserts alone averaged 22.1 s (median 21.2 s, p90 29.7 s, worst 56 s, n=61). Views defined over the CDC tables are evaluated at query time, so a record is visible in them the moment it lands: report them as the CDC figure, not as an extra hop ([L-CDI-206](../cdi/L-CDI-206.md)).

# Evidence

p50 about 20 s (2026-09-27); the counter-versus-__TABLES__ method before and after the hot/cold split (2026-09-28/29); APPENDS() minus created_at over 24 h windows on two days plus three traced records at 13-21 s (2026-10-01)[^evidence]

[^evidence]: Field evidence
