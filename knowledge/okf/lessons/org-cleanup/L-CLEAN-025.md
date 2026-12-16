---
type: "IDMC Lesson"
title: "'In no taskflow' is not 'unused'"
description: "A task outside every taskflow can still run on its own schedule, feed an application endpoint, or be started by an external orchestrator by id."
tags: ["org-cleanup", "gotcha"]
x-idmc-id: "L-CLEAN-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'In no taskflow' is not 'unused'

A task outside every taskflow can still run on its own schedule, feed an application endpoint, or be started by an external orchestrator by id. Check its detail GET for `scheduleId`, search the application code and views for its output, and grep orchestrator plans and id files before deleting it. Also check whether its target is still a table: one flagged task wrote a table that had become a live view, so it was obsolete rather than a data bug.

# Evidence

one 'orphan' had its own hourly schedule and fed an app API; another was obsolete (2026-09-29)[^evidence]

[^evidence]: Field evidence
