---
type: "IDMC Lesson"
title: "A source-query literal aliased with a column's name turns the WHERE off on ClickHouse, so the job reads every row"
description: "A mapping or class source query written as `SELECT '<value>' AS <col>, ..."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-337"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-18"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-18"}]
stale_after: "2027-03-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A source-query literal aliased with a column's name turns the WHERE off on ClickHouse, so the job reads every row

A mapping or class source query written as `SELECT '<value>' AS <col>, ... FROM <table> WHERE <col> = '<value>'` runs on ClickHouse, which resolves SELECT aliases inside WHERE: the filter compares the literal with itself, is always true, and the IDMC job reads the whole table while every row is labelled with the literal. Fix: never alias a literal with a column's name; filter on the table's column by its qualified name (`<alias>.<col>`). Verify before the first job: count the source query's rows grouped by the filtered column (one group, the expected count). Refines [L-CDI-270](../cdi/L-CDI-270.md) (a same-named alias picked up by formatRowNoNewline).

# Evidence

proven 2026-11-18: one job read about 10.1M rows of every partition instead of one; its output batch was deleted[^evidence]

[^evidence]: Field evidence
