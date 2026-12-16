---
type: "IDMC Lesson"
title: "A ClickHouse Join-engine table cannot be a source query; read its persisted data file instead"
description: "`SELECT ..."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-269"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A ClickHouse Join-engine table cannot be a source query; read its persisted data file instead

`SELECT ... FROM <join table>` on a multi-key ClickHouse Join engine (`Join(ANY, LEFT, k1, k2)`) fails in the mapping's source with 'Code: 121 ... Unsupported JOIN keys of type hashed in StorageJoin (UNSUPPORTED_JOIN_KEYS)', also with an explicit column list. Its rows persist in `<data_path>/<n>.bin` (from system.tables.data_paths) as compressed Native: decompress with `clickhouse compressor --decompress < 1.bin > <name>.native`, place it under user_files and read `file('<dir>/<name>.native', 'Native', '<column structure>')`; the row count equals system.tables.total_rows. Reading through joinGetOrNull over a key source misses keys whose base rows changed after the Join was built.

# Evidence

file() read returned 109,151 and 29,544 rows = total_rows of both Join tables; joinGetOrNull over the base table returned 109,096 (2026-11-01)[^evidence]

[^evidence]: Field evidence
