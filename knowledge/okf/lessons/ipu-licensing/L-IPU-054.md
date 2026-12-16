---
type: "IDMC Lesson"
title: "A pipeline speed switch under a job cap: economy by default, a timed fast mode, one source of truth, mirrored knobs, synthetic load decoupled"
description: "An org capped at a fixed number of jobs per month cannot run its pipeline, or a synthetic-load generator (simulated activity that feeds it), at full cadence all month: one two-hour fast window was about 280 jobs."
tags: ["ipu-licensing", "pattern"]
x-idmc-id: "L-IPU-054"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A pipeline speed switch under a job cap: economy by default, a timed fast mode, one source of truth, mirrored knobs, synthetic load decoupled

An org capped at a fixed number of jobs per month cannot run its pipeline, or a synthetic-load generator (simulated activity that feeds it), at full cadence all month: one two-hour fast window was about 280 jobs. Put one mode switch on the orchestrator that starts IDMC jobs (`GET/POST /mode?mode=<id>&hours=<n>`), persisted to a state file, with the hard job-cap breaker winning in every mode; a small mode service mirrors it every 30 s into a file and an internal endpoint that every non-IDMC knob reads (feeds, BI refresh loops), so every switch path moves every knob, and an unknown or unreadable mode is economy. Example values: economy as the default (event-lane gap 60 s, full rebuild once a day, periodic feed every 6 h); fast (gap 0, full rebuild hourly, feed every 15 min), timed 1-8 h with fixed durations only and reverting by itself (3 h worked); CDC and CAI paths are the same in every mode. In fast mode also start lanes for sources that have no change trigger, and retry a critical-path task once on failure ([L-CDI-205](../cdi/L-CDI-205.md)). Make waits interruptible (re-read the mode every 30 s) so a switch acts within 30-40 s, and let the UI ignore read-backs for about 12 s after a switch (a stale cached read swallowed a second click). Keep any synthetic-load generator off the switch, on its own economy cadence (one action every few hours, with one explicit manual trigger and never on page open): when it followed fast mode it created SaaS records faster than a small target's storage allowed, and simulated records are indistinguishable from real use in BI. A 'request' endpoint that only queues still honours the minimum gap; a force endpoint starts the run directly, keeping only the budget, drain and run-lock guards, and does not reset the gap timer. Label the modes plainly, state the trade-off, and quote the real number: even at gap 0 each change waits for the lane that carries it (85-148 s), so a record reaches the golden table in about 1.5-2 min and a dashboard only after its own refresh; sub-minute freshness everywhere needs CDC or CAI. Treat fast as an optional, explicit action, never a preparation step, and never lengthen the economy gap silently to save jobs when a live moment depends on it.

# Evidence

Economy interval 2-4 h, the manual trigger primed an action in 0 s and the new record landed about 40 s later (2026-09-30); the switch in production on two consoles for a week: the generator acted about 40 s after a switch, fast reverted by itself, the double-click race was reproduced and fixed, lanes ran 85-148 s in fast mode, and the generator was decoupled after the storage problem (2026-09-30 to 2026-10-01)[^evidence]

[^evidence]: Field evidence
