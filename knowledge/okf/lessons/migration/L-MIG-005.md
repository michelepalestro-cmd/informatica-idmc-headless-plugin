---
type: "IDMC Lesson"
title: "MigrationSvc_041 'No asset selected' is a content verdict, not a shape error"
description: "400 `MigrationSvc_041 'No asset selected for export operation'` means the body parsed and the named object contributes nothing exportable, for example an org whose only object is an empty default project."
tags: ["migration", "error", "400"]
x-idmc-id: "L-MIG-005"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MigrationSvc_041 'No asset selected' is a content verdict, not a shape error

400 `MigrationSvc_041 'No asset selected for export operation'` means the body parsed and the named object contributes nothing exportable, for example an org whose only object is an empty default project. Pick another object; do not sweep body shapes against an endpoint that already accepted the request.

# Evidence

live on an empty org (2026-07-26)[^evidence]

[^evidence]: Field evidence
