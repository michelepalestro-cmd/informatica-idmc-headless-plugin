---
type: "IDMC Lesson"
title: "Bind and unbind schedules by POSTing the workflow or task with scheduleId (null unbinds)"
description: "`GET /api/v2/workflow/<wfId>`, drop `createTime/updateTime/createdBy/updatedBy`, set `scheduleId` to `\"<scheduleId>\"` (bind) or `null` (unbind), `POST /api/v2/workflow/<wfId>`, then GET it again and compare."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-075"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bind and unbind schedules by POSTing the workflow or task with scheduleId (null unbinds)

`GET /api/v2/workflow/<wfId>`, drop `createTime/updateTime/createdBy/updatedBy`, set `scheduleId` to `"<scheduleId>"` (bind) or `null` (unbind), `POST /api/v2/workflow/<wfId>`, then GET it again and compare. The same works at task level on `/api/v2/mttask/<id>`, with no taskflow needed. Prove the verb on a low-risk workflow first, and snapshot every binding as the rollback baseline.

# Evidence

read-backs showed None after an unbind and the new id after a bind, in two orgs; 18 tasks bound at task level ran with a scheduler context (2026-07-09)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-183](../cdi/L-CDI-183.md)
* [L-CDI-185](../cdi/L-CDI-185.md)
