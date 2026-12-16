---
type: "IDMC Lesson"
title: "ClickHouse memory walls on a small shared host were baseline RSS, not query size: settle merges and purge jemalloc before each heavy mutation, never restart mid-loop"
description: "A per-partition ALTER UPDATE backfill kept failing with code 241 although each mutation was small."
tags: ["environment-ops", "perf"]
x-idmc-id: "L-ENV-109"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse memory walls on a small shared host were baseline RSS, not query size: settle merges and purge jemalloc before each heavy mutation, never restart mid-loop

A per-partition ALTER UPDATE backfill kept failing with code 241 although each mutation was small. Causes, in order: RSS stayed high after each big mutation (merges plus jemalloc retention) and the next one started on top; `memory_worker_correct_memory_tracker` makes the server tracker follow RSS, so `max_server_memory_usage` caps RSS directly; and a restart inflates RSS for 60-90 s of warm-up, so restarting mid-loop and immediately running the next partition made it worse. What worked: quiesce the host (stop the Secure Agent and other heavy writers), raise the server cap to about 0.8 of RAM, before each partition wait until merges drain and run `SYSTEM JEMALLOC PURGE` until resident memory is below a floor, skip partitions with nothing to fill (a cheap precheck), and set a per-query `max_memory_usage` on the build and the ALTER. A Secure Agent sharing the host (one Data Gateway process was about 1.16 GB) can push a query over the cap at random; retry when merges are idle.

# Evidence

Peak RSS held under the 6.2 GB cap on a 7.76 GB host for every partition after the change; earlier drivers that restarted per large partition kept failing (2026-08-20)[^evidence]

[^evidence]: Field evidence
