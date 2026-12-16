---
type: "IDMC Lesson"
title: "REPO_52013 on delete means the task is bound to a schedule, so it is live"
description: "A v2 DELETE of a mapping task that has its own task-level schedule fails with `REPO_52013`."
tags: ["cdi", "error", "REPO_52013"]
x-idmc-id: "L-CDI-053"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REPO_52013 on delete means the task is bound to a schedule, so it is live

A v2 DELETE of a mapping task that has its own task-level schedule fails with `REPO_52013`. Treat it as proof the task is live, not an orphan: find the binding in the task detail (`scheduleId`), check who reads its output, and unbind deliberately only if the task really should go.

# Evidence

a prune attempt hit REPO_52013 on a task that looked unreferenced[^evidence]

[^evidence]: Field evidence
