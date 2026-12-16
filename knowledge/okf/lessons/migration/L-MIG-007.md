---
type: "IDMC Lesson"
title: "MigrationSvc_034 'Object resolution failed': the wrong kind of id, or a CDGC governance object"
description: "Export takes the IDMC object id from `/public/core/v3/objects`; passing a CAI process GUID read from inside the process XML gives 400 `MigrationSvc_034`."
tags: ["migration", "error", "400"]
x-idmc-id: "L-MIG-007"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MigrationSvc_034 'Object resolution failed': the wrong kind of id, or a CDGC governance object

Export takes the IDMC object id from `/public/core/v3/objects`; passing a CAI process GUID read from inside the process XML gives 400 `MigrationSvc_034`. CDGC governance objects (classifications, stakeholders, assignments) are not carried by v3 migration and give the same error.

# Evidence

MigrationSvc_034 on both (2026-07-04 and 2026-09-28)[^evidence]

[^evidence]: Field evidence
