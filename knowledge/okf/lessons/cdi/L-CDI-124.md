---
type: "IDMC Lesson"
title: "DAG staging at concurrency 4 cut a 62-task lane from about 21 to about 5.5 min"
description: "A 62-task lane had 15 stages: 20.7 min sequential, 5.3 min at concurrency 4, and 5.0 min at concurrency 8."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-124"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DAG staging at concurrency 4 cut a 62-task lane from about 21 to about 5.5 min

A 62-task lane had 15 stages: 20.7 min sequential, 5.3 min at concurrency 4, and 5.0 min at concurrency 8. The floor was an 11-task sequential SaaS chain, so shorten that chain before adding concurrency. A 16-task lane went from about 5.5 to 2.2 min, and a 19-task lane from about 7.4 to 2.3 min (estimates). Lanes that write the same targets must stay mutually exclusive.

# Evidence

a model at 20 s/task and a replay with measured durations (22m25s sequential vs 5m41s at concurrency 4)[^evidence]

[^evidence]: Field evidence
