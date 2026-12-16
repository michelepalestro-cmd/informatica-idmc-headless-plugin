---
type: "IDMC Lesson"
title: "Start a taskflow by its internal id: POST /active-bpel/management/runtime/v1/run/<taskflowId>"
description: "`POST https://<pod>.<domain>.informaticacloud.com/active-bpel/management/runtime/v1/run/<taskflowId>` starts a taskflow by its internal numeric management id, not a runId and not a Service URL name."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-171"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Start a taskflow by its internal id: POST /active-bpel/management/runtime/v1/run/<taskflowId>

`POST https://<pod>.<domain>.informaticacloud.com/active-bpel/management/runtime/v1/run/<taskflowId>` starts a taskflow by its internal numeric management id, not a runId and not a Service URL name. The production MCP uses it for a 'refresh job, then resume' pattern: run a refresh taskflow, then resumeWithFaultRetry on the SUSPENDED run. The response body shape is not documented in the code (it is read raw).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
