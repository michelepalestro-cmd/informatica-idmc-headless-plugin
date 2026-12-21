---
type: "IDMC Lesson"
title: "CDGC lineage parsing of PostgreSQL views fails on ordered-set aggregates and on table names without a schema; the scan ends PARTIAL_COMPLETED while columns and profiles are complete"
description: "A PostgreSQL source whose views include `percentile_cont(...) WITHIN GROUP (ORDER BY ...)` or a table referenced without its schema (resolved by search_path at run time) ends PARTIAL_COMPLETED: the lineage step cannot p…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-178"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC lineage parsing of PostgreSQL views fails on ordered-set aggregates and on table names without a schema; the scan ends PARTIAL_COMPLETED while columns and profiles are complete

A PostgreSQL source whose views include `percentile_cont(...) WITHIN GROUP (ORDER BY ...)` or a table referenced without its schema (resolved by search_path at run time) ends PARTIAL_COMPLETED: the lineage step cannot parse those view definitions, so they get no view-to-table lineage. Columns, keys, profiles and classification of the same views are complete. Read which assets failed before treating such a scan as broken, and schema-qualify every table name in view SQL you control. A rescan does not change the outcome while the view text stays the same.

# Evidence

2 of 67 tables and views in one PostgreSQL source failed lineage parsing (one ordered-set aggregate, one unqualified table name); the source stayed PARTIAL_COMPLETED after a metadata-only rescan; all other assets complete[^evidence]

[^evidence]: Field evidence
