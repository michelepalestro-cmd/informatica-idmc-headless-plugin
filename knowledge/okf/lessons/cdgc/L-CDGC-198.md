---
type: "IDMC Lesson"
title: "Lineage passes a Structure Parser only as an unknown transformation"
description: "For a mapping task with a Structure Parser (CLAIRE intelligent structure model), the IICS scanner logs `Unknown custom transformation type: StructureDiscovery` and keeps the task's object-level lineage (the parser's inp…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-198"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Lineage passes a Structure Parser only as an unknown transformation

For a mapping task with a Structure Parser (CLAIRE intelligent structure model), the IICS scanner logs `Unknown custom transformation type: StructureDiscovery` and keeps the task's object-level lineage (the parser's input table -> the task -> the target table). Do not promise column-level lineage through the parser in a demo; show the object level, and the model in the mapping.

# Evidence

warning logged for both parsing tasks in two scans; object-level edges into and out of both tasks present (2026-10-13)[^evidence]

[^evidence]: Field evidence
