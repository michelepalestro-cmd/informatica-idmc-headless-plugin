---
type: "IDMC Lesson"
title: "Read IPU consumption headless with the async ExportMeteringData job"
description: "`POST <serverUrl>/public/core/v3/license/metering/ExportMeteringData` (header `INFA-SESSION-ID`) with `{\"jobType\":\"SUMMARY\",\"startDate\":\"2026-06-01T00:00:00Z\",\"endDate\":\"2026-07-26T00:00:00Z\"}` (jobType `SUMMARY`, `ASSE…"
tags: ["ipu-licensing", "overturned", "400", "LS_147", "LS_298"]
x-idmc-id: "L-IPU-021"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read IPU consumption headless with the async ExportMeteringData job

`POST <serverUrl>/public/core/v3/license/metering/ExportMeteringData` (header `INFA-SESSION-ID`) with `{"jobType":"SUMMARY","startDate":"2026-06-01T00:00:00Z","endDate":"2026-07-26T00:00:00Z"}` (jobType `SUMMARY`, `ASSET` or `PROJECT_FOLDER`) returns 201 and a job id. Poll the job until SUCCESS (about 3-4.5 minutes), then GET `.../<jobId>/download` for a ZIP with one CSV per org (read it as bytes). CSV header: `OrgId,MeterId,MeterName,Date,BillingPeriodStartDate,BillingPeriodEndDate,MeterUsage,IPU,Scalar,MetricCategory,OrgName,OrgType,IPURate` (the period columns are `BillingPeriodStartDate` and `BillingPeriodEndDate`). Dates need full ISO-8601 with a zone (a bare `2026-06-01` gives 400 V3API_007) and `jobType` alone gives 400 LS_147. It needs no extra entitlement and the reads cost 0 IPU. The poll path is recorded two ways: `GET /public/core/v3/license/metering/ExportMeteringData/<jobId>` and `GET /public/core/v3/license/metering/jobs/<jobId>`. Windows: a `PROJECT_FOLDER` export over 33 days was refused with 400 `LS_298` ('... can not be apart 30 days') and created no job, while `SUMMARY` accepted the same 33 days (and longer windows): split detail exports (PROJECT_FOLDER, and plan ASSET the same way) into windows of 30 days or less. A trial org returns the header only ([L-IPU-023](../ipu-licensing/L-IPU-023.md)).

# Evidence

201 -> SUCCESS -> ZIP on three orgs (2026-07-04 to 2026-07-26); SUMMARY 201 then SUCCESS in about 4.5 min with the corrected header, PROJECT_FOLDER over 33 days 400 LS_298 within a second (2026-10-03)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-IPU-045](../ipu-licensing/L-IPU-045.md)
* [L-IPU-046](../ipu-licensing/L-IPU-046.md)
