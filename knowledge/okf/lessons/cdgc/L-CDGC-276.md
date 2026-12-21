---
type: "IDMC Lesson"
title: "Publish a data product catalog-first: two-phase xlsx import (systems/datasets, then columns), wait on each job, then Marketplace"
description: "A provisioning plugin that publishes data products orders the work strictly: optionally re-scan the mapped catalog source (`POST data360/executable/v1/catalogsource/<id>` {capabilityNames:[\"Metadata Extraction\"]} -> 201…"
tags: ["cdgc", "pattern"]
x-idmc-id: "L-CDGC-276"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publish a data product catalog-first: two-phase xlsx import (systems/datasets, then columns), wait on each job, then Marketplace

A provisioning plugin that publishes data products orders the work strictly: optionally re-scan the mapped catalog source (`POST data360/executable/v1/catalogsource/<id>` {capabilityNames:["Metadata Extraction"]} -> 201), import systems and datasets with one bulk-import xlsx, poll `observable/v1/jobs/<id>` (30 s interval, 10 min cap), then import technical data elements (columns) in a second xlsx, then create the Marketplace collection, delivery targets and data assets that reference the catalog assets by name. Marketplace creation fails if the catalog asset is not yet searchable. A column-import failure is fatal only in strict mode; otherwise systems exist without column links, so report it. Refines [L-CDGC-258](../cdgc/L-CDGC-258.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
