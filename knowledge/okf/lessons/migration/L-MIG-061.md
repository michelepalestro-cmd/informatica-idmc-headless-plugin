---
type: "IDMC Lesson"
title: "Design-object authoring is UI-only because POST /public/core/v3/objects returns 405"
description: "With the v3 objects POST at 405 and guessed create paths at 404, mappings, rule specs, processes, business entities and ingestion tasks were believed to need a UI author."
tags: ["migration", "wall", "405"]
x-idmc-id: "L-MIG-061"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
status: "deprecated"
superseded_by: "/lessons/migration/L-MIG-023.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Design-object authoring is UI-only because POST /public/core/v3/objects returns 405

With the v3 objects POST at 405 and guessed create paths at 404, mappings, rule specs, processes, business entities and ingestion tasks were believed to need a UI author. The migration import writes objects by clone or from a built package. Was believed 2026-07-04 to 2026-07-08, and again 2026-09-20 to 2026-09-21; overturned by [L-MIG-023](../migration/L-MIG-023.md).

# Evidence

405 on v3 objects read as no headless authoring[^evidence]

[^evidence]: Field evidence
