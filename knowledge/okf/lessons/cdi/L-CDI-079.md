---
type: "IDMC Lesson"
title: "Never clone a new schedule from another application's schedule"
description: "Builders that created a schedule by GETting an existing schedule, stripping `id/orgId/createTime/updateTime/createdBy/updatedBy/startTimeUTC` and renaming it broke when that template schedule was deleted."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-079"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never clone a new schedule from another application's schedule

Builders that created a schedule by GETting an existing schedule, stripping `id/orgId/createTime/updateTime/createdBy/updatedBy/startTimeUTC` and renaming it broke when that template schedule was deleted. Create schedules from an explicit body.

# Evidence

builders' schedule paths raised after the template schedule was deleted with its application[^evidence]

[^evidence]: Field evidence
