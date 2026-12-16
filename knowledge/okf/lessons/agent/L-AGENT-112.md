---
type: "IDMC Lesson"
title: "JDBC V2 with big DTM blocks or batches needs a bigger DTM Java heap; the reader OOM leaves the session hung"
description: "With `JVMOption1` blank in `pmrdtm.cfg` the DTM's embedded JVM keeps a small default heap."
tags: ["agent", "error"]
x-idmc-id: "L-AGENT-112"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 with big DTM blocks or batches needs a bigger DTM Java heap; the reader OOM leaves the session hung

With `JVMOption1` blank in `pmrdtm.cfg` the DTM's embedded JVM keeps a small default heap. After raising the block size to 64 MB, the JDBC V2 reader thread died with `java.lang.OutOfMemoryError: GC overhead limit exceeded` 20 s into the run and the session then hung with 0 rows and no failure (stop it over the API); a writer with a 10,000-row batch failed `Java heap space` inside `IInputBuffer.getTimestamp`. `JVMOption1=-Xmx4096m` in the running DIS version's `pmrdtm.cfg` fixed both for the next DTM without a restart; set it cloud-side as well ([L-AGENT-056](../agent/L-AGENT-056.md), [L-AGENT-088](../agent/L-AGENT-088.md)) or a version roll drops it. Watch long runs for a flat row count, not only for a failed state.

# Evidence

Two OOM stacks in the session logs, then clean runs of the same tasks after the heap change (2026-11-01)[^evidence]

[^evidence]: Field evidence
