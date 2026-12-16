---
type: "IDMC Lesson"
title: "A scan can overwrite curated descriptions when the source object has none"
description: "A later scan may replace catalog-side descriptions with the source's blank description."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-055"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A scan can overwrite curated descriptions when the source object has none

A later scan may replace catalog-side descriptions with the source's blank description. Also set descriptions in the source system (warehouse dataset, table and view descriptions; CRM field help) so rescans carry them, and re-run the idempotent curation script after every scan of that source.

# Evidence

Curated descriptions reverted after a scan[^evidence]

[^evidence]: Field evidence
