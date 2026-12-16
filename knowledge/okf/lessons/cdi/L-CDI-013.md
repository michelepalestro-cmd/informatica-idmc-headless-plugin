---
type: "IDMC Lesson"
title: "Attribute tasks to runtime environments with GET /api/v2/mttask"
description: "`GET /api/v2/mttask` returns `runtimeEnvironmentId` per task, so it is the source for \"which tasks run on which runtime\"."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-013"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Attribute tasks to runtime environments with GET /api/v2/mttask

`GET /api/v2/mttask` returns `runtimeEnvironmentId` per task, so it is the source for "which tasks run on which runtime". v3 objects are org-scoped and carry no runtime field.

# Evidence

per-runtime inventories of production and pre-production task sets[^evidence]

[^evidence]: Field evidence
