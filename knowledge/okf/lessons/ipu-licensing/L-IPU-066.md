---
type: "IDMC Lesson"
title: "ExportMeteringData also takes allLinkedOrgs and combinedMeterUsage; job states are CREATED, PROCESSING, SUCCESS"
description: "Besides `jobType`, `startDate` and `endDate`, the ExportMeteringData body accepts `allLinkedOrgs` (\"TRUE\"/\"FALSE\") to include linked sub-orgs, and, for SUMMARY and project exports, `combinedMeterUsage` (\"TRUE\"/\"FALSE\")."
tags: ["ipu-licensing", "fact"]
x-idmc-id: "L-IPU-066"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ExportMeteringData also takes allLinkedOrgs and combinedMeterUsage; job states are CREATED, PROCESSING, SUCCESS

Besides `jobType`, `startDate` and `endDate`, the ExportMeteringData body accepts `allLinkedOrgs` ("TRUE"/"FALSE") to include linked sub-orgs, and, for SUMMARY and project exports, `combinedMeterUsage` ("TRUE"/"FALSE"). The poll returns `status` CREATED or PROCESSING until SUCCESS, and anything else is a failure. The client defaults to the last 14 days and formats dates as `YYYY-MM-DDTHH:MM:SSZ`. It sends combinedMeterUsage only when jobType is 'PROJECT', not 'PROJECT_FOLDER', so the flag never reaches project exports. Refines [L-IPU-021](../ipu-licensing/L-IPU-021.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
