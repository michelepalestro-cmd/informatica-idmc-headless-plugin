---
type: "IDMC Lesson"
title: "An unknown field in a search query returns 500, not 400"
description: "The search API answers 500 for an unknown field name, which reads like an outage (a false red)."
tags: ["cdgc", "gotcha", "500"]
x-idmc-id: "L-CDGC-076"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An unknown field in a search query returns 500, not 400

The search API answers 500 for an unknown field name, which reads like an outage (a false red). Use exact field names: `core.profiled=True` for profiling status (200 with real counts), and `core.generatedClassification` / `core.acceptedClassification` for classification (the direct `/data360/classification/api/v1/classifications` read 404s).

# Evidence

Wrong field = 500; `core.profiled` = 200 with 1,755 profiled / 9,070 not[^evidence]

[^evidence]: Field evidence
