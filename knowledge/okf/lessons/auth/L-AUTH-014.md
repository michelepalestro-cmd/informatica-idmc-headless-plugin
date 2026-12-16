---
type: "IDMC Lesson"
title: "v2 and activity-log times are pod-local but labelled Z: use the *Utc fields"
description: "On the pods seen, v2 `createTime`/`startTime` and activity-log `startTime`/`endTime` were pod-local time (UTC-4) carrying a `Z` suffix."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-014"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 and activity-log times are pod-local but labelled Z: use the *Utc fields

On the pods seen, v2 `createTime`/`startTime` and activity-log `startTime`/`endTime` were pod-local time (UTC-4) carrying a `Z` suffix. Use `startTimeUtc`/`endTimeUtc` from `GET /api/v2/activity/activityLog` to detect completion, and set schedules with both `startTime` (pod-local) and `startTimeUTC`; a fixed -4 h offset is only a fallback.

# Evidence

A job list looked 4 h stale after an org move until the *Utc fields were used; re-verified (2026-09-28)[^evidence]

[^evidence]: Field evidence
