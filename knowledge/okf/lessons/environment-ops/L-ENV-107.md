---
type: "IDMC Lesson"
title: "ReplacingMergeTree only dedups on background merges: a re-ingest doubled a partition and every reader without FINAL served each row twice"
description: "A ReplacingMergeTree entity table that was re-ingested for one partition held exactly 2x the true rows until merges ran; the application, its counts, its type-ahead and an ML training corpus all read without FINAL and s…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-107"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ReplacingMergeTree only dedups on background merges: a re-ingest doubled a partition and every reader without FINAL served each row twice

A ReplacingMergeTree entity table that was re-ingested for one partition held exactly 2x the true rows until merges ran; the application, its counts, its type-ahead and an ML training corpus all read without FINAL and so served or trained on every record twice. Later the gold table held about 140k extra row versions and another table about 7.5 %. Readers (including IDMC source queries and profile SQL overrides) must use FINAL, and pinning one partition with `SETTINGS do_not_merge_across_partitions_select_final = 1` keeps FINAL cheap (a city browse 49 ms / 4.8 MiB); 'cheap dedup' alternatives such as many `uniqExactIf` or `LIMIT 1 BY` over the whole partition cost 7-16 s and about 1 GB. Benchmark a fix against the correct alternatives, not against the buggy no-dedup query. `OPTIMIZE ... FINAL` per partition, outside writer runs, removes the versions without changing values.

# Evidence

Partition held exactly 2x its true rows (a few million); gold about 140k extra versions (2026-08-04, 2026-10-29)[^evidence]

[^evidence]: Field evidence
