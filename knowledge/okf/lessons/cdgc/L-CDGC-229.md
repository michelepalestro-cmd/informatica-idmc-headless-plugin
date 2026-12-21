---
type: "IDMC Lesson"
title: "Design mappings for a clean lineage path: each system once, data quality inside the mapping, no second read of the system of record downstream"
description: "An automated left-to-right check (source system first, BI asset last) failed a two-mapping design in three ways."
tags: ["cdgc", "pattern"]
x-idmc-id: "L-CDGC-229"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Design mappings for a clean lineage path: each system once, data quality inside the mapping, no second read of the system of record downstream

An automated left-to-right check (source system first, BI asset last) failed a two-mapping design in three ways. A rules mapping that joined the source system's record again (to stamp the file version) drew an edge that skipped the storage stage. A middle table read by a second mapping drew an edge back into the pipeline. A parse mapping without rules showed no data quality step on the path. Rebuilt as one mapping per pipeline (storage read, CLAIRE parse, 3 rule specifications, status, one target table), both lineages passed. Carry metadata from the storage side (file name, modified time, checksum) instead of reading the system of record again. Retire the old mappings and tasks from the IICS source scope, then rescan, or their nodes stay on the graph ([L-CDGC-197](../cdgc/L-CDGC-197.md)). The catalog draws neither CAI processes nor the copy into storage, so add that first hop as a curated edge.

# Evidence

Order check before: 3 FAIL reasons per pipeline (skip, backwards, no rules); after the one-mapping rebuild and rescans: PASS for both pipelines (2026-10-26)[^evidence]

[^evidence]: Field evidence
