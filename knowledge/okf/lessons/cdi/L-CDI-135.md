---
type: "IDMC Lesson"
title: "Change a task's SQL safely: back up, anchored replace, diff, then switch"
description: "1."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-135"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Change a task's SQL safely: back up, anchored replace, diff, then switch

1. Save the `GET /api/v2/mttask/<id>` JSON, the current `customQuery` as a `.sql` file, and a v3 export of the task (lookup by path → export → zip). 2. GET the task, pop `orgId/createTime/updateTime/createdBy/updatedBy/agentId` and each parameter `id`, and replace the snippet in `$Source$.customQuery` only after asserting it occurs exactly once. Save the new SQL, then POST it back. 3. Diff the old and new SQL results in the warehouse before the live run. 4. Run the task once standalone, then patch the generator. Undo = POST the saved JSON.

# Evidence

display-text and name-rule changes applied this way, each with a backup; a standalone run with 663 rows succeeded and 0 failed[^evidence]

[^evidence]: Field evidence
