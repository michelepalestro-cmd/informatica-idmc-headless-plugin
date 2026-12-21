---
type: "IDMC Lesson"
title: "PostgreSQL n_live_tup can be stale by orders of magnitude: count rows before planning a landing or a profile"
description: "In a PostgreSQL database that was restored or bulk-loaded without a later ANALYZE, `pg_stat_user_tables.n_live_tup` read 2 for a table holding about 1,130 rows."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-091"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL n_live_tup can be stale by orders of magnitude: count rows before planning a landing or a profile

In a PostgreSQL database that was restored or bulk-loaded without a later ANALYZE, `pg_stat_user_tables.n_live_tup` read 2 for a table holding about 1,130 rows. A plan built on those statistics would have treated 34 of 75 non-empty tables as empty. When row counts decide what to land, profile or skip, use `count(*)` (cheap on small tables), and check `last_analyze` / `last_autoanalyze`: stale statistics also mislead the query planner, so fix them at the source.

# Evidence

41 non-empty tables by n_live_tup against 75 by count(*) in one database[^evidence]

[^evidence]: Field evidence
