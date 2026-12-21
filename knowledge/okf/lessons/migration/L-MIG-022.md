---
type: "IDMC Lesson"
title: "Packages built from scratch import when the metadata, folder entries and checksums are right"
description: "A self-built package imports SUCCESSFUL if it has the object files under `Explore/<project>/<folder>/`, the real `<folder>.Folder.json` and `<project>.Project.json` (copied from any genuine export in that folder), an `e…"
tags: ["migration", "overturned", "400"]
x-idmc-id: "L-MIG-022"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Packages built from scratch import when the metadata, folder entries and checksums are right

A self-built package imports SUCCESSFUL if it has the object files under `Explore/<project>/<folder>/`, the real `<folder>.Folder.json` and `<project>.Project.json` (copied from any genuine export in that folder), an `exportMetadata.v2.json` listing the folder, the project and each object with objectRefs to its dependencies (connections as `/SYS` entries with `repoInfo.repoHandle`), and correct upper-case SHA-256 lines. 400 `MigrationSvc_030` is what an empty or malformed multipart gets. Proven for CAI connectors, app connections and processes, advanced taskflows (import only) and multi-transformation mappings. Supersedes [L-MIG-066](../migration/L-MIG-066.md).

# Evidence

import states SUCCESSFUL, checksumValid true (2026-09-25 to 2026-09-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-066](../migration/L-MIG-066.md)
