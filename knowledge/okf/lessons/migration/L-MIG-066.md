---
type: "IDMC Lesson"
title: "The import rejects hand-built packages with MigrationSvc_030; upload only genuine exports"
description: "A hand-built package was rejected with MigrationSvc_030 in June, and a September draft runbook repeated the rule."
tags: ["migration", "error"]
x-idmc-id: "L-MIG-066"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-022.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The import rejects hand-built packages with MigrationSvc_030; upload only genuine exports

A hand-built package was rejected with MigrationSvc_030 in June, and a September draft runbook repeated the rule. Self-built packages import when the metadata, the real folder and project entries and the checksums are right; 030 is what an empty or malformed multipart gets. Was believed 2026-06-28 to 2026-09-28; overturned by [L-MIG-022](../migration/L-MIG-022.md).

# Evidence

MigrationSvc_030 on a hand-built package (2026-06-28)[^evidence]

[^evidence]: Field evidence
