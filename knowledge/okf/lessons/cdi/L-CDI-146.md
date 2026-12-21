---
type: "IDMC Lesson"
title: "Before calling a task an orphan, check task-level schedules, app readers and orchestrator id lists"
description: "\"Not in any taskflow\" is not enough to call a task unused."
tags: ["cdi", "law"]
x-idmc-id: "L-CDI-146"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before calling a task an orphan, check task-level schedules, app readers and orchestrator id lists

"Not in any taskflow" is not enough to call a task unused. Check its detail GET for a task-level `scheduleId` (the list hides it). Check whether any app endpoint or view reads its output table. Check whether an orchestrator or host script starts it by id: grep the baked plan, workflow files and host id files.

# Evidence

an "orphan" had its own hourly schedule and fed an app API; REPO_52013 on its delete[^evidence]

[^evidence]: Field evidence
