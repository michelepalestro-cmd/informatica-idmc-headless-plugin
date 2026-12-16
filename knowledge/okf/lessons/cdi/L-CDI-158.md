---
type: "IDMC Lesson"
title: "Streamed rows sit in the buffer and cannot be changed at once; write ledgers with load jobs"
description: "Rows written by BigQuery streaming inserts (e.g."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-158"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Streamed rows sit in the buffer and cannot be changed at once; write ledgers with load jobs

Rows written by BigQuery streaming inserts (e.g. per-run lineage rows) sit in the streaming buffer and cannot be updated or deleted by DML right away. Write such ledgers with load jobs (`load_table_from_json`, `WRITE_APPEND`), or schedule corrections later.

# Evidence

first-run row counts needed a delayed backfill; load-job rows were editable immediately[^evidence]

[^evidence]: Field evidence
