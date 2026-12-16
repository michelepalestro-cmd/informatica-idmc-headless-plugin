---
type: "IDMC Lesson"
title: "Task reads by type: /api/v2/task?type=, /api/v2/workflow, /api/v2/taskflow"
description: "`GET /api/v2/task?type=<X>` lists tasks by type (403 for `MI_TASK`, and 403 \"DVT is not a valid task type\" for `DVT`: use each service's own API)."
tags: ["cdi", "route", "403"]
x-idmc-id: "L-CDI-014"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Task reads by type: /api/v2/task?type=, /api/v2/workflow, /api/v2/taskflow

`GET /api/v2/task?type=<X>` lists tasks by type (403 for `MI_TASK`, and 403 "DVT is not a valid task type" for `DVT`: use each service's own API). `GET /api/v2/workflow` and `GET /api/v2/taskflow` read workflows and taskflows (200).

# Evidence

200 and 403 answers, live[^evidence]

[^evidence]: Field evidence
