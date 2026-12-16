---
type: "IDMC Lesson"
title: "The metering summary GETs return 404; use the export"
description: "`GET /public/core/v3/license/metering/MeteringUsageSummary`, `AssetUsageSummary`, `/metering/summary` and `/consumption-summary` answered 404 'No static resource' on orgs where the async export worked."
tags: ["ipu-licensing", "gotcha", "404"]
x-idmc-id: "L-IPU-022"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The metering summary GETs return 404; use the export

`GET /public/core/v3/license/metering/MeteringUsageSummary`, `AssetUsageSummary`, `/metering/summary` and `/consumption-summary` answered 404 'No static resource' on orgs where the async export worked. Do not read that 404 as 'metering is not entitled'.

# Evidence

404 on every summary path (2026-07-04 to 2026-07-26)[^evidence]

[^evidence]: Field evidence
