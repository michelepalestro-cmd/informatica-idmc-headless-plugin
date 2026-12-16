---
type: "IDMC Lesson"
title: "At the monthly job cap only the first run of a lane carries the error; the rest log as zero-row non-success, and 'last successful run' freshness freezes"
description: "When the monthly job limit is hit, the run that starts first fails with 'You have exceeded your monthly limit of 10,000 jobs.', and the remaining tasks of each lane are recorded with an empty error, 0 rows and a state o…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-060"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# At the monthly job cap only the first run of a lane carries the error; the rest log as zero-row non-success, and 'last successful run' freshness freezes

When the monthly job limit is hit, the run that starts first fails with 'You have exceeded your monthly limit of 10,000 jobs.', and the remaining tasks of each lane are recorded with an empty error, 0 rows and a state outside 1/2/3 (state 4 in a run ledger mirrored from the activity log). In 2 hours that was 8 FAILED runs carrying the message against 121 such zero-row runs across 33 tasks, and event-triggered lanes kept adding about 54 attempts an hour. Downstream effects: a breaker or alert that matches the message only on FAILED rows sees a fraction of the blocked runs; 'success rate' tiles over a longer window keep reading high (93.8%); a 'last IDMC run' freshness header and any '24 h rows processed' tile freeze, then decay to 0 as the last success leaves the window; batch read-backs (SaaS to warehouse) and batch-only enrichment stop silently. Treat any non-SUCCESS/WARNING state with zero rows after a cap error as blocked by the cap ([L-CDI-132](../cdi/L-CDI-132.md)), derive BI freshness from the newest CDC landing (CDC keeps running at the cap, [L-DBMI-044](../dbmi-cdc/L-DBMI-044.md)), label batch-fed tiles 'paused since <last success> (job limit)', and point reconciliation views at real-time sources where they exist ([L-CAI-113](../cai/L-CAI-113.md)). Whether state 4 is the raw activity-log code or the orchestrator's pass-through of it was not isolated.

# Evidence

Run ledger grouped by state: SUCCESS until the cap, 8 FAILED with the cap message, then 121 zero-row state-4 runs over about 2 h and 54 attempts in a later hour, all state 4 or FAILED; a 13-tab dashboard audit found the frozen header, the 93.8% tile and the stopped read-back[^evidence]

[^evidence]: Field evidence
