---
type: "IDMC Lesson"
title: "REPO_52013: the mapping task still has its own schedule"
description: "A v2 DELETE of a mapping task that has a task-level schedule fails with `REPO_52013`."
tags: ["org-cleanup", "error", "REPO_52013"]
x-idmc-id: "L-CLEAN-008"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REPO_52013: the mapping task still has its own schedule

A v2 DELETE of a mapping task that has a task-level schedule fails with `REPO_52013`. Treat it as a sign the task is live: find the binding in the task detail (`scheduleId`), check who reads its output, and unbind deliberately only if the task really must go.

# Evidence

REPO_52013 on a delete attempt (2026-09-29)[^evidence]

[^evidence]: Field evidence
