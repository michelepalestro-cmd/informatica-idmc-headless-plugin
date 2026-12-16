---
type: "IDMC Lesson"
title: "The objectRefs trap: an objectRef without a matching entry fails the import with MigrationSvc_031"
description: "Every GUID in an object's `metadata.objectRefs` (in `exportMetadata.v2.json`) must resolve."
tags: ["cdi", "error"]
x-idmc-id: "L-CDI-029"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The objectRefs trap: an objectRef without a matching entry fails the import with MigrationSvc_031

Every GUID in an object's `metadata.objectRefs` (in `exportMetadata.v2.json`) must resolve. Adding a new connection GUID to `objectRefs` with no matching entry failed with `MigrationSvc_031`, and a dangling objectRef gives `MigrationSvc_031` with empty details. Two ways work: leave `objectRefs` naming the original connection and let the swapped GUID resolve in the target, or add an `exportedObjects` entry for the connection (`objectType:"Connection"`, `path:"/SYS"`, `repoInfo.repoHandle:<v2 connection id>`), as synthesized packages do.

# Evidence

MigrationSvc_031 with the extra ref, a clean import without it (2026-08-19); SUCCESSFUL imports after remapping (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
