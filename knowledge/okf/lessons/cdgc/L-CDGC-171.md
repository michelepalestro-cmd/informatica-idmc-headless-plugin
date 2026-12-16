---
type: "IDMC Lesson"
title: "A PostgreSQL table with an array column is not profiled at all, while every profiling session reports success"
description: "A PostgreSQL catalog source's Data Profiling ended PARTIAL_COMPLETED after 34 minutes with no message in the job tree, and every `s_cp_*_session.log` on the agent (82 of 82) ended 'Session run completed successfully'."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-171"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A PostgreSQL table with an array column is not profiled at all, while every profiling session reports success

A PostgreSQL catalog source's Data Profiling ended PARTIAL_COMPLETED after 34 minutes with no message in the job tree, and every `s_cp_*_session.log` on the agent (82 of 82) ended 'Session run completed successfully'. The catalog showed exactly the tables that have an array column (`text[]`) with `core.lastProfiledState` 'Not Profiled' and `core.profiled` false: no profiling session was ever created for them. Tables with jsonb columns were profiled. So the connector's habit of skipping array columns drops the whole table. Find such tables with a catalog search on the source for `core.profiled` false and compare their column types; profile a copy in which arrays are cast to text (a landing table or a view added to the scope).

# Evidence

86 tables and views scanned, 82 profiled; the 4 not profiled were the only tables with text[] columns; 37 jsonb columns elsewhere did not block profiling[^evidence]

[^evidence]: Field evidence
