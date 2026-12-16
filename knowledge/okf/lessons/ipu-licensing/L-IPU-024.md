---
type: "IDMC Lesson"
title: "Build a labelled IPU proxy from the activity log when billed IPU reads 0"
description: "`GET <serverUrl>/api/v2/activity/activityLog?rowLimit=1000&offset=<n>` returns runs (flatten `entries[]` for taskflows) with `startTimeUtc`, `endTimeUtc`, task type and row counts."
tags: ["ipu-licensing", "recipe"]
x-idmc-id: "L-IPU-024"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build a labelled IPU proxy from the activity log when billed IPU reads 0

`GET <serverUrl>/api/v2/activity/activityLog?rowLimit=1000&offset=<n>` returns runs (flatten `entries[]` for taskflows) with `startTimeUtc`, `endTimeUtc`, task type and row counts. Top-level rows carry `objectId`, `objectName`, `type` (MTT, WORKFLOW, MAPPING), `runId`, `state`, `startedBy` and `runContextType` (`REST_API_V2` or `SCHEDULER`) but no `runtimeEnvironmentId` and no `agentId`: `agentId` sits only in each row's `entries[]`, so map `entries[].agentId` to its runtime environment, or attribute by object-name prefix. The log pages 1,000 rows per call and about 3,700-3,800 rows covered the last ~4 days; count jobs as task rows plus taskflow rows plus each taskflow's children (2,329 rows were 2,775 jobs). Compute processing hours per run, apply an editable rate (for example 1.0 IPU per processing hour, or the DI 0.16 compute-hour rate), and group by day, task type and environment. Label every proxy row `estimate=true, billed=false, basis=activityLog-duration, model_version=proxy-v1`, and emit it next to the billed rows from the export so dashboards switch to billed data when it appears.

# Evidence

Proxy 3.92 IPU vs 3.95 processing hours over 200 runs (2026-07-04); 3,700 rows read in 4 pages: 0 top-level rows had runtimeEnvironmentId or agentId, 4,115 of 4,121 entries had agentId (2026-10-03)[^evidence]

[^evidence]: Field evidence
