---
type: "IDMC Lesson"
title: "Make full reloads incremental with a watermark MERGE"
description: "Replace truncate-and-reload SQL with a watermark store: read the watermark, MERGE rows whose change timestamp is later than watermark − lookback, then write back `MAX(change timestamp)`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-093"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make full reloads incremental with a watermark MERGE

Replace truncate-and-reload SQL with a watermark store: read the watermark, MERGE rows whose change timestamp is later than watermark − lookback, then write back `MAX(change timestamp)`. The first run backfills and later runs process only the delta. It works for SQL run by a task's `customQuery` as well as for warehouse-native jobs.

# Evidence

proven on a development table (first run backfilled 266,643 rows, later runs processed the delta)[^evidence]

[^evidence]: Field evidence
