---
type: "IDMC Lesson"
title: "Full pushdown writes a mapping's targets one after another: on small data a multi-target mapping gets slower, not faster"
description: "In full SQL ELT the agent writes a mapping's targets serially, each as two pre-SQL statements, the INSERT and a post-SQL statement, at about 5.4 s per target even when the warehouse INSERT itself takes 0-1 s, after an o…"
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-203"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Full pushdown writes a mapping's targets one after another: on small data a multi-target mapping gets slower, not faster

In full SQL ELT the agent writes a mapping's targets serially, each as two pre-SQL statements, the INSERT and a post-SQL statement, at about 5.4 s per target even when the warehouse INSERT itself takes 0-1 s, after an optimization step of about 3 s; agent mode writes all targets of the mapping in parallel. A 5-target BigQuery-to-BigQuery mapping took a median 43 s with pushdown (n=6, 38-49 s) against 27-29 s in agent mode (n=30-32). Rule of thumb: pushdown costs about 3 s + 5.4 s x targets on top of the ~20 s fixed task cost ([L-CDI-121](../cdi/L-CDI-121.md)), so a 1-target mapping at 12 s cannot gain much and an 11-target golden-record mapping gets slower. Pushdown does not change the job count (each run is still one job), but it is metered per million rows processed instead of per compute hour ([L-IPU-003](../ipu-licensing/L-IPU-003.md)), so it can still pay for cost at high volume. Keep pushdown on a mapping only if a parity run matches exactly (two-way EXCEPT DISTINCT = 0 on every target) and the median of at least 3 timed runs is at least 20% or 10 s faster; otherwise revert. At thousands to tens of thousands of rows per run the bigger lever was removing jobs from the critical path, for example reading the CDC copies already in the warehouse instead of re-reading the source database in every lane. Where pushdown should pay (large volumes, few targets) was not measured here.

# Evidence

Session-log timestamps of the pushdown run: the 5 targets finished about 6.4, 11.1, 16.2, 21.9 and 27.2 s after the optimization step; medians from 24 h of activity-log rows for both tasks; the pilot was closed as 'measured slower'[^evidence]

[^evidence]: Field evidence
