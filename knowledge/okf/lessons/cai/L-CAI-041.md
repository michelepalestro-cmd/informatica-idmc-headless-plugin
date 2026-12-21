---
type: "IDMC Lesson"
title: "CAI runs never appear in the Data Integration activity log"
description: "`/api/v2/activity/activityLog` reports mapping-task and taskflow runs; CAI process invocations are not there."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-041"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI runs never appear in the Data Integration activity log

`/api/v2/activity/activityLog` reports mapping-task and taskflow runs; CAI process invocations are not there. Capture CAI evidence from the invocation responses (a row per call in your own table), from restadmin, or from Operational Insights.

# Evidence

runs absent from the activity log (2026-07-09)[^evidence]

[^evidence]: Field evidence
