---
type: "IDMC Lesson"
title: "IICS catalog source for CDI lineage: project include filter plus Lineage Discovery"
description: "A source of type `IICS` catalogs Data Integration assets for lineage."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-029"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IICS catalog source for CDI lineage: project include filter plus Lineage Discovery

A source of type `IICS` catalogs Data Integration assets for lineage. Set its Metadata Filter Config to Include / `Data Integration` / `<project>` / `All Types`, enable Metadata Extraction plus Lineage Discovery (without Lineage Discovery there are no connection-assignment recommendations and no stitched lineage), and rescan after adding new task types or lanes. Run it on a runtime environment you control, not a shared demo runtime.

# Evidence

Connection-assignment recommendations appeared only with Lineage Discovery enabled[^evidence]

[^evidence]: Field evidence
