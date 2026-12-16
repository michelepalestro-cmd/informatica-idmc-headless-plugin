---
type: "IDMC Lesson"
title: "Job arithmetic: one job per task run plus one per taskflow run"
description: "Count 1 job per task run and 1 per taskflow run."
tags: ["ipu-licensing", "perf", "440", "557"]
x-idmc-id: "L-IPU-042"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Job arithmetic: one job per task run plus one per taskflow run

Count 1 job per task run and 1 per taskflow run. A 16-20-task event lane costs 17-21 jobs per user event; a 62-task full lane costs 63; a 5-task taskflow every 5 minutes is 5 x 288 = 1,440 jobs a day (about 10,000 a week). An event-driven pipeline (per-sign-up and per-event lanes, a full lane every 4 hours, a 5-minute feed) came to about 3,200-3,600 jobs a day, roughly 100,000 a month, against a 10,000-a-month cap, while all hourly schedules alone were about 650 a day; back-to-back event lanes under test traffic burned about 4,000 jobs in one day. On a trial org whose licence page hides the limit, an economy cadence still burned 520-557 jobs a day (about 16-17k a month); a two-hour fast window cost about 280 jobs and three story-test rounds 150-300. What saved jobs: folding 11 SaaS tasks into one mapping (about 175 a day, [L-CDI-170](../cdi/L-CDI-170.md)) and reading the CDC replicas instead of re-ingesting (3 jobs per lane run). What did not: moving CAI work elsewhere (CAI calls are not jobs, [L-IPU-044](../ipu-licensing/L-IPU-044.md)) and pushdown (one job per run either way). Count from each source, not one log: the activity log for tasks and taskflows (top-level rows plus taskflow children, [L-IPU-024](../ipu-licensing/L-IPU-024.md)), the profiling service's run history for profiles and the catalog jobs API for scans ([L-IPU-055](../ipu-licensing/L-IPU-055.md)).

# Evidence

Activity-log counts over four days, about 10,011 jobs (2026-09-25 to 2026-09-28); ledger readings 722 -> 763 -> 806 jobs across one test wave and 1,650 -> 1,944 over a 2-hour round, projecting 12-16 days to the hard cap (2026-10-01 to 2026-10-03)[^evidence]

[^evidence]: Field evidence
