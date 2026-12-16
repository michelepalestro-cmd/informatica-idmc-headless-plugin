---
type: "IDMC Lesson"
title: "The migration clone route is closed on this pod (import/package 404 MigrationSvc_025)"
description: "The probe had sent `application/json`."
tags: ["mdm", "wall", "404"]
x-idmc-id: "L-MDM-068"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-014.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The migration clone route is closed on this pod (import/package 404 MigrationSvc_025)

The probe had sent `application/json`. With `multipart/form-data` the import route accepts uploads; what the org lacked was a template to clone. Was believed 2026-07-26; overturned by [L-MDM-014](../mdm/L-MDM-014.md).

# Evidence

404 MigrationSvc_025 under application/json (2026-07-26)[^evidence]

[^evidence]: Field evidence
