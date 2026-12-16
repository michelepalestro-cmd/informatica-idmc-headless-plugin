---
type: "IDMC Lesson"
title: "JDBC V2 writer: rows per INSERT = min(writer batch size, rows per DTM block); wide ports and the 200-row default make a ClickHouse write storm"
description: "A JDBC V2 target sends one INSERT per writer batch, and a batch never spans DTM buffer blocks."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-262"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 writer: rows per INSERT = min(writer batch size, rows per DTM block); wide ports and the 200-row default make a ClickHouse write storm

A JDBC V2 target sends one INSERT per writer batch, and a batch never spans DTM buffer blocks. With the writer batch size left at 0 the writer uses 200 rows; with a large batch size the block caps it: rows per block = `Default buffer block size` / declared row width (string precision x 2 bytes). A mapping that carried a 128K-character JSON port wrote 60-82 rows per INSERT (about 52 inserts per second, about 150 rows per second per task, a new ClickHouse part per insert). Fix: keep ports narrow (no raw payload through the DTM unless needed), set the task session properties `DTM buffer size` (1-2 GB) and `Default buffer block size` (32-64 MB) on the v2 task (`sessionProperties`), and set the target's `writeOptions.batchSize` (10,000-20,000). Rows per INSERT went 200 -> 2,108 (wide golden rows) and about 10,000 (narrow cross-reference rows). Raise the DTM Java heap at the same time (next lesson).

# Evidence

query_log written_rows per INSERT measured before/after on the same target: 60-82, 200, 2,108, ~9,957 (2026-11-01)[^evidence]

[^evidence]: Field evidence
