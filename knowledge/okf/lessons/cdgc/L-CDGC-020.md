---
type: "IDMC Lesson"
title: "Update a catalog source: GET, back up, edit, multipart PUT"
description: "`GET .../ccgf-catalog-source-management/api/v1/datasources/<id>`; save the JSON as the undo file; edit it; strip the read-only fields (`id, createdBy, lastModifiedBy, createdTime, lastModifiedTime, seedVersion`, and for…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-020"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Update a catalog source: GET, back up, edit, multipart PUT

`GET .../ccgf-catalog-source-management/api/v1/datasources/<id>`; save the JSON as the undo file; edit it; strip the read-only fields (`id, createdBy, lastModifiedBy, createdTime, lastModifiedTime, seedVersion`, and for a clone `clonedCatalogSourceId, modelVersion`); send it as multipart part `dataSource` with `PUT .../datasources/<id>` (fall back to PATCH if PUT is refused). Include filters, the Metadata Change Option, profiling filters and lineage filters were changed this way and took effect on the next scan, so a source's object selection and capability configuration are no longer MCC-only.

# Evidence

Filter and change-option edits took effect on the next scans (2026-09-25 bisect helper; 2026-09-28/29 update helper)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-127](../cdgc/L-CDGC-127.md)
