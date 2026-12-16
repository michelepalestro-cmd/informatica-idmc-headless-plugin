---
type: "IDMC Lesson"
title: "Read activityMonitor and activityLog with the right fields, and page the log to the window start"
description: "activityMonitor (`GET /api/v2/activity/activityMonitor?details=true`, running only) names the job in `taskName` (objectName is empty) and the state in `executionState`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-312"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read activityMonitor and activityLog with the right fields, and page the log to the window start

activityMonitor (`GET /api/v2/activity/activityMonitor?details=true`, running only) names the job in `taskName` (objectName is empty) and the state in `executionState`. activityLog (completed only) names it in `objectName`, and `state == 3` means failed. Use `startTimeUtc`/`endTimeUtc`. Entries carry every transformation's stats (multi-MB pages), so always send `rowLimit`, page with `offset`, filter with `taskId`, and give a 120 s timeout (30 s failed in production). A fixed newest-N pull silently missed failures on a busy org. Refines [L-CDI-288](../cdi/L-CDI-288.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
