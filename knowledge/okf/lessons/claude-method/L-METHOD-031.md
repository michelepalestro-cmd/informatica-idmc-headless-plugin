---
type: "IDMC Lesson"
title: "POST to start, GET to poll, and read per-item status inside a 200 envelope"
description: "Scans, CAI publish, migration export and import, metering export and MDM jobs work the same way: a `201` / `202` with a job id is success of the submission, not of the work."
tags: ["claude-method", "law", "405"]
x-idmc-id: "L-METHOD-031"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# POST to start, GET to poll, and read per-item status inside a 200 envelope

Scans, CAI publish, migration export and import, metering export and MDM jobs work the same way: a `201` / `202` with a job id is success of the submission, not of the work. Poll the job (a `GET` on the starter path returns 405 by design). Items can fail inside a `200` envelope (CAI publish `itemDetail[].itemState`, catalog `207 Multi-Status`, import per-object states), so read every item before reporting.

# Evidence

The pattern behind every headless win in the corpus[^evidence]

[^evidence]: Field evidence
