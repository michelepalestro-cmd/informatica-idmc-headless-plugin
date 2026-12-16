---
type: "IDMC Lesson"
title: "Budget jobs per lane and put a quota breaker in anything that triggers jobs"
description: "Levers: coalesce events into one lane run (a minimum gap between event lanes), run the full lane less often, slow high-frequency feeds (5-minute to hourly saved 1,440 jobs a day), consolidate many small tasks into fewer…"
tags: ["ipu-licensing", "recipe", "440", "500", "557"]
x-idmc-id: "L-IPU-043"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Budget jobs per lane and put a quota breaker in anything that triggers jobs

Levers: coalesce events into one lane run (a minimum gap between event lanes), run the full lane less often, slow high-frequency feeds (5-minute to hourly saved 1,440 jobs a day), consolidate many small tasks into fewer mappings, freeze test traffic before a demo, and prefer CDC or CAI for per-event freshness. Breaker: on the quota error, pause the job-triggering lanes for a backoff (60 min), let one probe through, clear on success, send at most one alert per 24 h, and expose 'blocked until' on the health endpoint. Before a cutover into a trial org, confirm its job limit or cut over with a budgeted cadence. Keep your own monthly job ledger, because the cap and its count cannot be read ([L-IPU-041](../ipu-licensing/L-IPU-041.md)) and the activity log keeps only a few days: every ~10 minutes page `GET /api/v2/activity/activityLog?rowLimit=1000&offset=<n>` (newest first) and insert each entry into a ledger keyed by the entry `id` (idempotent); stop paging when a page inserts nothing, reaches the previous month or returns fewer than 1,000 rows. Count each top-level entry as one job and each child of a taskflow entry as one more (a stand-alone task's own sub-entry is its session, not a second job). Derive month-to-date jobs, the last 24 h, the top sources, the projected month end (jobs + jobs_24h x days left) and the days left before the hard threshold, expose them on a health endpoint, and shed load in two steps: SOFT at about 85% (for example 8,500 of 10,000: coalesce event lanes to a long gap, slow periodic feeds) and HARD at about 95% (start no automatic batch lane until the month resets), with one alert per level per month; CDC and a database-trigger -> CAI relay keep running. Assume a new or trial org is capped even when its limits read -1. Projections matter more than the month-to-date count: one day at a heavy test pace (557 jobs) projected about 17,500 for the month. For reset-window ambiguity see [L-IPU-059](../ipu-licensing/L-IPU-059.md).

# Evidence

Breaker deployed; lanes paused instead of failing per event (2026-09-28); the ledger and thresholds in an orchestrator from 2026-09-29: 3,369 jobs month-to-date and 1,392 in 24 h through a migration week, about 220 a day after consolidation, a 557-job day projecting about 17,450 (2026-10-01)[^evidence]

[^evidence]: Field evidence
