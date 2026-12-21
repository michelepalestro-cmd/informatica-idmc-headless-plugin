---
type: "IDMC Lesson"
title: "Linear taskflows are created and updated headless with /api/v2/workflow and need no publish"
description: "`POST /api/v2/workflow {\"@type\":\"workflow\",\"name\":\"wf_<app>_<lane>\",\"description\":\"...\",\"tasks\":[{\"@type\":\"workflowTask\",\"taskId\":\"<taskId>\",\"type\":\"MTT\",\"name\":\"<task>\",\"stopOnError\":true,\"stopOnWarning\":false}, ...]}`…"
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-069"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Linear taskflows are created and updated headless with /api/v2/workflow and need no publish

`POST /api/v2/workflow {"@type":"workflow","name":"wf_<app>_<lane>","description":"...","tasks":[{"@type":"workflowTask","taskId":"<taskId>","type":"MTT","name":"<task>","stopOnError":true,"stopOnWarning":false}, ...]}` creates a linear taskflow (tasks in execution order). It can reference a schedule and runs as soon as it exists. To update: `GET /api/v2/workflow/<wfId>`, keep its `scheduleId`, and `POST /api/v2/workflow/<wfId>` with `id`. Run it with `POST /api/v2/job {"taskType":"WORKFLOW"}`. It runs strictly in sequence.

# Evidence

8/8, 50/50, then 62/62 tasks per scheduled cycle; 10 workflows migrated with no publish step[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-184](../cdi/L-CDI-184.md)
