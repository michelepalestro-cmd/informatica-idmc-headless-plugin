---
type: "IDMC Lesson"
title: "Run a task or linear taskflow with POST /api/v2/job; readyToRun=false does not block it"
description: "`POST <serverUrl>/api/v2/job`, header `icSessionId`, body `{\"@type\":\"job\",\"taskId\":\"<taskId|wfId>\",\"taskType\":\"MTT\"|\"WORKFLOW\"}` → 200 with a `runId`."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-056"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run a task or linear taskflow with POST /api/v2/job; readyToRun=false does not block it

`POST <serverUrl>/api/v2/job`, header `icSessionId`, body `{"@type":"job","taskId":"<taskId|wfId>","taskType":"MTT"|"WORKFLOW"}` → 200 with a `runId`. It works even when the runtime-environment list reports `readyToRun=false`: that flag is stale on the list, and only mattered for catalog-source operations. No publish is needed to run an imported task.

# Evidence

200 + runId on thousands of runs; runs completed with the runtime-environment list reporting readyToRun=false[^evidence]

[^evidence]: Field evidence
