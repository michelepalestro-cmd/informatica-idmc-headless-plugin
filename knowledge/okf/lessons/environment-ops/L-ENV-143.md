---
type: "IDMC Lesson"
title: "v3 list envelopes differ per resource: schedule is {schedules:[]}, securityLog is {entries:[]}, userGroups is a bare array"
description: "`GET /public/core/v3/schedule` returns `{\"schedules\":[...]}`, not an array; each schedule carries `id`, `scheduleFederatedId`, `timeZoneId` (not `timezone`), integer `dayOfMonth`, `weekDay` and booleans `sun`..`sat`."
tags: ["environment-ops", "fact", "404"]
x-idmc-id: "L-ENV-143"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 list envelopes differ per resource: schedule is {schedules:[]}, securityLog is {entries:[]}, userGroups is a bare array

`GET /public/core/v3/schedule` returns `{"schedules":[...]}`, not an array; each schedule carries `id`, `scheduleFederatedId`, `timeZoneId` (not `timezone`), integer `dayOfMonth`, `weekDay` and booleans `sun`..`sat`. `GET /public/core/v3/securityLog` (singular; `/securityLogs` is 404 'No static resource') wraps rows in `{"entries":[...]}` with `actor`, `actionEvent`, `actionCategory`, `objectId`, `objectName`, `entryTime`. `GET /public/core/v3/userGroups` returns a bare array whose name field is `userGroupName` and whose `roles[]`/`users[]` are objects, and v3 users rows carry `groups[]` and `roles[]` as objects. Decode each list by its own shape; a client typed from the docs failed on all four. Refines [L-CDI-309](../cdi/L-CDI-309.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
