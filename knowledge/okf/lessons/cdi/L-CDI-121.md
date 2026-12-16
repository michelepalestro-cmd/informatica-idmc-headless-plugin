---
type: "IDMC Lesson"
title: "Every mapping task pays about 20 s of fixed time"
description: "Each task pays roughly 14 s of DTM startup plus about 5 s of cloud dispatch before it moves any data."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-121"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every mapping task pays about 20 s of fixed time

Each task pays roughly 14 s of DTM startup plus about 5 s of cloud dispatch before it moves any data. A linear taskflow's duration is therefore about tasks × 20 s. The fixes are fewer tasks (consolidation) or concurrency, not larger machines.

# Evidence

a 62-task linear lane took 21.6–24.5 min for about 53k rows; the uniform 20 s/task model matched the session timings[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-189](../cdi/L-CDI-189.md)
