---
type: "IDMC Lesson"
title: "A DTM heap OOM shows up as 'Unexpected error refreshing access token' on the other BigQuery reader partitions"
description: "When a DTM runs out of heap, the first error is `PLUGIN_1762 [ERROR] java.lang.OutOfMemoryError: Java heap space` in one reader thread (stack in `CCIRuntimeDataClientImpl.readData`)."
tags: ["cdi", "error", "BIGQUERYV2_10000", "PLUGIN_1762", "TE_7212", "TT_11098", "WRT_8044"]
x-idmc-id: "L-CDI-210"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A DTM heap OOM shows up as 'Unexpected error refreshing access token' on the other BigQuery reader partitions

When a DTM runs out of heap, the first error is `PLUGIN_1762 [ERROR] java.lang.OutOfMemoryError: Java heap space` in one reader thread (stack in `CCIRuntimeDataClientImpl.readData`). Seconds later the other BigQuery V2 reader partitions fail with `BIGQUERYV2_10000 ... [5001 - Unexpected error refreshing access token]` and the targets log `WRT_8044 No data loaded for this target`. The token errors are a cascade of the dying JVM, not a credential problem: read the first `[ERROR]` in the session log. Generated multi-transformation mappings with many Joiners, Sorters and Aggregators are the usual victims: an unsorted Joiner runs as `TT_11098 The Joiner transformation [...] is configured with the join algorithm: Nested-Loop` and caches its master side, a Sorter reserved about 150 MB per partition, and Aggregators grow their caches at start (`TE_7212 Increasing [Data Cache] size`). Such a mapping can pass alone and fail beside other lanes, because the heap is per DTM and several DTMs run at once ([L-AGENT-099](../agent/L-AGENT-099.md)). Fix in this order: take the mapping out of the live taskflows (restore the tasks it replaced), raise the DTM heap cloud-side ([L-AGENT-056](../agent/L-AGENT-056.md)), then split the mapping or give its Joiners sorted input before putting it back.

# Evidence

A 17-transformation data-quality mapping failed 3 of 3 live runs with this sequence (PLUGIN_1762 OOM first, then BIGQUERYV2_10000 5001 token errors on four reader partitions, WRT_8044) after passing a solo run; with a 2 GB DTM heap it ran solo OK (859 rows, parity 0/0)[^evidence]

[^evidence]: Field evidence
