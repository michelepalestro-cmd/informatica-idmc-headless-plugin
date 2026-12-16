---
type: "IDMC Lesson"
title: "The `-ing` plane uses numeric task and job ids; the 22-character `frsId` is the FRS / v3 id"
description: "DBMI task and job routes take integer ids; calling them with a design-time GUID returns a routing 404 that looks like a missing route."
tags: ["dbmi-cdc", "gotcha", "404"]
x-idmc-id: "L-DBMI-006"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The `-ing` plane uses numeric task and job ids; the 22-character `frsId` is the FRS / v3 id

DBMI task and job routes take integer ids; calling them with a design-time GUID returns a routing 404 that looks like a missing route. The 22-character `frsId` returned by task/create (also `extraData.taskId` in the job status) is the task's v3 object id: use it for FRS move and delete, `TagObjects` and v3 export. Every deploy creates a new job id.

# Evidence

GUID GET gave a routing 404 (2026-09-23); FRS moves and deletes by frsId worked (2026-09-26 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
