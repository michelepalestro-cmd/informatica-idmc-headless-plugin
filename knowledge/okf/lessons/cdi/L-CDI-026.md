---
type: "IDMC Lesson"
title: "Route 3: package-clone a working mapping and rebuild its field arrays by position"
description: "Clone a live mapping through a v3 export."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-026"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Route 3: package-clone a working mapping and rebuild its field arrays by position

Clone a live mapping through a v3 export. For a new output shape, rebuild the source and target field arrays by position from the live target schema, with fresh `$$ID`/`##ID` references and correct `platformType`/`javaType`/`nativeType`/`precision` per column (renaming is not enough). Swap `customQuery`, repoint the target object, recompute SHA-256 lines and import. Then `POST /api/v2/mttask` and run.

# Evidence

14/14 new-shape marts ported with exact parity (set difference 0)[^evidence]

[^evidence]: Field evidence
