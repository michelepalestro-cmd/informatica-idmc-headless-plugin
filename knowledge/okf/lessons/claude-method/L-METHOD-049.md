---
type: "IDMC Lesson"
title: "Every number from a query, every timing measured"
description: "Back every dashboard or runbook claim (\"answered in 4 s\", \"updates within about 30 s\") with a query or a measurement and its window."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-049"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every number from a query, every timing measured

Back every dashboard or runbook claim ("answered in 4 s", "updates within about 30 s") with a query or a measurement and its window. Hard-coded SQL unions and typed text boxes go stale and undermine every true claim: replace them with live queries or label them. Do not show percentiles on tiny samples (p50 only with at least about 5 timed calls, p95 with at least about 20; a p95 over 13 samples is just the slowest call), compute latency from the same calls you count, and never publish a coverage percentage that was estimated rather than counted (state proven verbs out of total routes and the untested share). Publish latencies only from a read-only collector, never typed in: compute each hop from timestamps the platform already records (source commit proxy -> CDC landing; event -> first successful CAI upsert in your decision log; event -> end of the first fully successful lane run that started after it; event -> first verification row) over a rolling window as n, average, fastest, last and last_at. Rules: success only (a call with ok=true; IDMC runs SUCCESS or WARNING; a lane only when every task succeeded); a sample belongs to the window in which it completed; drop samples overlapping a deploy and negative values; match an outcome to its event only within N minutes and count the event's own first check, so a later re-check is not reported as event latency; keep every hop independent, so one failing query marks only its hop unavailable; write the output atomically and refuse to publish when fewer than 3 hops were measured; hide hops with no samples instead of printing a placeholder; split lane statistics by pipeline mode; show batch schedules as cadence plus last run, never as a latency. Make collectors read-only by construction (a READ ONLY transaction with a statement_timeout; SELECT-only warehouse access with a maximum-bytes-billed cap and job labels), mark every assumed name or meaning with '# ASSUMPTION:' and its evidence, and check that each hop keys on names the callers actually log (hops keyed on process names nobody writes stay at 0 samples forever). Traps found in one audit of 37 published figures: averages over all calls including failures (809 ms at 51.8% success); a client that stores latency only for the final attempt; wall-clock time versus the IDMC task span; a 'real-time view' hop that is only a view over the CDC table; cadences copied from an old schedule; a re-check that overwrites its own first timestamp; a re-applied DDL file that silently drops a measure; and browser timings that depend on a cold CDN cache (17-26 s cold against 8-9 s warm): time pages cold and warm.

# Evidence

A tie-out of a 40-zone executive page found hard-coded rows and unmeasured timing claims; a 37-row inventory of user-visible figures found 15 inconsistencies, after which the success-only collector fed the pages every 5 min and an independent run matched it (CAI to SaaS avg 2.0 s; CDC row avg 26.0 s, n=295; event lane avg 106 s, n=21) (2026-09-30 to 2026-10-02)[^evidence]

[^evidence]: Field evidence
