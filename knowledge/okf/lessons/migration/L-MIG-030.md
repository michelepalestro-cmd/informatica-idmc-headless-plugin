---
type: "IDMC Lesson"
title: "Retarget a mapping task by re-importing its mapping, not by a v2 POST"
description: "POSTing a mapping task back to `/saas/api/v2/mttask/<taskId>` with changed target parameters returns 200 but changes nothing, because the task re-derives its targets from the mapping."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-030"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Retarget a mapping task by re-importing its mapping, not by a v2 POST

POSTing a mapping task back to `/saas/api/v2/mttask/<taskId>` with changed target parameters returns 200 but changes nothing, because the task re-derives its targets from the mapping. Retarget by editing the mapping's package and re-importing it with OVERWRITE under the same GUID, then read the task back.

# Evidence

POST 200 with the old target on read-back; the OVERWRITE re-import changed it (2026-09-29)[^evidence]

[^evidence]: Field evidence
