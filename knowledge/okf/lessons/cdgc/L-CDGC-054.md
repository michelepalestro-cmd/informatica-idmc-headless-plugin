---
type: "IDMC Lesson"
title: "Write the data dictionary: PATCH asset descriptions"
description: "Harvest the source first so the column assets exist, resolve each column's `core.identity` by search (L-CDGC-057), then `PATCH .../data360/content/v1/assets/<identity>?scheme=internal` with `[{\"operation\":\"replace\",\"seg…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-054"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Write the data dictionary: PATCH asset descriptions

Harvest the source first so the column assets exist, resolve each column's `core.identity` by search ([L-CDGC-057](../cdgc/L-CDGC-057.md)), then `PATCH .../data360/content/v1/assets/<identity>?scheme=internal` with `[{"operation":"replace","segment":"summary","attributes":{"core.description":"<text>"}}]`. The same works for catalog-source Resource, Database and Schema assets (curated descriptions). Keep the previous descriptions in an undo file.

# Evidence

14 column descriptions (2026-09-24); 11 curated container descriptions (2026-09-28), visible on read-back[^evidence]

[^evidence]: Field evidence
