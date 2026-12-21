---
type: "IDMC Lesson"
title: "Run Cloud Task system service ICSExecuteTask: 'Task Name' carries the type in brackets; outputs row counts and RunId"
description: "A process step `<service><serviceName>ICSExecuteTask</serviceName>` runs a Data Integration task by name: input `Task Name` = `<taskName> [<TYPE>]` with TYPE one of AVS, DMASK, DQA, DRS, DSS, MTT, PCS, WORKFLOW, DNB_WOR…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-201"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run Cloud Task system service ICSExecuteTask: 'Task Name' carries the type in brackets; outputs row counts and RunId

A process step `<service><serviceName>ICSExecuteTask</serviceName>` runs a Data Integration task by name: input `Task Name` = `<taskName> [<TYPE>]` with TYPE one of AVS, DMASK, DQA, DRS, DSS, MTT, PCS, WORKFLOW, DNB_WORKFLOW, plus `Wait for Task to Complete` (boolean), `Max Wait` and `Fail on Cloud Task Errors`. Outputs are RunId, TaskStatus, SuccessSourceRows, FailedSourceRows, SuccessTargetRows, FailedTargetRows, StartTime, EndTime and ErrorMessage; a failure arrives as a fault in `faultInfo`. It differs from the taskflow step ICSExecuteDataTask, which addresses the task by GUID and Task Type.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
