---
type: "IDMC Lesson"
title: "US pods stamp local UTC-4 times with a Z; use the *Utc fields"
description: "On the US pods seen, v2 `createTime`/`startTime` and activity-log `startTime`/`endTime` are pod-local (UTC-4) but labelled `Z`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-063"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# US pods stamp local UTC-4 times with a Z; use the *Utc fields

On the US pods seen, v2 `createTime`/`startTime` and activity-log `startTime`/`endTime` are pod-local (UTC-4) but labelled `Z`. Use `startTimeUtc`/`endTimeUtc` for elapsed-time, freshness and completion logic. Schedules take both `startTime` (pod-local) and `startTimeUTC` ([L-CDI-073](../cdi/L-CDI-073.md)).

# Evidence

a 4-hour offset between `startTime` and `startTimeUtc` on two pods[^evidence]

[^evidence]: Field evidence
