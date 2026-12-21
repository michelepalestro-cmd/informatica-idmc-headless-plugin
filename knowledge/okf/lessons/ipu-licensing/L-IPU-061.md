---
type: "IDMC Lesson"
title: "Attribute job burn to the trigger of each run before trimming: a schedule can read Daily while an external starter runs the work hourly"
description: "Before cutting cadence to fit a job cap, group the activity-log runs by what started them: `runContextType` (`SCHEDULER` or `REST_API_V2`) and `startedBy` on each top-level row (L-IPU-024), with taskflow children counte…"
tags: ["ipu-licensing", "process"]
x-idmc-id: "L-IPU-061"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Attribute job burn to the trigger of each run before trimming: a schedule can read Daily while an external starter runs the work hourly

Before cutting cadence to fit a job cap, group the activity-log runs by what started them: `runContextType` (`SCHEDULER` or `REST_API_V2`) and `startedBy` on each top-level row ([L-IPU-024](../ipu-licensing/L-IPU-024.md)), with taskflow children counted under their parent ([L-IPU-043](../ipu-licensing/L-IPU-043.md)). In one org two IDMC schedules already read `Daily` while their work still ran hourly, started over REST by an external lane controller, so the burn had to be cut in the controller's configuration; editing the schedules would have saved nothing. Read each schedule's `interval` and `frequency` too, never its name: one named hourly ran every 4 hours.

# Evidence

Two schedules already read Daily while the activity log showed their work running hourly from REST starts by an external lane controller (2026-10-03); a schedule named hourly that ran every 4 hours (2026-09-29)[^evidence]

[^evidence]: Field evidence
