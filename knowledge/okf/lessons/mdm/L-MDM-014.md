---
type: "IDMC Lesson"
title: "The import route is open with multipart/form-data; MigrationSvc_025 was a JSON content-type trap"
description: "`POST /public/core/v3/import/package` with `Content-Type: application/json` returns `404 MigrationSvc_025 \"Import request with identifier [package] doesnt exist\"`, which reads like a closed route."
tags: ["mdm", "overturned", "404"]
x-idmc-id: "L-MDM-014"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The import route is open with multipart/form-data; MigrationSvc_025 was a JSON content-type trap

`POST /public/core/v3/import/package` with `Content-Type: application/json` returns `404 MigrationSvc_025 "Import request with identifier [package] doesnt exist"`, which reads like a closed route. With `multipart/form-data` (file field `package`) the same route accepts uploads. What an empty org lacks is a template, not the route; stale copies of the "closed backdoor" claim survive in older reference sections. Supersedes [L-MDM-068](../mdm/L-MDM-068.md).

# Evidence

four-encoding matrix (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-068](../mdm/L-MDM-068.md)
