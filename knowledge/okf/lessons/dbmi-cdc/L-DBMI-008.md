---
type: "IDMC Lesson"
title: "`job/resume` on a deployed job that never started returns 409 `WRONG_ACTION_FOR_DEPLOYED_JOB`"
description: "Start a freshly deployed job with `job/start`; `job/resume` answers 409 `WRONG_ACTION_FOR_DEPLOYED_JOB`."
tags: ["dbmi-cdc", "error", "409"]
x-idmc-id: "L-DBMI-008"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# `job/resume` on a deployed job that never started returns 409 `WRONG_ACTION_FOR_DEPLOYED_JOB`

Start a freshly deployed job with `job/start`; `job/resume` answers 409 `WRONG_ACTION_FOR_DEPLOYED_JOB`. `job/resume` is for a job that was stopped or failed, and it served as the rollback and auto-recovery verb later.

# Evidence

single run 2026-09-22; resume of stopped and failed jobs 2026-09-26 and 2026-09-28[^evidence]

[^evidence]: Field evidence
