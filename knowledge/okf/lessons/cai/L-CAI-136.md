---
type: "IDMC Lesson"
title: "A hand-built CAI package must carry the dependency closure of its processes"
description: "Processes whose connections or service connectors are not in the package fail the import with `MigrationSvc_031` 'Correct the errors in the Select Assets section' and empty details, even with their `objectRefs` entries…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-136"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A hand-built CAI package must carry the dependency closure of its processes

Processes whose connections or service connectors are not in the package fail the import with `MigrationSvc_031` 'Correct the errors in the Select Assets section' and empty details, even with their `objectRefs` entries removed: a CAI process references its connections inside its own XML (service names and reference GUIDs). Put every referenced connection and connector in the package, and limit the import with `includeObjects` to the objects you mean to change, or OVERWRITE the others with identical content. Narrows [L-MIG-020](../migration/L-MIG-020.md) and the empty-details MigrationSvc_031 signature for CAI packages. Newer evidence: [L-CAI-156](../cai/L-CAI-156.md).

# Evidence

import FAILED without the connections and SUCCESSFUL with them (2026-10-08); an import limited by includeObjects to 3 new assets, with 2 unchanged dependencies in the package, succeeded (2026-10-08)[^evidence]

[^evidence]: Field evidence
