---
type: "IDMC Lesson"
title: "A mapping task can be run through POST /public/core/v3/jobs with taskFederatedId"
description: "One July record says `POST /public/core/v3/jobs {\"taskFederatedId\":\"<id>\",\"taskType\":\"MTT\"}` returned a runId, polled at `GET /public/core/v3/jobs/<runId>`."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-192"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping task can be run through POST /public/core/v3/jobs with taskFederatedId

One July record says `POST /public/core/v3/jobs {"taskFederatedId":"<id>","taskType":"MTT"}` returned a runId, polled at `GET /public/core/v3/jobs/<runId>`. No other source reproduces it. Use `POST /api/v2/job` with the v2 `taskId` ([L-CDI-056](../cdi/L-CDI-056.md)).

# Evidence

a single report of 22 runs; the same tasks are recorded elsewhere as run through `POST /api/v2/job`[^evidence]

[^evidence]: Field evidence
