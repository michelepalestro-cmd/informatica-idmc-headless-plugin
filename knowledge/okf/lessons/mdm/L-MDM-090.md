---
type: "IDMC Lesson"
title: "Insert a sizing step between pilot and fan-out: measure rows/s, jobs per run and sort memory on one scope, then extrapolate before scaling a mastering pipeline"
description: "A master went from a single-scope pilot of a few hundred thousand rows straight to close to a hundred million entities; throughput, the monthly job count and the warehouse sort-memory cap (L-CDI-272) were all discovered…"
tags: ["mdm", "process"]
x-idmc-id: "L-MDM-090"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Insert a sizing step between pilot and fan-out: measure rows/s, jobs per run and sort memory on one scope, then extrapolate before scaling a mastering pipeline

A master went from a single-scope pilot of a few hundred thousand rows straight to close to a hundred million entities; throughput, the monthly job count and the warehouse sort-memory cap ([L-CDI-272](../cdi/L-CDI-272.md)) were all discovered at go-live under deadline, and the team switched to plain SQL. Before fanning out: run one mid-size scope, record rows/s per stage from the warehouse log, jobs per scope (N tasks in a taskflow = N+1 jobs), and peak memory of the sorted reads; compute full-scale time, monthly jobs and memory headroom; fan out in scope groups only if all three fit, otherwise redesign first (incremental, sharding, fewer bigger runs).

# Evidence

Pilot of a few hundred thousand rows; full scale close to a hundred million entities; full IDMC pass estimated 8-25 h; job cap ~10,000/month; one scope re-run ~11 times (about 11x its entity count in rows written)[^evidence]

[^evidence]: Field evidence
