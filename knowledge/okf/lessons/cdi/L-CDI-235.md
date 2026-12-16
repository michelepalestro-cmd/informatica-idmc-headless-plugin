---
type: "IDMC Lesson"
title: "Generate a sampled landing layer from the database catalog and validate it with zero IDMC jobs"
description: "Build each table's field list from `information_schema.columns` filtered by `has_column_privilege(<read role>, <table>, <column>, 'SELECT')`, so column-level grants are respected."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-235"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generate a sampled landing layer from the database catalog and validate it with zero IDMC jobs

Build each table's field list from `information_schema.columns` filtered by `has_column_privilege(<read role>, <table>, <column>, 'SELECT')`, so column-level grants are respected. Give every table a source with an SQL query: simple types keep their type (integer, bigint, numeric(p,s), timestamptz, date; timestamp converted with `AT TIME ZONE 'UTC'`), everything else becomes `::text` with a precision from the measured maximum length, and bytea and free-text bodies are left out. Write the aliases bare (`"col"::text AS col`): PostgreSQL accepts any keyword as a column label after AS, and quoted aliases defeat simple SQL-to-field checks. Sample inside the query with `ORDER BY <time column> DESC NULLS LAST LIMIT $$<cap>`, using one in-out parameter (retention NEVER) per class of table, so scaling up later means changing one value. Before any run, EXPLAIN every query as the read role and run the target DDL inside BEGIN ... ROLLBACK: neither costs a job.

# Evidence

180 queries EXPLAINed clean and the DDL rollback test was clean; then 3 of 3 mapping runs succeeded on the first full attempt with row counts equal to the planned samples[^evidence]

[^evidence]: Field evidence
