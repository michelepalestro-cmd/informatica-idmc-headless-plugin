---
type: "IDMC Lesson"
title: "ClickHouse MATERIALIZED columns are evaluated without short-circuit on INSERT: if(cond, cheap, heavy) pays for heavy on every row"
description: "A MATERIALIZED expression `if(record_kind = '<kind>', <empty>, <heavy array/lambda expression>)` still evaluates the heavy branch for every inserted row: the INSERT default-evaluation path does not use lazy (short-circu…"
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-268"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse MATERIALIZED columns are evaluated without short-circuit on INSERT: if(cond, cheap, heavy) pays for heavy on every row

A MATERIALIZED expression `if(record_kind = '<kind>', <empty>, <heavy array/lambda expression>)` still evaluates the heavy branch for every inserted row: the INSERT default-evaluation path does not use lazy (short-circuit) execution, and `short_circuit_function_evaluation = 'force_enable'` at query or session level does not change it (an arrayMap in the skipped branch still raised 'Arrays passed to arrayMap must have equal size'). The same expression in a SELECT is lazy (0.16 s instead of 2.8 s for 40,000 rows). Measured on a JDBC V2 target: four completeness columns built from arrays over ~660 fields took 11.4 s of a 15 s single-threaded insert of 40,000 rows, which made the target's insert CPU the bottleneck of every writer lane. Keep heavy derivations out of MATERIALIZED columns of high-volume tables, or compute them in a SELECT path (for example a materialized view over a Null-engine landing table, inserting with insert_allow_materialized_columns = 1; not yet proven).

# Evidence

Null-engine benchmark of 40,000 captured rows: 9.3-11 s with the columns, 0.05 s without; per-expression SELECT timings 5.6 / 2.8 / 2.9 / 0.1 s (2026-11-01)[^evidence]

[^evidence]: Field evidence
