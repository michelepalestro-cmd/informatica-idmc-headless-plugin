---
type: "IDMC Lesson"
title: "Mapping-task package import OIE_007 'Internal application provider error': mtTask.json holds the runtime environment as an '@<FRS id>' reference; do not overwrite it with a v2 id"
description: "When cloning a mapping-task (MTT) from an export, the task's `mtTask.json` carries `runtimeEnvironmentId` as an FRS reference of the form `@<22-character id>`, not the v2 `01...25...` runtime id."
tags: ["migration", "error", "OIE_007"]
x-idmc-id: "L-MIG-100"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mapping-task package import OIE_007 'Internal application provider error': mtTask.json holds the runtime environment as an '@<FRS id>' reference; do not overwrite it with a v2 id

When cloning a mapping-task (MTT) from an export, the task's `mtTask.json` carries `runtimeEnvironmentId` as an FRS reference of the form `@<22-character id>`, not the v2 `01...25...` runtime id. Replacing it with the v2 id made the mapping import fine but the task fail with `OIE_007 ... Failed to import object [...] of type [MTT] ... Internal application provider error` (no further detail). Removing the override (keeping the exported `@` reference, which resolves by the runtime's FRS id in the target org) imported SUCCESSFUL. To change the runtime, set the FRS-id form, or update the task over v2 after import and read it back. Refines [L-MIG-076](../migration/L-MIG-076.md).

# Evidence

Package FAILED with the v2 id in runtimeEnvironmentId, SUCCESSFUL after deleting that one line; both parse tasks then validated and ran (2026-10-13)[^evidence]

[^evidence]: Field evidence
