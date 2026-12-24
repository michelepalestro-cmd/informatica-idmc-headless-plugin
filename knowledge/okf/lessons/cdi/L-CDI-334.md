---
type: "IDMC Lesson"
title: "A schedule can be 'enabled' and still never fire: check what is bound to it and who started each run"
description: "`ts_get_schedule_details` (MCP) and `GET /api/v2/schedule/<id>` report `status: enabled` for a schedule that no task or taskflow references."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-334"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A schedule can be 'enabled' and still never fire: check what is bound to it and who started each run

`ts_get_schedule_details` (MCP) and `GET /api/v2/schedule/<id>` report `status: enabled` for a schedule that no task or taskflow references. Only the binding makes it run: read `scheduleId` on the taskflow (`GET /api/v2/workflow/<id>`) and on each task detail (the list omits it, [L-CDI-008](../cdi/L-CDI-008.md)). Then confirm in the activity log: runs started by the scheduler differ from runs started on demand (`startedBy` and `runContextType`, for example `REST_API_V2` for API and MCP starts). Never document 'runs nightly' from the schedule read alone. Binding is a write that makes the pipeline write to its targets every night, so it needs the owner's go-ahead ([L-CDI-075](../cdi/L-CDI-075.md) for the bind call).

# Evidence

Schedule read enabled over MCP and REST; taskflow scheduleId empty; every run in the log REST_API_V2 by a user; the first due time passed with no run[^evidence]

[^evidence]: Field evidence
