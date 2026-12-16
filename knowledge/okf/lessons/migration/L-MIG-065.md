---
type: "IDMC Lesson"
title: "A mapping's connection and SQL are compiled into a binary blob, so a package edit cannot retarget a mapping"
description: "In July the DTEMPLATE `bin/@3.bin` entry was read as a compiled binary, direct edits failed with MigrationSvc_031, and clone-retarget of mappings was recorded as impossible ('fails for DTEMPLATE')."
tags: ["migration", "wall"]
x-idmc-id: "L-MIG-065"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-029.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping's connection and SQL are compiled into a binary blob, so a package edit cannot retarget a mapping

In July the DTEMPLATE `bin/@3.bin` entry was read as a compiled binary, direct edits failed with MigrationSvc_031, and clone-retarget of mappings was recorded as impossible ('fails for DTEMPLATE'). Later exports held IMF JSON, a 22-character GUID swap worked, and mappings were synthesized from scratch. Was believed 2026-07-05 to 2026-07-09; overturned by [L-MIG-029](../migration/L-MIG-029.md).

# Evidence

import failures after binary edits (2026-07-05 to 2026-07-09)[^evidence]

[^evidence]: Field evidence
