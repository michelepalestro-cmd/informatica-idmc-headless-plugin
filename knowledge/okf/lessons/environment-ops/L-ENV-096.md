---
type: "IDMC Lesson"
title: "A Snowflake resource monitor that suspends at its quota stops every IDMC, catalog and BI job on the warehouse"
description: "When a resource monitor with a suspend trigger reaches its credit quota, every client of the warehouse fails at once: the SQL API answers 422 with code 090073 \"Warehouse '<wh>' cannot be resumed because resource monitor…"
tags: ["environment-ops", "gotcha", "422"]
x-idmc-id: "L-ENV-096"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Snowflake resource monitor that suspends at its quota stops every IDMC, catalog and BI job on the warehouse

When a resource monitor with a suspend trigger reaches its credit quota, every client of the warehouse fails at once: the SQL API answers 422 with code 090073 "Warehouse '<wh>' cannot be resumed because resource monitor '<monitor>' has exceeded its quota", and IDMC tasks, catalog profiling and BI extract refreshes on that warehouse fail the same way until an account admin raises the quota or the monitor's period resets. A role without MONITOR on the monitor sees no rows in SHOW RESOURCE MONITORS. A catalog scan with data profiling runs its queries on the connection's warehouse and counts against the quota: size the quota for profiling, or profile only the tables that matter. Newer evidence: [L-ENV-135](../environment-ops/L-ENV-135.md), [L-ENV-136](../environment-ops/L-ENV-136.md).

# Evidence

090073 on every statement after a week of builds and a catalog scan with profiling (2026-10-13)[^evidence]

[^evidence]: Field evidence
