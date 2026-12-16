---
type: "IDMC Lesson"
title: "ClickHouse type quirks through JDBC V2"
description: "A ClickHouse `String` reports JDBC precision 0, so the mapping designer refuses to save ('Length/Precision must be greater than 0') and a target selected while precision was 0 fails at run time; Edit Metadata changes do…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-055"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse type quirks through JDBC V2

A ClickHouse `String` reports JDBC precision 0, so the mapping designer refuses to save ('Length/Precision must be greater than 0') and a target selected while precision was 0 fails at run time; Edit Metadata changes do not persist. Fix at the source with `toFixedString(col, N)` in the query (the JDBC V2 writer strips the NUL padding, so a plain String target lands clean values), or on the target by recreating the empty table with FixedString(N) columns, selecting the target, then recreating it as String and running without re-selecting (or use a create-new-at-runtime target). `UInt64` reads as NULL: cast with `toInt64`. `DateTime` and `DateTime64(6)` pass through. ClickHouse forbids `ALTER ... MODIFY COLUMN` on an ORDER BY key column (error 524), so use DROP and CREATE and confirm `SHOW CREATE TABLE` matches afterwards.

# Evidence

Full-row 0-diff on every mart; no NUL padding (2026-08-19/20)[^evidence]

[^evidence]: Field evidence
