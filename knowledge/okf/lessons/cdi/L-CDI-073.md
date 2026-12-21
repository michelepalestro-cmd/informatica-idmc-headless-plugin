---
type: "IDMC Lesson"
title: "Create a v2 schedule with an explicit body: startTime pod-local plus startTimeUTC"
description: "`POST /api/v2/schedule {\"@type\":\"schedule\",\"name\":\"<tag>_<app>_<cadence>\",\"description\":\"...\",\"interval\":\"Hourly\"|\"Daily\"|\"Minutely\",\"frequency\":<n>,\"timeZoneId\":\"GMT\",\"startTime\":\"<pod-local time>Z\",\"startTimeUTC\":\"<tr…"
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-073"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a v2 schedule with an explicit body: startTime pod-local plus startTimeUTC

`POST /api/v2/schedule {"@type":"schedule","name":"<tag>_<app>_<cadence>","description":"...","interval":"Hourly"|"Daily"|"Minutely","frequency":<n>,"timeZoneId":"GMT","startTime":"<pod-local time>Z","startTimeUTC":"<true UTC>Z","weekDay":false,"dayOfMonth":0,"mon":true,...,"sun":true}`. On a UTC-4 pod, local = UTC − 4 h (the API read `startTime` as pod-local and set `startTimeUTC = startTime + 4 h`). Read `startTimeUTC` back. Create migration schedules unbound, and make the create idempotent by name.

# Evidence

the first target runs fired at the expected UTC minutes; startTimeUTC read back[^evidence]

[^evidence]: Field evidence
