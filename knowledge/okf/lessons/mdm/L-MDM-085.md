---
type: "IDMC Lesson"
title: "Mapping-based mastering on ClickHouse ran 10-100x slower than in-warehouse SQL on full rebuilds; it is viable only when each cycle processes the changed ~1%"
description: "Measured from ClickHouse system.query_log on the same server: IDMC mappings writing over JDBC V2 reached about 1,100-18,000 rows/s (all tasks together), while set-based SQL inside ClickHouse wrote 124,000-660,000 rows/s…"
tags: ["mdm", "perf"]
x-idmc-id: "L-MDM-085"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mapping-based mastering on ClickHouse ran 10-100x slower than in-warehouse SQL on full rebuilds; it is viable only when each cycle processes the changed ~1%

Measured from ClickHouse system.query_log on the same server: IDMC mappings writing over JDBC V2 reached about 1,100-18,000 rows/s (all tasks together), while set-based SQL inside ClickHouse wrote 124,000-660,000 rows/s, because without pushdown every row leaves the database, crosses the agent's engine and comes back. A full rebuild of the whole table through mappings would take about 8-25 h per pass against about 4 h/day for the SQL. Only about 1% of golden rows changed per build, and that slice (under a million rows) takes roughly 1-13 minutes in IDMC. Design a mapping-based master as incremental from day one (input fingerprint; re-run match and survivorship only for touched entities); do not compare IDMC with SQL on full rebuilds. Refines [L-AGENT-118](../agent/L-AGENT-118.md).

# Evidence

IDMC: standardization of a few hundred million rows in 5.8 h (about 1,400 rows/INSERT), merge routing of tens of millions in 7.4 h (200 rows/INSERT); SQL: billions of rows in under an hour to a few hours of query time; under 1% of rows changed per build, yet billions of rows rewritten a day[^evidence]

[^evidence]: Field evidence
