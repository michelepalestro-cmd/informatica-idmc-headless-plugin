---
type: "IDMC Lesson"
title: "Starting a linear taskflow that is already running answers REPO_17315"
description: "`POST /api/v2/job` for a taskflow (taskType WORKFLOW) while an instance of it is still running is refused with REPO_17315 (another instance of the taskflow is running)."
tags: ["cdi", "error", "REPO_17315"]
x-idmc-id: "L-CDI-253"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Starting a linear taskflow that is already running answers REPO_17315

`POST /api/v2/job` for a taskflow (taskType WORKFLOW) while an instance of it is still running is refused with REPO_17315 (another instance of the taskflow is running). Callers that can be pressed twice (a button, a scheduler retry) should treat REPO_17315 as 'already running' and attach to the running instance (latest activity-monitor entry) instead of retrying. Newer evidence: [L-CDI-304](../cdi/L-CDI-304.md).

# Evidence

REPO_17315 on a second start while the first run was active (2026-10-16)[^evidence]

[^evidence]: Field evidence
