---
type: "IDMC Lesson"
title: "A schedule is not proven until an unattended run fires green"
description: "Setting a schedule (in the API and in persisted config) proves only configuration."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-040"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A schedule is not proven until an unattended run fires green

Setting a schedule (in the API and in persisted config) proves only configuration. Treat it as "set, not yet proven to auto-fire" until a run started by the scheduler itself, not a manual trigger, completes successfully at its window. The same holds for IDMC task and taskflow schedules and for host crons (prove a cron fix by waiting for one autonomous fire).

# Evidence

Manual runs green while the first unattended run was still pending[^evidence]

[^evidence]: Field evidence
