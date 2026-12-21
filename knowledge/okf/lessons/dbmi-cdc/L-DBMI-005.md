---
type: "IDMC Lesson"
title: "`general.location` must be a project; connections and the runtime environment are referenced by name"
description: "task/create accepts only a project name in `general.location` (a folder path is rejected): create the task in `<project>`, then move it with FRS `MoveEntities` by its `frsId` and tag it."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-005"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# `general.location` must be a project; connections and the runtime environment are referenced by name

task/create accepts only a project name in `general.location` (a folder path is rejected): create the task in `<project>`, then move it with FRS `MoveEntities` by its `frsId` and tag it. `general.runtimeEnvironment`, `source.connection` and `target.connection` take names, not ids, and a runtime-environment name copied from another org's template resolves to nothing. `task/details` reports `location` as the full path, so reset it before re-creating a task from a details body.

# Evidence

code comment 'create API only accepts the project' (2026-09-26); a copied runtime-environment name failed until the real name was used (2026-09-22)[^evidence]

[^evidence]: Field evidence
