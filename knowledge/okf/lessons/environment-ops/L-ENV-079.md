---
type: "IDMC Lesson"
title: "Before pausing a lane or a maintenance window, map every BI-read object to what refreshes it; a view's last-modified time is not its data age"
description: "List every warehouse object a BI workbook reads (`INFORMATION_SCHEMA.VIEWS` for view SQL, `__TABLES__` for tables), walk each view down to its base tables, and record its refresher, cadence, age at probe time and worst…"
tags: ["environment-ops", "process"]
x-idmc-id: "L-ENV-079"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before pausing a lane or a maintenance window, map every BI-read object to what refreshes it; a view's last-modified time is not its data age

List every warehouse object a BI workbook reads (`INFORMATION_SCHEMA.VIEWS` for view SQL, `__TABLES__` for tables), walk each view down to its base tables, and record its refresher, cadence, age at probe time and worst case during the planned pause, in four classes: (a) streaming: views over the CDC landing or a log stream (seconds); (b) event-driven: tables an event lane rewrites minutes after a change; (c) own cadence: tables written by their own taskflow, schedule or external job; (d) full-refresh only: tables nothing but the full refresh writes. Build it read-only from the warehouse metadata, the orchestrator's lane plan and the IDMC v2 workflows and schedules. `__TABLES__.last_modified_time` of a VIEW is when its definition changed, not how old its data is: query the newest timestamp in the view instead. Then fix or accept every class-(d) object before pausing full refreshes (point the tile at a live view over the same source, or accept a snapshot), and note that a 'newest data N minutes ago' header measures event age, not pipeline lag, when sources are quiet.

# Evidence

66 objects mapped read-only: 43 streaming, 9 event-driven, 13 own cadence and 1 full-refresh-only, which would have been stale for about 13.7 h during the window and was pointed at a live view; streamed objects were about 1 min behind while their view metadata read up to about 30 h old[^evidence]

[^evidence]: Field evidence
