---
type: "IDMC Lesson"
title: "Truncate-then-reload flaps to 0 rows for readers mid-run"
description: "A mapping that truncates its target and then reloads it non-transactionally leaves a window where readers see 0 rows."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-168"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Truncate-then-reload flaps to 0 rows for readers mid-run

A mapping that truncates its target and then reloads it non-transactionally leaves a window where readers see 0 rows. For tables read continuously, load a staging table and swap or rename, or reload inside a transaction, and resample during runs to catch it.

# Evidence

live resampling caught a dimension at 0 rows mid-reload[^evidence]

[^evidence]: Field evidence
