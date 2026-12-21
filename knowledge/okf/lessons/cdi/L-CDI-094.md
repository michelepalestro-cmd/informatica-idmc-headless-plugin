---
type: "IDMC Lesson"
title: "Evidence tasks: append-only snapshots, a once-per-day guard, and a run log written by load jobs"
description: "- **Daily snapshot:** a Write-append task whose SQL ends in `WHERE NOT EXISTS (SELECT 1 FROM <target> d WHERE d.snapshot_date = CURRENT_DATE())`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-094"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Evidence tasks: append-only snapshots, a once-per-day guard, and a run log written by load jobs

- **Daily snapshot:** a Write-append task whose SQL ends in `WHERE NOT EXISTS (SELECT 1 FROM <target> d WHERE d.snapshot_date = CURRENT_DATE())`. An hourly schedule then writes once per UTC day. - **Run log:** after each lane, append one row per task run (`run_id, task, kind, target, rows_written, status, error, started_at, ended_at`) with a **load job**, not streaming, so rows are queryable and correctable at once. A failed log write must never mask the pipeline result. - **Keep append snapshots out of event-driven consolidated mappings:** an append-mode snapshot target folded into a multi-target mapping inherits that mapping's cadence, so in a per-event lane every event appends another snapshot row. Leave append snapshots in their own task on their own schedule (with the once-per-day guard), consolidate only truncate-loaded targets into event-driven mappings, check every target's write disposition in the swap spec, and run the new mapping twice in a row: the second run must not change row counts.

# Evidence

hourly snapshot runs wrote once per UTC day; run-log history queried by consoles and rehydrated after restarts; a readiness snapshot kept on its own task during a consolidation swap, with the double-run idempotency check part of the parity method (2026-09-29)[^evidence]

[^evidence]: Field evidence
