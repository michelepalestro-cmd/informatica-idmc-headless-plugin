---
type: "IDMC Lesson"
title: "Bulk-accepting CLAIRE-generated classifications has no public data360 REST path"
description: "CLAIRE-generated data-element classifications carry `core.generatedClassification`; nothing on the data360 plane flipped them to `core.acceptedClassification`: `POST /data360/classification/api/v1/accept`, `/dataclassif…"
tags: ["cdgc", "wall", "404"]
x-idmc-id: "L-CDGC-061"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk-accepting CLAIRE-generated classifications has no public data360 REST path

CLAIRE-generated data-element classifications carry `core.generatedClassification`; nothing on the data360 plane flipped them to `core.acceptedClassification`: `POST /data360/classification/api/v1/accept`, `/dataclassification/.../accept`, `PUT .../status` and `/catalog/.../accept` all 404, `POST /public/core/v3/objects` 405, per-object PATCH 404 (37+ variants). In that tenant the UI auto-applied them and offered only a per-item Dismiss (X). The bulk lever is the catalog source's Data Classification capability (auto-accept threshold) applied on a re-scan. Not re-probed in September 2026 against the content-API segments; manual curation ([L-CDGC-060](../cdgc/L-CDGC-060.md)) and the browser-captured Classification Promotion job ([L-CDGC-063](../cdgc/L-CDGC-063.md)) are the known partial routes.

# Evidence

404/405 on 37+ variants on the data360 and catalog-source planes; browser check of the UI controls[^evidence]

[^evidence]: Field evidence
