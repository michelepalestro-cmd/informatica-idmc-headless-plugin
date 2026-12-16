---
type: "IDMC Lesson"
title: "Tasks over ordinary mappings are schema-bound; a task-level connection swap does not reach the mapping"
description: "A task built on an ordinary (user-authored) mapping has `connectionParameterized:false` and `objectParameterized:false`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-007"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tasks over ordinary mappings are schema-bound; a task-level connection swap does not reach the mapping

A task built on an ordinary (user-authored) mapping has `connectionParameterized:false` and `objectParameterized:false`. Changing only its connection yields an invalid task, and a task-level `sourceConnectionId` does not propagate into the mapping. Check a mapping's real binding in its export, not its name. Clone a template-based task, or edit the mapping's objects and fields.

# Evidence

the task became invalid after a connection-only swap; an import log showed the original connection[^evidence]

[^evidence]: Field evidence
