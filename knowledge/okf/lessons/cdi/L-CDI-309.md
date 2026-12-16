---
type: "IDMC Lesson"
title: "v3 schedule PATCH needs a schedules[] wrapper with id and scheduleFederatedId, which likely explains V3API_007 on a bare {status:disabled}"
description: "The CLI updates a schedule with `PATCH /public/core/v3/schedule/<id>` and the body `{\"schedules\":[{\"id\":\"<id>\",\"scheduleFederatedId\":\"<fedId from GET /schedule/<id>>\",\"status\":\"disabled\", ...changed fields}]}`."
tags: ["cdi", "gotcha", "400"]
x-idmc-id: "L-CDI-309"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 schedule PATCH needs a schedules[] wrapper with id and scheduleFederatedId, which likely explains V3API_007 on a bare {status:disabled}

The CLI updates a schedule with `PATCH /public/core/v3/schedule/<id>` and the body `{"schedules":[{"id":"<id>","scheduleFederatedId":"<fedId from GET /schedule/<id>>","status":"disabled", ...changed fields}]}`. The KB records `400 V3API_007` for a bare `{"status":"disabled"}` body. Create is `POST /public/core/v3/schedule` with `name` and `startTime`, plus optional `interval`, `frequency`, `status`, `endTime`, `rangeStartTime`, `rangeEndTime`, `timeZoneId`, `weekDay`, `dayOfMonth`, `weekOfMonth`, `dayOfWeek` and `sun`..`sat`. List filters use `q=status=="enabled";interval=="<i>";updateTime>="<ts>"`. Retest the disable with the wrapper. Refines [L-CDI-076](../cdi/L-CDI-076.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
