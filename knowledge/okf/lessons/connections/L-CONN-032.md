---
type: "IDMC Lesson"
title: "truncateTarget is not a reliable reload switch on any connector seen"
description: "BigQuery V2 targets appended on some tasks despite `truncateTarget=true` (July; the later BigQuery path uses `$Target$.oprRuntimeAttrs` `writeDisposition: \"Write truncate\"`); a ClickHouse JDBC V2 target reported SUCCESS…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-032"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# truncateTarget is not a reliable reload switch on any connector seen

BigQuery V2 targets appended on some tasks despite `truncateTarget=true` (July; the later BigQuery path uses `$Target$.oprRuntimeAttrs` `writeDisposition: "Write truncate"`); a ClickHouse JDBC V2 target reported SUCCESS with 0 rows when it was true; JDBC V2 targets ignore it (use the `Pre SQL` runtime attribute, [L-CONN-056](../connections/L-CONN-056.md)); on a PostgreSQL target it was observed ignored (a rerun of the same file posted 0 new rows), yet a posting task built with `truncateTarget=true` was flagged as able to wipe its system-of-record table. Do not rely on it either way: truncate explicitly (pre-SQL or a TRUNCATE step) for full reloads, keep postings idempotent in the database (for example a BEFORE INSERT trigger that skips existing business keys), and verify row counts. Refined: on PostgreSQL the writer attribute `TruncateTable = YES` does truncate ([L-CDI-331](../cdi/L-CDI-331.md)); what was observed ignored is the flag.

# Evidence

Doubled gold tables (2026-07-04); 0-row SUCCESS (2026-08-19); PG rerun posted 0 rows (2026-09-24); risk flag in a code review (2026-09-28)[^evidence]

[^evidence]: Field evidence
