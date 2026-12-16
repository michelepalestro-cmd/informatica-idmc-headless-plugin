---
type: "IDMC Lesson"
title: "Change a copy-data task's SQL logic headless: edit parameters[0].customQuery"
description: "Mapping tasks built on a copy-data template keep their logic as a custom SQL query in the task itself."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-196"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Change a copy-data task's SQL logic headless: edit parameters[0].customQuery

Mapping tasks built on a copy-data template keep their logic as a custom SQL query in the task itself. `GET /api/v2/mttask/<taskId>`, change only `parameters[0].customQuery`, drop `createTime`/`updateTime`/`createdBy`/`updatedBy`, then `POST /api/v2/mttask/<taskId>` with the full object. It returns 200, and the next run uses the new SQL. Read the query back, keep the GET body as the backup (undo = POST it back), and dry-run the new expression against the warehouse first to count exactly which rows change.

# Evidence

Two live rule changes, each read back and proven by the next lane run (2026-09-30)[^evidence]

[^evidence]: Field evidence
