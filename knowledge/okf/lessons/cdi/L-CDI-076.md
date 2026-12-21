---
type: "IDMC Lesson"
title: "Ending a schedule: set endTime and endTimeUTC; a v3 disable PATCH returns V3API_007"
description: "`endTime` is read as pod-local even when written with `Z`: an `endTime` of \"23:40Z\" meant 03:40Z on a UTC-4 pod, and the lane kept running and failing."
tags: ["cdi", "gotcha", "400"]
x-idmc-id: "L-CDI-076"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ending a schedule: set endTime and endTimeUTC; a v3 disable PATCH returns V3API_007

`endTime` is read as pod-local even when written with `Z`: an `endTime` of "23:40Z" meant 03:40Z on a UTC-4 pod, and the lane kept running and failing. Set both `endTime` and `endTimeUTC` on a :05 boundary, and confirm no run fires after it. `PATCH /public/core/v3/schedule/<id> {"status":"disabled"}` returned `400 V3API_007`. Unbinding (`scheduleId:null`) is the simpler stop.

# Evidence

a schedule ran 4 hours longer than intended until both fields were set; the last run came just before the fixed end[^evidence]

[^evidence]: Field evidence
