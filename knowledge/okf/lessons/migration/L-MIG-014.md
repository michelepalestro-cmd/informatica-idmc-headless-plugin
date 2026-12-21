---
type: "IDMC Lesson"
title: "MigrationSvc_056: objects are missing required dependent objects"
description: "'One or more objects are missing required dependent objects' lists the objects it skipped."
tags: ["migration", "error"]
x-idmc-id: "L-MIG-014"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MigrationSvc_056: objects are missing required dependent objects

'One or more objects are missing required dependent objects' lists the objects it skipped. Export with `includeDependencies:true` and make sure every dependency (runtime environments, connections, bundle templates, bundle rule specs) is in the package or already in the target under the same name.

# Evidence

first import attempt of a migration (2026-09-28)[^evidence]

[^evidence]: Field evidence
