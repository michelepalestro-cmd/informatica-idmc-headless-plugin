---
type: "IDMC Lesson"
title: "A wide 'one table for everything' target used about 11x the bytes per row of the legacy estate: project the disk before loading billions of rows"
description: "The migration target (one wide table with JSON payload columns per record) used about 626 bytes per row against about 54 for the legacy estate, so the rows still to load projected to more than the free disk."
tags: ["migration", "perf"]
x-idmc-id: "L-MIG-092"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A wide 'one table for everything' target used about 11x the bytes per row of the legacy estate: project the disk before loading billions of rows

The migration target (one wide table with JSON payload columns per record) used about 626 bytes per row against about 54 for the legacy estate, so the rows still to load projected to more than the free disk. Measure bytes per row from the first loaded batches (`system.parts` bytes on disk / rows) per record kind, project the full load including rerun duplicates and masked rows, and resize or redesign before the lanes run for days. At the observed throughput (about 12M rows/hour) the remaining billions of rows would also have taken more than a week of failure-free running.

# Evidence

About 626 B/row in the target vs about 50 B/row legacy, measured from system.parts; projected need above the free disk (2026-11-01)[^evidence]

[^evidence]: Field evidence
