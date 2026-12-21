---
type: "IDMC Lesson"
title: "Activity-log and v2 local times are UTC-4 on a US west pod too: the offset is not the pod's zone, so always read the *Utc fields"
description: "On a us-west pod (usw1) the activity-log `startTime`/`endTime` still read 4 hours behind `startTimeUtc`/`endTimeUtc` with a 'Z' suffix, the same offset as on an east pod, so the offset is not pod-local time (and not Pac…"
tags: ["auth", "overturned"]
x-idmc-id: "L-AUTH-094"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Activity-log and v2 local times are UTC-4 on a US west pod too: the offset is not the pod's zone, so always read the *Utc fields

On a us-west pod (usw1) the activity-log `startTime`/`endTime` still read 4 hours behind `startTimeUtc`/`endTimeUtc` with a 'Z' suffix, the same offset as on an east pod, so the offset is not pod-local time (and not Pacific time either, as an earlier note assumed). Never derive the offset from the pod: use `startTimeUtc`/`endTimeUtc` for completion and durations, and re-check schedules' startTime against startTimeUTC after any daylight-saving change. Refines [L-AUTH-014](../auth/L-AUTH-014.md).

# Evidence

Activity-log rows read 2026-10-18/19 on a usw1 org: endTime - endTimeUtc = -4 h on every row[^evidence]

[^evidence]: Field evidence
