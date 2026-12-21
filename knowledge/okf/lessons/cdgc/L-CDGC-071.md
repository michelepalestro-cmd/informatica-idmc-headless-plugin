---
type: "IDMC Lesson"
title: "CDGC content does not travel in a v3 migration package"
description: "A v3 export of a catalog-asset identity returns 400 `MigrationSvc_034` \"Object resolution failed\", and `POST /public/core/v3/objects` is 405 (the v3 object catalog is read-only)."
tags: ["cdgc", "wall", "400", "405"]
x-idmc-id: "L-CDGC-071"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC content does not travel in a v3 migration package

A v3 export of a catalog-asset identity returns 400 `MigrationSvc_034` "Object resolution failed", and `POST /public/core/v3/objects` is 405 (the v3 object catalog is read-only). Catalog sources, glossary domains and terms, links, curated descriptions, classifications and stakeholders are not carried by export/import, and the migration role does not change that. Rebuild them in the target through the ccgf and data360 APIs from a read-only export of the source org ([L-CDGC-104](../cdgc/L-CDGC-104.md)).

# Evidence

400 MigrationSvc_034 (2026-07-04); a 223-object package carried no CDGC content (2026-09-28)[^evidence]

[^evidence]: Field evidence
