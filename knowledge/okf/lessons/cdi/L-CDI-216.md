---
type: "IDMC Lesson"
title: "Parallel tasks appending to one BigQuery table hit the per-table update rate limit: use Streaming for shared ledgers"
description: "Eight mapping tasks started at once that each appended one audit row to the same BigQuery table through the V2 writer's default Bulk mode (one load job each) failed one task with '[ERROR] The [LOAD] job failed with the…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-216"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parallel tasks appending to one BigQuery table hit the per-table update rate limit: use Streaming for shared ledgers

Eight mapping tasks started at once that each appended one audit row to the same BigQuery table through the V2 writer's default Bulk mode (one load job each) failed one task with '[ERROR] The [LOAD] job failed with the following error: [Exceeded rate limits: too many table update operations for this table]' (BigQuery allows about 5 table metadata updates per 10 seconds). Set the shared append targets (audit rows, deleted-Id logs, run ledgers) to Streaming: oprRuntimeAttributes writeMode and runtimeAttributes 'Write Mode' = Streaming; the writer logs 'Sending streaming request [#1] with [n] rows' and the rows are queryable at once. Keep Bulk for targets that are truncated or later changed by DML ([L-CDI-154](../cdi/L-CDI-154.md), [L-CDI-158](../cdi/L-CDI-158.md)).

# Evidence

One of 8 parallel tasks FAILED on the rate limit with Bulk; after the switch 8/8 SUCCESS, and a Delete probe wrote its 2 log rows by streaming (2026-10-04)[^evidence]

[^evidence]: Field evidence
