---
type: "IDMC Lesson"
title: "Route 5: synthesize real multi-transformation mappings as IMF JSON and import them"
description: "Write a JSON spec of nodes (`source` query or table, `expression`, `filter`, `router`, `joiner`, `aggregator`, `sorter`, `target`) and links."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-033"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Route 5: synthesize real multi-transformation mappings as IMF JSON and import them

Write a JSON spec of nodes (`source` query or table, `expression`, `filter`, `router`, `joiner`, `aggregator`, `sorter`, `target`) and links. Generate the IMF template JSON, package it as a DTEMPLATE, and import it (REUSE first, OVERWRITE to rebuild under the same GUID). Wrap it in a v2 task with `{mappingId, runtimeEnvironmentId}`, move it into the folder, run it and check parity. The mappings show real transformations on the canvas. Proven: warehouse query/table sources, BigQuery targets, Expression, Router, Joiner and Aggregator, plus PostgreSQL-source ingest mappings in parity runs.

# Evidence

11 mappings imported SUCCESSFUL, two-way EXCEPT DISTINCT = 0 against the live SQL, and an idempotency double run[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-174](../cdi/L-CDI-174.md)
* [L-CDI-191](../cdi/L-CDI-191.md)
