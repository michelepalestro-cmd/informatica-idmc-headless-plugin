---
type: "IDMC Lesson"
title: "Lineage Discovery on an IICS catalog source generates and auto-accepts connection assignments in the scan"
description: "A run of `POST /data360/executable/v1/catalogsource/<id>` with `capabilityNames: ['Metadata Extraction', 'Lineage Discovery']` on an IICS (Data Integration) source reports task steps Candidate Selection, Recommendations…"
tags: ["cdgc", "works"]
x-idmc-id: "L-CDGC-140"
x-idmc-kind: "WORKS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lineage Discovery on an IICS catalog source generates and auto-accepts connection assignments in the scan

A run of `POST /data360/executable/v1/catalogsource/<id>` with `capabilityNames: ['Metadata Extraction', 'Lineage Discovery']` on an IICS (Data Integration) source reports task steps Candidate Selection, Recommendations Generation and Auto Accept Recommendations, each COMPLETED. Connection assignment for the referenced endpoints is then done server-side, with no MCC 'Configure > Lineage' click. Poll `observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY` to see the steps. Recommendations that do not auto-accept still need the MCC page.

# Evidence

Job task hierarchy with the three steps COMPLETED (2026-09-30)[^evidence]

[^evidence]: Field evidence
