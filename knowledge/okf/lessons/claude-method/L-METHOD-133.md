---
type: "IDMC Lesson"
title: "A request-path scan cached per worker made a dashboard spin forever after each deploy: persist expensive summaries in a snapshot table"
description: "A coverage page computed a per-partition FINAL scan of 51 partitions in the request (about 60 s cold) and cached it in a per-worker in-process cache for 5 minutes; after every deploy both workers were cold and the page…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-133"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-04"}]
stale_after: "2026-12-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A request-path scan cached per worker made a dashboard spin forever after each deploy: persist expensive summaries in a snapshot table

A coverage page computed a per-partition FINAL scan of 51 partitions in the request (about 60 s cold) and cached it in a per-worker in-process cache for 5 minutes; after every deploy both workers were cold and the page sat on 'Loading'. The 30 s worker timeout did not fire because a sync route runs in a threadpool, so there was no error to see. Fix: persist the result in a snapshot table (one row, JSON payload, computed_at) shared by all workers and restarts, serve it instantly, and refresh it in the background when it is older than a threshold. The same applies to any dashboard over IDMC outputs: precompute in the pipeline, never in the request.

# Evidence

60 s cold path; 0.01-0.05 s after the snapshot (2026-08-04)[^evidence]

[^evidence]: Field evidence
