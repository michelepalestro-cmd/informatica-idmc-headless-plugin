---
type: "IDMC Lesson"
title: "Event-driven lanes: coalesce, round-robin, guests beside a long lane with per-table conflict locks, priority, quiet window"
description: "- **Coalesce:** events increment a pending counter per lane instead of starting a run each, and the next run takes all pending events."
tags: ["cdi", "process", "REPO_17314"]
x-idmc-id: "L-CDI-128"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Event-driven lanes: coalesce, round-robin, guests beside a long lane with per-table conflict locks, priority, quiet window

- **Coalesce:** events increment a pending counter per lane instead of starting a run each, and the next run takes all pending events. - **Gap:** a minimum gap per lane limits starts (0 = start as soon as something is pending). - **Fairness:** alternate between event lanes. - **Guests, not one global lock:** a single run lock made a new record wait behind a 20-minute full refresh (1,027 s to its golden record in one case). Admit the critical event lane (new records) as a guest beside a running lane, one guest per lane, and block only real conflicts per table: the same mapping task, two writes of one table, or a read of a table another run is writing. Lower-value event lanes wait for a running full lane, which refreshes the same targets anyway. - **Priority:** new-record lane > file lane > activity lane > full lane. A lower-priority run starts no task that a waiting higher-priority task conflicts with (bounded wait, for example 600 s), keeps at most concurrency minus 2 tasks while a higher-priority run is active (1 while a new-record run is), and a global cap limits tasks across all runs. - **Critical path first:** in the new-record lane, tasks that are not on the path to the golden table start only after it lands. - **Soft-fail side tasks:** a failed DQ side task is reported (the run ends FAILED and alerts) but does not stop activation, reverse-ETL or SaaS tasks; one DQ task's heap OOM had stopped the whole downstream tail. - **One retry** per task for transient failures only, never for the job-cap error ([L-CDI-205](../cdi/L-CDI-205.md)). - **Quiet window:** hold event lanes before a scheduled full run, and block full refreshes in a blackout window (plus 30 min before it). - **Drain:** while a drain file exists no run starts, so the orchestrator can be recreated between runs; every switch (plan, lanes, guests, blackout) drains, waits for idle, recreates the orchestrator and then runs one catch-up for the events queued meanwhile. Because IDMC refuses a second taskflow that runs the same tasks (REPO_17314), the orchestrator, not IDMC schedules, owns every start. - **Latency:** a 5 s scheduler tick keeps pickup latency low.

# Evidence

Before round-robin one event lane starved the other (2026-09-26); record to golden 76-88 s both solo and beside a full refresh (was up to 1,027 s); later lanes 38/38 and 23/23 tasks ok with guests and retries; a 93-check sandbox suite (side-by-side runs, per-table overlap, caps, soft-fail, drain, blackout) passed before every deploy (2026-09-29/30)[^evidence]

[^evidence]: Field evidence
