---
type: "IDMC Lesson"
title: "Swap tasks inside existing taskflows in place, keeping ids and schedules"
description: "For each workflow: 1."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-143"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Swap tasks inside existing taskflows in place, keeping ids and schedules

For each workflow: 1. `GET /api/v2/workflow/<wfId>` and back up the whole body to a timestamped file. 2. Build the new task list. Every replaced task becomes its successor, once, at its first occurrence (`{"@type":"workflowTask","taskId":"<new>","type":"MTT","name":"<new>","stopOnError":..,"stopOnWarning":..}`); keep the others. 3. Re-sort by a stage function (landing, raw, staging, DQ, reverse-ETL, SaaS). 4. POST without the audit fields, then GET and check the task count and `scheduleId`. Rollback = POST each backed-up body.

# Evidence

plan/apply/rollback tooling with a backup per workflow (staged)[^evidence]

[^evidence]: Field evidence
