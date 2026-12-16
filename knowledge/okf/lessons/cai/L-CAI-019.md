---
type: "IDMC Lesson"
title: "Exporting a process by the GUID inside its XML gives MigrationSvc_034"
description: "v3 export takes the IDMC object id from `/public/core/v3/objects`."
tags: ["cai", "error"]
x-idmc-id: "L-CAI-019"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Exporting a process by the GUID inside its XML gives MigrationSvc_034

v3 export takes the IDMC object id from `/public/core/v3/objects`. The GUID written in the process XML can differ from it (an import can mint a new object id), and exporting by that GUID fails with `MigrationSvc_034` (object resolution failed).

# Evidence

MigrationSvc_034 with the XML GUID, SUCCESSFUL with the object id (2026-09-28)[^evidence]

[^evidence]: Field evidence
