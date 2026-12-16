---
type: "IDMC Lesson"
title: "A big sorted ClickHouse read for a sorted-input Aggregator: external sort alone still hits the memory cap; shrink merge blocks and shard by hash"
description: "A golden-record source that ORDER BYs 6-9M wide rows failed every time with 'Query memory limit exceeded ..."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-272"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A big sorted ClickHouse read for a sorted-input Aggregator: external sort alone still hits the memory cap; shrink merge blocks and shard by hash

A golden-record source that ORDER BYs 6-9M wide rows failed every time with 'Query memory limit exceeded ... While executing MergeSortingTransform' at a 10 GB per-query cap, although max_bytes_before_external_sort (2 GB) was set: the merge of the spilled runs keeps one block per run in memory. `max_block_size = 8192` plus `prefer_external_sort_block_bytes = 4194304` brought a 7.4M-row read to 8.5 GB peak (passes a 12 GB cap); the robust bound is a hash shard parameter on the mapping (`cityHash64(id) % N = k` in every CTE, k/N an in-out parameter) so each run sorts at most about 2-4M rows. Shard on the master id so a master and all its observations land in the same run.

# Evidence

8 group runs x 3 tries failed in MergeSortingTransform; the same 7.4M-row read passed at 8.5 GB with the smaller blocks; sharded runs followed (2026-11-01)[^evidence]

[^evidence]: Field evidence
