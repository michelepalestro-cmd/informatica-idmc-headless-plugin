---
type: "IDMC Lesson"
title: "`FlushPeriod` sets the latency floor: 60 s by default; 5 s cut about 85 s to about 25 s"
description: "The BigQuery writer's `FlushPeriod` defaults to 60 s."
tags: ["dbmi-cdc", "perf"]
x-idmc-id: "L-DBMI-018"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# `FlushPeriod` sets the latency floor: 60 s by default; 5 s cut about 85 s to about 25 s

The BigQuery writer's `FlushPeriod` defaults to 60 s. A task at the default measured about 85 s from source write to BigQuery; redeployed with `FlushPeriod=5` and `applyCycleIntervalSecs=10` it measured 24.9 s to the CDC table and 21.9 s to a view over it. Set `runtimeOptions.applyCycleIntervalSecs` and, in `runtimeOptions.customProperties`, `FlushPeriod` and `rat.cdcfile.cycle.interval.secs`.

# Evidence

end-to-end timer runs before and after the redeploy (2026-09-26)[^evidence]

[^evidence]: Field evidence
