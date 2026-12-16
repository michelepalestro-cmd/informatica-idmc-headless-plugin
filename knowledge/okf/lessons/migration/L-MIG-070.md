---
type: "IDMC Lesson"
title: "Export returns the zip synchronously; the /export/jobs and /import/jobs endpoints are the async form"
description: "One early note said `POST /saas/public/core/v3/export` returned the zip directly and that the job endpoints `/export/jobs` and `/import/jobs` 404 or 400 on some orgs."
tags: ["migration", "route", "400", "404"]
x-idmc-id: "L-MIG-070"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-003.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Export returns the zip synchronously; the /export/jobs and /import/jobs endpoints are the async form

One early note said `POST /saas/public/core/v3/export` returned the zip directly and that the job endpoints `/export/jobs` and `/import/jobs` 404 or 400 on some orgs. Export is a job: the POST returns an id, `GET /export/<id>` gives the state and `GET /export/<id>/package` the zip; the `/jobs` paths are not routes. Was believed 2026-07-04; overturned by [L-MIG-003](../migration/L-MIG-003.md).

# Evidence

early probe notes (2026-07-04)[^evidence]

[^evidence]: Field evidence
