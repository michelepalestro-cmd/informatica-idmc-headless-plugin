---
type: "IDMC Lesson"
title: "A CAI process can orchestrate CDI jobs and return the run id"
description: "A process that calls the CDI job API (`POST /api/v2/job`) can start a mapping task and return its run id, which gives REST-triggered orchestration through CAI."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-092"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-07"}]
stale_after: "2026-11-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CAI process can orchestrate CDI jobs and return the run id

A process that calls the CDI job API (`POST /api/v2/job`) can start a mapping task and return its run id, which gives REST-triggered orchestration through CAI. Keep the task ids it uses current: pointing at deleted tasks made the process return 500.

# Evidence

200 with a run id and 208 rows landed; stale task ids gave 500 (2026-07-07)[^evidence]

[^evidence]: Field evidence
