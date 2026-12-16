---
type: "IDMC Lesson"
title: "Generate the STRING raw layer from column metadata; long-text tables get a view instead"
description: "For each landed table, generate a SELECT over the typed landing table: - `JSON_VALUE(col)` for JSON columns; - `FORMAT('%.<scale>f', col)` for scaled numerics; - `FORMAT_TIMESTAMP('%Y-%m-%d %H:%M:%S+00:00', col, 'UTC')`…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-086"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generate the STRING raw layer from column metadata; long-text tables get a view instead

For each landed table, generate a SELECT over the typed landing table: - `JSON_VALUE(col)` for JSON columns; - `FORMAT('%.<scale>f', col)` for scaled numerics; - `FORMAT_TIMESTAMP('%Y-%m-%d %H:%M:%S+00:00', col, 'UTC')` for timestamps (the `%E6S` form when microseconds are non-zero); - `CAST(col AS STRING)` otherwise. Tables with long-text columns do not get a raw task, because an IDMC STRING write would re-cut the text. Their raw object is a view with the same SELECT, recreated by DDL each cycle, after deleting any TABLE standing in its place.

# Evidence

raw-layer text byte-identical to the previous engine's; long-text parity checks passed[^evidence]

[^evidence]: Field evidence
