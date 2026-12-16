---
type: "IDMC Lesson"
title: "Create a mapping task over a real mapping with a minimal v2 body"
description: "After importing the mapping, find its v2 id with `GET /api/v2/mapping` (match by name inside the intended folder)."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-037"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a mapping task over a real mapping with a minimal v2 body

After importing the mapping, find its v2 id with `GET /api/v2/mapping` (match by name inside the intended folder). Then `POST /api/v2/mttask {"@type":"mtTask","name":"mt_<x>","description":"...","mappingId":"<v2 mapping id>","runtimeEnvironmentId":"<reId>"}`. Reuse the task if the name already exists, and assert the org first. The task lands in `Default`: move it with FRS MoveEntities, then run it with `POST /api/v2/job`.

# Evidence

11 tasks created, HTTP 200 each[^evidence]

[^evidence]: Field evidence
