---
type: "IDMC Lesson"
title: "How a session changes a mapping task headless, end to end"
description: "Back up first: the v2 task JSON, the old SQL as a file and a v3 export of the task."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-010"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# How a session changes a mapping task headless, end to end

Back up first: the v2 task JSON, the old SQL as a file and a v3 export of the task. `GET /api/v2/mttask/<id>`, drop the read-only fields (`orgId`, `createTime`, `updateTime`, `createdBy`, `updatedBy`, `agentId` when retargeting, and each parameter `id`), change only the field you mean (for SQL, replace an anchor inside `$Source$.customQuery` after asserting it occurs exactly once), `POST /api/v2/mttask/<id>` and read the task back. Diff old and new SQL against current data in the warehouse before the live task runs it, then run with `POST /api/v2/job {"@type":"job","taskId":"<taskId>","taskType":"MTT"}` and poll `GET /api/v2/activity/activityLog?taskId=<taskId>&rowLimit=1` until the `runId` matches. Bigger changes go side by side (new folder, parity-only target, parity plus an idempotency double run) before any swap.

# Evidence

The pattern behind every SQL change and the consolidation swap; parity diffs of 0 rows before switching[^evidence]

[^evidence]: Field evidence
