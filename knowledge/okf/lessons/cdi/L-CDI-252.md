---
type: "IDMC Lesson"
title: "Poll a linear taskflow run with taskId AND runId: child entries carry their own runIds"
description: "The activity log lists finished runs only, and a linear taskflow's row holds its tasks in `entries[]` (L-CDI-061), each with its own `runId`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-252"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Poll a linear taskflow run with taskId AND runId: child entries carry their own runIds

The activity log lists finished runs only, and a linear taskflow's row holds its tasks in `entries[]` ([L-CDI-061](../cdi/L-CDI-061.md)), each with its own `runId`. Matching 'runId == my run' anywhere in the response therefore matched a child task's entry and reported the taskflow finished early. Query `GET /api/v2/activity/activityLog?taskId=<workflowId>&runId=<runId>`: it returns an empty array until that taskflow run ends, then exactly one row, whose top-level state and endTimeUtc are the taskflow's. Refines [L-CDI-059](../cdi/L-CDI-059.md).

# Evidence

Premature 'finished' with the loose match; the runId-filtered poll ended exactly when the run did (2026-10-16)[^evidence]

[^evidence]: Field evidence
