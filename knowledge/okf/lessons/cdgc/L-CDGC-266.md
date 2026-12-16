---
type: "IDMC Lesson"
title: "Read an asset's catalog DQ scores with segments=dataQuality"
description: "GET .../data360/search/v1/assets/<identity>?scheme=internal&segments=dataQuality returns a dataQuality array with one entry per computed dimension, each carrying core.score."
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-266"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read an asset's catalog DQ scores with segments=dataQuality

GET .../data360/search/v1/assets/<identity>?scheme=internal&segments=dataQuality returns a dataQuality array with one entry per computed dimension, each carrying core.score. A gateway policy averages or thresholds these to block calls on low-quality data, and treats a missing or non-numeric score as an integrity failure.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
