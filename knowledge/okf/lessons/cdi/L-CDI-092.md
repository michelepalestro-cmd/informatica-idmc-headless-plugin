---
type: "IDMC Lesson"
title: "Incremental append: insert only new ids with an anti-join and a dedupe"
description: "For append-only feeds: `operationType='Insert'`, `oprRuntimeAttrs.writeDisposition='Write append'`, `newObject=false`, and a `customQuery` that LEFT JOINs the target over a lookback window and keeps only ids not already…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-092"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Incremental append: insert only new ids with an anti-join and a dedupe

For append-only feeds: `operationType='Insert'`, `oprRuntimeAttrs.writeDisposition='Write append'`, `newObject=false`, and a `customQuery` that LEFT JOINs the target over a lookback window and keeps only ids not already present, deduplicated with `QUALIFY ROW_NUMBER() OVER (PARTITION BY <id> ORDER BY <ts>) = 1`. Re-runs and overlapping schedules never duplicate rows.

# Evidence

idempotent loads verified on a 5-minute feed and on hourly snapshot tasks[^evidence]

[^evidence]: Field evidence
