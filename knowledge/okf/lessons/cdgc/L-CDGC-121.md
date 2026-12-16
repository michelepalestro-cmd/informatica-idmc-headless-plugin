---
type: "IDMC Lesson"
title: "Every run returning 406 with zero profiled columns means a stuck scan holds the source lock (root cause)"
description: "A stuck job does return 406, but it did not explain why every source failed identically; the native-library crash of the profiling engine did."
tags: ["cdgc", "gotcha", "406"]
x-idmc-id: "L-CDGC-121"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-28"}]
stale_after: "2026-10-26"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-044.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every run returning 406 with zero profiled columns means a stuck scan holds the source lock (root cause)

A stuck job does return 406, but it did not explain why every source failed identically; the native-library crash of the profiling engine did. Was believed 2026-06-28; overturned by [L-CDGC-044](../cdgc/L-CDGC-044.md) (Only Data Profiling launches the native DTM: profiling-only failures point at the agent).

# Evidence

Was believed 2026-06-28; overturned 2026-06-28 by L-CDGC-044[^evidence]

[^evidence]: Field evidence
