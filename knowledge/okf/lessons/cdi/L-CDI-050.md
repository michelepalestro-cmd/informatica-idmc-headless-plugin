---
type: "IDMC Lesson"
title: "Silent no-op: a target-parameter POST returns 200 but the task keeps its mapping's targets"
description: "Updating a task over a real (fixed-connection) mapping by POSTing changed target fields (`targetObject`, labels, `newObjectName`, connection) returns HTTP 200, but the task re-derives its targets from the mapping on eve…"
tags: ["cdi", "gotcha", "HTTP 200"]
x-idmc-id: "L-CDI-050"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Silent no-op: a target-parameter POST returns 200 but the task keeps its mapping's targets

Updating a task over a real (fixed-connection) mapping by POSTing changed target fields (`targetObject`, labels, `newObjectName`, connection) returns HTTP 200, but the task re-derives its targets from the mapping on every read and run. To retarget, change the mapping: rebuild or edit its package with the new targets and re-import it with OVERWRITE under the **same GUID**, then re-read the task. Tasks over Copy Data templates are different: their `$Target$` is task-owned and target changes stick. Always read back after any write.

# Evidence

10 task POSTs → 200 with read-backs unchanged; after the mappings were re-imported OVERWRITE, the tasks showed the new targets (2026-09-29); a cross-connector `targetConnectionId` change reverted silently (2026-07-04)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-190](../cdi/L-CDI-190.md)
