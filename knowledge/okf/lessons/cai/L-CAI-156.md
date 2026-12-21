---
type: "IDMC Lesson"
title: "A hand-built CAI package must carry every connection and connector its processes reference: MigrationSvc_031, or 'Internal application provider error' on the process"
description: "Processes whose connections or service connectors are missing from the package fail the import, with one of two signatures."
tags: ["cai", "error"]
x-idmc-id: "L-CAI-156"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A hand-built CAI package must carry every connection and connector its processes reference: MigrationSvc_031, or 'Internal application provider error' on the process

Processes whose connections or service connectors are missing from the package fail the import, with one of two signatures. The first is `MigrationSvc_031` 'Correct the errors in the Select Assets section' with empty details, even with their objectRefs entries removed. The second, seen for a process that calls an existing shared connection, is 'Internal application provider error' on the PROCESS, with nothing more in the import log. A CAI process references its connections inside its own XML (service names and reference GUIDs). So put every referenced AI_CONNECTION and AI_SERVICE_CONNECTOR XML in the package. Then limit the import with `includeObjects` to the objects you mean to change. A shared connector that is in the package but not in includeObjects resolves the reference and is not imported, so the live connection keeps its secrets. To find what breaks an import, bisect with throwaway copies under new names (a subset of the steps, a `zz_` prefix). Then unpublish them and FRS-delete them ([L-CLEAN-005](../org-cleanup/L-CLEAN-005.md)). Supersedes [L-CAI-136](../cai/L-CAI-136.md): adds the second signature and the shared-connection pattern.

# Evidence

Import FAILED without the connections and SUCCESSFUL with them (2026-10-08). A process calling a shared connector failed with 'Internal application provider error' until that connector's XML was in the package outside includeObjects; then import and publish SUCCESS, with the shared connection's secrets unchanged (2026-10-26)[^evidence]

[^evidence]: Field evidence
