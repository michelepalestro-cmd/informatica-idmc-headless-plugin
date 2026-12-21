---
type: "IDMC Lesson"
title: "Bundle templates are system content: FRS delete:false, export 403 MigrationSvc_038, import with REUSE"
description: "A v3 export of an Add-On Bundle template (e.g."
tags: ["cdi", "error", "403"]
x-idmc-id: "L-CDI-004"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bundle templates are system content: FRS delete:false, export 403 MigrationSvc_038, import with REUSE

A v3 export of an Add-On Bundle template (e.g. `dsst__copy_data_new_tgt`, `dlt__copy_data`) can return `403 MigrationSvc_038` "User does not have required permissions". It reproduced in some orgs and dates and not in others. User-owned mappings and bundle rule specs exported fine. FRS reports `delete:false` on bundles even for an admin. When migrating tasks built on a bundle template, import with REUSE so the target's own copy is used.

# Evidence

403 on bundle export for a non-admin user; FRS delete:false; import reported "Reuse existing object"[^evidence]

[^evidence]: Field evidence
