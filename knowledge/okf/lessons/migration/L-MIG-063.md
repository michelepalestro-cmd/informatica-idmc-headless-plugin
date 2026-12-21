---
type: "IDMC Lesson"
title: "The migration clone backdoor is closed: import/package returns 404 MigrationSvc_025"
description: "A probe that sent `application/json` to `/public/core/v3/import/package` concluded the clone route was closed."
tags: ["migration", "wall", "404"]
x-idmc-id: "L-MIG-063"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-009.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The migration clone backdoor is closed: import/package returns 404 MigrationSvc_025

A probe that sent `application/json` to `/public/core/v3/import/package` concluded the clone route was closed. The route needs `multipart/form-data`; what an empty org lacks is a same-type template, not the route. Was believed 2026-07-26 (one pass); overturned by [L-MIG-009](../migration/L-MIG-009.md).

# Evidence

404 MigrationSvc_025 under application/json (2026-07-26)[^evidence]

[^evidence]: Field evidence
