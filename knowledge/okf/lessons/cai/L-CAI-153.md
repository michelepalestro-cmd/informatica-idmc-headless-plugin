---
type: "IDMC Lesson"
title: "Orchestrate CDI taskflows from a CAI process with no agent: IDMC login, v2 job, then poll the activity log, behind a Milestone"
description: "A process on the Cloud Server can run Data Integration work through the IDMC REST API in a service connector: an IDMC login (user and password held as connection secrets), `POST /api/v2/job` {taskId, taskType WORKFLOW o…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-153"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Orchestrate CDI taskflows from a CAI process with no agent: IDMC login, v2 job, then poll the activity log, behind a Milestone

A process on the Cloud Server can run Data Integration work through the IDMC REST API in a service connector: an IDMC login (user and password held as connection secrets), `POST /api/v2/job` {taskId, taskType WORKFLOW or MTT}, then poll `GET /api/v2/activity/activityLog?taskId=<id>&runId=<runId>` every 15-20 s with a Wait + Jump loop. A synchronous REST invoke of the process times out at about 90 s, so reply first with a Milestone ('STARTED run N' in about 2 s) and let the process continue. Use a dedicated integration user: a password change of that user makes the process fault in about 1 s and can lock the account ([L-AUTH-092](../auth/L-AUTH-092.md)).

# Evidence

Run button: 6/6 taskflow steps + 2 follow-up tasks green in 186-282 s, milestone reply in 2 s (2026-10-16)[^evidence]

[^evidence]: Field evidence
