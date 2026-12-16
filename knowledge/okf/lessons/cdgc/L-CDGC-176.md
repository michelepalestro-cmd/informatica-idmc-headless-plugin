---
type: "IDMC Lesson"
title: "A PostgreSQL table with an enum (user-defined type) column is not profiled either; profile a copy with the enum cast to text"
description: "Same symptom as array columns (L-CDGC-171): in a PostgreSQL catalog source of 128 tables, every non-empty table that has a column of a user-defined enum type (for example a status or kind column) ended `core.lastProfile…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-176"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A PostgreSQL table with an enum (user-defined type) column is not profiled either; profile a copy with the enum cast to text

Same symptom as array columns ([L-CDGC-171](../cdgc/L-CDGC-171.md)): in a PostgreSQL catalog source of 128 tables, every non-empty table that has a column of a user-defined enum type (for example a status or kind column) ended `core.lastProfiledState` 'Not Profiled' while the scan reported PARTIAL_COMPLETED and no failed session. Seven of seven such tables were skipped, including the core booking and payment tables, while tables with jsonb columns profiled. Find them by joining the source's `core.profiled` false assets with `information_schema.columns.data_type = 'USER-DEFINED'`; profile a landed copy (enum landed as text) or a view that casts the enum with `::text`.

# Evidence

7 of 7 non-empty tables with enum columns not profiled in one PostgreSQL source; no table with an enum column was profiled; jsonb tables profiled[^evidence]

[^evidence]: Field evidence
