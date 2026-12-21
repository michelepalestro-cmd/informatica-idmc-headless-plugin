---
type: "IDMC Lesson"
title: "Metering export caps: 5 active jobs per org, SUMMARY/JOB windows up to 180 days, ZIP kept 3 days, PARTIAL_SUCCESS is downloadable"
description: "Vendor docs: an org can have at most 5 active metering export jobs (status CREATED or PROCESSING), so queue further requests."
tags: ["ipu-licensing", "fact"]
x-idmc-id: "L-IPU-070"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Metering export caps: 5 active jobs per org, SUMMARY/JOB windows up to 180 days, ZIP kept 3 days, PARTIAL_SUCCESS is downloadable

Vendor docs: an org can have at most 5 active metering export jobs (status CREATED or PROCESSING), so queue further requests. Date windows: SUMMARY and job-level exports up to 180 days; PROJECT_FOLDER and ASSET up to 30 days. The ZIP from `GET .../license/metering/ExportMeteringData/<jobId>/download` (application/zip) is kept for 3 days after SUCCESS or PARTIAL_SUCCESS; a PARTIAL_SUCCESS ZIP downloads but may be incomplete, so flag it rather than treat it as final. SUMMARY needs access rights to the parent org and every linked org. Refines [L-IPU-021](../ipu-licensing/L-IPU-021.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
