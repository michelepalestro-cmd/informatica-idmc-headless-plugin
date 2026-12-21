---
type: "IDMC Lesson"
title: "Idempotent seeders and a file-locked task board for a large backlog"
description: "Write every backlog seeder as append-only with dedup by name: re-running all seeders and getting `added=0` from each is a cheap proof that every known item is on the board."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-085"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Idempotent seeders and a file-locked task board for a large backlog

Write every backlog seeder as append-only with dedup by name: re-running all seeders and getting `added=0` from each is a cheap proof that every known item is on the board. A simple file-locked board also works for a fleet: a `tasks.json` backlog, a CLI whose `next` atomically claims one task under a file lock (only the claimer can finish it), stale claims reaped after 30 minutes, an append-only ledger and one artifact per task. When a large fan-out partly fails on rate limits, resume only the failed groups from the per-agent results already in the journal.

# Evidence

354 tasks drained from 32% to 100% in one session with waves of 14 workers and zero overlap[^evidence]

[^evidence]: Field evidence
