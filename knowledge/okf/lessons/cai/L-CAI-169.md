---
type: "IDMC Lesson"
title: "Resume a SUSPENDED taskflow run: PUT /active-bpel/management/runtime/v1/resumeWithFaultRetry/<runId>"
description: "`PUT https://<pod>.<domain>.informaticacloud.com/active-bpel/management/runtime/v1/resumeWithFaultRetry/<tfRunId>` (pod host root, no /saas, no body) resumes or retries a run whose status is SUSPENDED."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-169"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Resume a SUSPENDED taskflow run: PUT /active-bpel/management/runtime/v1/resumeWithFaultRetry/<runId>

`PUT https://<pod>.<domain>.informaticacloud.com/active-bpel/management/runtime/v1/resumeWithFaultRetry/<tfRunId>` (pod host root, no /saas, no body) resumes or retries a run whose status is SUSPENDED. It does not restart a FAILED or terminated run. Start a new run through the Service URL for those. The author first documented it as 'SUSPENDED or FAILED' and later corrected it after live use.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
