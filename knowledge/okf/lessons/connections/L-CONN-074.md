---
type: "IDMC Lesson"
title: "Fabric warehouse SQL quirks that affect IDMC pre/post SQL and verification"
description: "Fabric DW DDL is eventually consistent: reuse after DROP/CREATE fails with 2714 or lags, so TRUNCATE and reuse tables and drop stale dependent views before reloads."
tags: ["connections", "perf", "FABRICDW_10000"]
x-idmc-id: "L-CONN-074"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fabric warehouse SQL quirks that affect IDMC pre/post SQL and verification

Fabric DW DDL is eventually consistent: reuse after DROP/CREATE fails with 2714 or lags, so TRUNCATE and reuse tables and drop stale dependent views before reloads. Load with multi-row `INSERT ... VALUES` (pyodbc `executemany` is unusably slow; statements have a 2,100 bind-parameter limit) and count with `SELECT COUNT(*)` (`sys.partitions` can be stale). Replace per-table COUNT monitoring with one batched metadata query to keep a small capacity out of throttling. `FABRICDW_10000 Invalid operation field name <column>` points at a specific column of the Fabric source. SQL that runs on a Fabric warehouse (pre/post SQL, target DDL, verification and contract queries) must stay inside Fabric DW's T-SQL subset: declare timestamps as DATETIME2(6) (the legacy DATETIME type and precision above 6 were refused), replace QUALIFY with ROW_NUMBER() in a CTE or subquery filtered outside, and replace REGEXP_* with LIKE/PATINDEX or move the regex upstream into the source customQuery, which runs in the source engine's dialect ([L-CDI-023](../cdi/L-CDI-023.md)). Validate each statement by materializing it once on Fabric before it goes into a task or a dashboard.

# Evidence

Direct loader and monitor rewrites (2026-07-04 to 2026-07-09); an 18-statement contract cleaned of DATETIME, QUALIFY and REGEXP and validated 18/18 by materializing each statement (2026-07-09)[^evidence]

[^evidence]: Field evidence
