---
type: "IDMC Lesson"
title: "An IPU meter that cannot read the activity log reports 0 instead of failing"
description: "An estimator that reads the activity log emitted a success status with 0.0 consumption when the log call returned 403 or nothing."
tags: ["ipu-licensing", "gotcha", "403"]
x-idmc-id: "L-IPU-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IPU meter that cannot read the activity log reports 0 instead of failing

An estimator that reads the activity log emitted a success status with 0.0 consumption when the log call returned 403 or nothing. Treat zero or unsampled consumption as unknown, not green, and fail on collector errors.

# Evidence

False green reproduced and fixed (2026-07-07)[^evidence]

[^evidence]: Field evidence
