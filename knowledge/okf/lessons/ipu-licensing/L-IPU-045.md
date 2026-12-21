---
type: "IDMC Lesson"
title: "IPU metering needs an org-admin Consumption API entitlement; actuals are UI-only"
description: "Every metering GET returned 404 'No static resource' on a trial org, so a support request to enable a Consumption/Metering API was planned and actuals were called UI-only."
tags: ["ipu-licensing", "wall", "404"]
x-idmc-id: "L-IPU-045"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
status: "deprecated"
superseded_by: "/lessons/ipu-licensing/L-IPU-021.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IPU metering needs an org-admin Consumption API entitlement; actuals are UI-only

Every metering GET returned 404 'No static resource' on a trial org, so a support request to enable a Consumption/Metering API was planned and actuals were called UI-only. The async ExportMeteringData job worked with no new entitlement. Was believed 2026-07-04 (same day); overturned by [L-IPU-021](../ipu-licensing/L-IPU-021.md).

# Evidence

201 + job id from the export (2026-07-04)[^evidence]

[^evidence]: Field evidence
