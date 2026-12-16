---
type: "IDMC Lesson"
title: "PostgreSQL fields in a generated mapping take the connector's type names: bigint, not the int8 alias"
description: "Generated PostgreSQL source, lookup and target fields need the native type names the IDMC PostgreSQL connector reports: `bigint` for a 64-bit integer column, not PostgreSQL's catalog alias `int8` (likewise the connector…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-255"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL fields in a generated mapping take the connector's type names: bigint, not the int8 alias

Generated PostgreSQL source, lookup and target fields need the native type names the IDMC PostgreSQL connector reports: `bigint` for a 64-bit integer column, not PostgreSQL's catalog alias `int8` (likewise the connector's own spellings such as `character_varying` and `timestamp_with_time_zone`). `int8` was not accepted for those fields; `bigint` ran. Copy native types from a designer-built mapping or the connector's field metadata, never from information_schema/pg_catalog short names.

# Evidence

Rebuilt PostgreSQL-reading tasks ran after int8 -> bigint (2026-10-16)[^evidence]

[^evidence]: Field evidence
