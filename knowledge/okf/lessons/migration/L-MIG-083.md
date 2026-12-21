---
type: "IDMC Lesson"
title: "Tasks built on Add-On Bundle templates do not migrate: the export lists the template and its project but carries no file, and the import fails MigrationSvc_031"
description: "An export of tasks over `dsst__copy_data_new_tgt` (or another Add-On Bundle template) lists the template object and the 'Add-On Bundles' system project in exportMetadata.v2.json, but the package has no file for them, so…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-083"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tasks built on Add-On Bundle templates do not migrate: the export lists the template and its project but carries no file, and the import fails MigrationSvc_031

An export of tasks over `dsst__copy_data_new_tgt` (or another Add-On Bundle template) lists the template object and the 'Add-On Bundles' system project in exportMetadata.v2.json, but the package has no file for them, so the import fails with MigrationSvc_031; a target org may not have the bundle at all. Remove the system project entry and the template references, and rebuild those tasks as ordinary user mappings (a spec-to-IMF generator did 10 of them) before importing, or recreate them on the target org's own copy of the template. Check an export for objects that have no file before the first import attempt. Refines [L-CDI-004](../cdi/L-CDI-004.md).

# Evidence

Import failed MigrationSvc_031 until the 10 template-based tasks were rebuilt as user mappings; then the import succeeded (2026-10-16)[^evidence]

[^evidence]: Field evidence
