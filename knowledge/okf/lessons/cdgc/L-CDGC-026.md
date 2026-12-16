---
type: "IDMC Lesson"
title: "PostgreSQL catalog filters are schema.*, because the scanner adds connection and database"
description: "A scan that fails with \"None of the Assets met filter criteria\" usually has filters written as `db.schema.*` (for example copied from a Snowflake source)."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL catalog filters are schema.*, because the scanner adds connection and database

A scan that fails with "None of the Assets met filter criteria" usually has filters written as `db.schema.*` (for example copied from a Snowflake source). The PostgreSQL scanner prefixes `<connection>.<database>.` itself, so the filter value must be `schema.*` (e.g. `public.*`). For warehouse sources, confirm the expected form per type: one BigQuery profiling filter was written with both `<dataset>.*` and `<project>.<dataset>.*`.

# Evidence

Two runs FAILED on db.schema.*; COMPLETED after the change[^evidence]

[^evidence]: Field evidence
