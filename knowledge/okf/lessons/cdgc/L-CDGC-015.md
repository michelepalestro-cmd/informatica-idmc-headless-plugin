---
type: "IDMC Lesson"
title: "Build a create body by cloning a working source of the same type and remapping every id"
description: "GET a working source of the same type and keep `name, description, type, endOfLife, custom, overrides, typeOptions, capabilities, typeCapabilities, globalConfigOptions, customAttributes`."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-015"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build a create body by cloning a working source of the same type and remapping every id

GET a working source of the same type and keep `name, description, type, endOfLife, custom, overrides, typeOptions, capabilities, typeCapabilities, globalConfigOptions, customAttributes`. Drop `id, createdBy, lastModifiedBy, createdTime, lastModifiedTime, seedVersion, clonedCatalogSourceId, modelVersion` (and `isDeleted`). Remap the connection id (`typeOptions` > `ConnectionId`), the runtime environment (`globalConfigOptions` > Execution > Runtime Settings > `Runtime Environment`) and any catalog id, then string-scan the JSON and assert that no old-org or old-connection id remains. A clone helper that captured but never swapped its connection argument once created a source still bound to the old warehouse.

# Evidence

Created sources verified by GET with no source-org ids left; the earlier clone bug found by read-back[^evidence]

[^evidence]: Field evidence
