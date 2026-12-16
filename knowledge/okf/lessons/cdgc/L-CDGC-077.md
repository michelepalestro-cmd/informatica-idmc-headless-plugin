---
type: "IDMC Lesson"
title: "Measure coverage from search counts and state the grain"
description: "Count hits with `core.profiled=True` for profiling coverage and with `core.generatedClassification` present for CLAIRE coverage; use `core.Resource` hits and per-class aggregates to count sources, tables, columns, keys…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-077"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measure coverage from search counts and state the grain

Count hits with `core.profiled=True` for profiling coverage and with `core.generatedClassification` present for CLAIRE coverage; use `core.Resource` hits and per-class aggregates to count sources, tables, columns, keys and schemas; check `lastScanned` to prove a scan ran rather than a configured-only source. Asset-grain and column-grain counts differ (e.g. 1,755 profiled assets vs 671 profiled columns) and the search total caps at 10,000, so name the grain and aggregate per class.

# Evidence

Counts reconciled against scanner logs and per-source totals[^evidence]

[^evidence]: Field evidence
