---
type: "IDMC Lesson"
title: "Replace an unpublishable taskflow with RunAJob dependency waves and a native schedule"
description: "Fire each task with `POST /api/v2/job` in dependency waves derived from the tasks' source reads."
tags: ["cdi", "decision"]
x-idmc-id: "L-CDI-072"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Replace an unpublishable taskflow with RunAJob dependency waves and a native schedule

Fire each task with `POST /api/v2/job` in dependency waves derived from the tasks' source reads. After each wave, barrier-poll the activity log until every run is terminal, matching runs by `runId`. Pre-truncate targets whose connector ignores truncate, fail loudly on any state 3, and offer dry-run and resume-from-wave. A published taskflow's run-URL trigger script should use distinct exit codes (success, failed, timeout, URL not configured) so callers can fall back.

# Evidence

22 tasks in 5 waves, exit 0, gold matching the baseline exactly[^evidence]

[^evidence]: Field evidence
