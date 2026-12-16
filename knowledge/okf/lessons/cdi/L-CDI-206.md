---
type: "IDMC Lesson"
title: "Measure record-to-golden latency per hop with CDC APPENDS() plus warehouse time travel at each publish, never the truncate-load stamp"
description: "A golden-record mapping that truncate-loads its target restamps one load time on every row, so that stamp cannot time a single record."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-206"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measure record-to-golden latency per hop with CDC APPENDS() plus warehouse time travel at each publish, never the truncate-load stamp

A golden-record mapping that truncate-loads its target restamps one load time on every row, so that stamp cannot time a single record. Measure instead: (1) list new source rows and their first `_CHANGE_TIMESTAMP` from the CDC replica's `APPENDS(TABLE <cdc_dataset>.<table>, <t0>, NULL)` history ([L-DBMI-029](../dbmi-cdc/L-DBMI-029.md); it also keeps rows later purged at the source), or take the source `created_at`; (2) list every successful publish of the golden table (task end) from your run ledger or the activity log (page at `rowLimit=1000` and flatten taskflow entries; a stand-alone task's sub-entry has an empty objectName); (3) for each publish query the golden table `FOR SYSTEM_TIME AS OF TIMESTAMP_ADD(<task end>, INTERVAL 2 SECOND)` for the new keys: the first snapshot that holds a key gives its latency. BigQuery traps: only one `FOR SYSTEM_TIME AS OF` value per table per query, so snapshots cannot be UNIONed (one small query per publish, run in parallel); `AT` is reserved and cannot be an alias; time travel reaches back about 7 days ([L-CDI-161](../cdi/L-CDI-161.md)). Decompose each sample into wait-to-start (run start minus event: it can be negative, because the mapping reads the source after its fixed start-up cost, so a row committed up to about 35 s after the start still made that run) and the mapping's runtime, and confirm the orchestrator is idle before timing. Report n, average, fastest, last and median over a rolling 24 h, success-only ([L-METHOD-049](../claude-method/L-METHOD-049.md)), and say whether a number is the orchestrator's wall time or the IDMC task span (they differed by about 74 s on a full lane). Measured on one 8-vCPU agent host (source row -> CDC copy -> one consolidated golden mapping with 11 targets; 60 s minimum gap between lane starts): created to golden average 76 s, median 67 s, p90 116 s, fastest 33 s (n=58); the golden mapping ran a median 65 s (about 8,900 rows) and was the bottleneck, and the median wait to start was 1.5 s; the 7 of 58 records that missed a run (the lane gap or another lane's lock) formed the whole 104-156 s tail. In the same window CDC to the warehouse averaged about 21 s and the real-time CAI decision about 0.1 s; lane wall times were about 96 s (7 tasks), 145-159 s (11 tasks) and 258-358 s (a 23-task full rebuild). Conclusions: seconds end to end through batch CDI lanes are not reachable (each lane takes 85-150 s), so CDC and CAI must carry the per-event story; optimize the dominant step on the path, not the trigger. Newer evidence: [L-METHOD-158](../claude-method/L-METHOD-158.md).

# Evidence

61 inserts over 24.6 h (58 new records, 3 merged into existing survivors) read against 42 golden-table publishes by time travel (about 1 GB billed for all snapshot queries); per-hop numbers from the activity log and the CDC change history; 0 records seen before their source event[^evidence]

[^evidence]: Field evidence
