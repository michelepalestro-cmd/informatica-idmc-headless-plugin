---
type: "IDMC Lesson"
title: "formatRowNoNewline('JSONEachRow', *) silently picks up a same-named alias of the same SELECT"
description: "In ClickHouse a `*` inside an expression expands to the table's columns, but a column whose name equals an alias defined in the same SELECT resolves to that alias."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-270"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# formatRowNoNewline('JSONEachRow', *) silently picks up a same-named alias of the same SELECT

In ClickHouse a `*` inside an expression expands to the table's columns, but a column whose name equals an alias defined in the same SELECT resolves to that alias. `SELECT lower(hex(SHA256(formatRowNoNewline('JSONEachRow', *)))) AS h, count() AS n FROM t GROUP BY h` on a table with a column `n` hashed count() instead of the column: same row count, different checksum, no error. Build the row JSON in an innermost subquery over the bare table with an alias no table uses (`SELECT ... AS __x_h FROM t`) and aggregate one level up. A same-named alias that the row expression itself depends on fails loudly ('cyclic aliases'), so only the silent case needs this guard.

# Evidence

Reconciliation of a 587-row table: equal counts, identical hash sets after the fix, checksum 10006624177009380784 vs 5883335861068302957 before it (2026-11-01)[^evidence]

[^evidence]: Field evidence
