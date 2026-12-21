---
type: "IDMC Lesson"
title: "Job-level IPU metering is a separate async export: POST license/metering/ExportServiceJobLevelMeteringData {startDate,endDate,allMeters:true}"
description: "`POST /public/core/v3/license/metering/ExportServiceJobLevelMeteringData` with `{\"startDate\":\"<ISO Z>\",\"endDate\":\"<ISO Z>\",\"allMeters\":true}` starts a per-job metering export."
tags: ["ipu-licensing", "route"]
x-idmc-id: "L-IPU-065"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Job-level IPU metering is a separate async export: POST license/metering/ExportServiceJobLevelMeteringData {startDate,endDate,allMeters:true}

`POST /public/core/v3/license/metering/ExportServiceJobLevelMeteringData` with `{"startDate":"<ISO Z>","endDate":"<ISO Z>","allMeters":true}` starts a per-job metering export. The CLI polls it at `GET .../ExportMeteringData/<jobId>` (status CREATED or PROCESSING, then SUCCESS) and downloads `.../ExportMeteringData/<jobId>/download` like the other jobTypes. The start response carries `jobId`. Treat the job-level window as unverified and split it as for PROJECT_FOLDER until probed.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
