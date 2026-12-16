---
type: "IDMC Lesson"
title: "Table lineage from a v3 mapping export: bin/@3.bin JSON transformations and saas:@ connection refs"
description: "Export mappings with POST /public/core/v3/export (batches of up to ~1000 ids), poll, download, and in each inner dTemplate zip read bin/@3.bin (bin/@2.bin is a preview image) as UTF-8 JSON."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-316"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Table lineage from a v3 mapping export: bin/@3.bin JSON transformations and saas:@ connection refs

Export mappings with POST /public/core/v3/export (batches of up to ~1000 ids), poll, download, and in each inner dTemplate zip read bin/@3.bin (bin/@2.bin is a preview image) as UTF-8 JSON. content.transformations[] entries with a dataAdapter give object name/objectName/label, dbSchema and connectionId 'saas:@<federatedId>', and $$class marks source or target. Resolve the federated id against /api/v2/connection connParams['Connection Type'] for the platform. Taskflow step order comes from the exported .TASKFLOW.xml taskflowModel (start/service/end nodes linked by link targetId). Filter bundle objects by path 'Add-On Bundles/' or updatedBy 'bundle-license-notifier'. Refines [L-CDI-027](../cdi/L-CDI-027.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
