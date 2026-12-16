---
type: "IDMC Lesson"
title: "Run, monitor and stop a dynamic mapping task on /batch-mapping/api/v1/Job, never v2 job/activityLog"
description: "On the pod host (no /saas) with IDS-SESSION-ID: start with `POST /batch-mapping/api/v1/Job` {\"taskFrsId\":\"<v3 federated id from lookup>\"} -> {runId, taskFrsId}; monitor with `GET /batch-mapping/api/v1/Job/monitor/task/<…"
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-327"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run, monitor and stop a dynamic mapping task on /batch-mapping/api/v1/Job, never v2 job/activityLog

On the pod host (no /saas) with IDS-SESSION-ID: start with `POST /batch-mapping/api/v1/Job` {"taskFrsId":"<v3 federated id from lookup>"} -> {runId, taskFrsId}; monitor with `GET /batch-mapping/api/v1/Job/monitor/task/<taskFrsId>/run/<runId>` which returns overall successRows/errorRows/runContext plus jobs[] {jobName, groupName, saasJobRunId, saasLogId, failed/successSourceRows, failed/successTargetRows, errorMessage, enabled, sessionLogUrl}; stop with `POST /batch-mapping/api/v1/Job/stop` {"taskFrsId", "runId"}. The vendor docs say not to use the v2 job resource for DMT status. The per-job saasLogId links each sub-job back to the v2 activity log entry. Refines [L-CDI-289](../cdi/L-CDI-289.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
