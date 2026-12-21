---
type: "IDMC Lesson"
title: "Two agents on one 4-vCPU host contend for CPU, not memory"
description: "With two agents, catalog Metadata services and app containers on 4 vCPU, pipelines slowed from CPU contention while memory was not throttled (`memory.events high=0`)."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-018"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two agents on one 4-vCPU host contend for CPU, not memory

With two agents, catalog Metadata services and app containers on 4 vCPU, pipelines slowed from CPU contention while memory was not throttled (`memory.events high=0`). Lower the idle agent's `CPUWeight`/`IOWeight`, give the working agent `MemoryHigh`/`MemoryMax` headroom, add swap for idle JVM pages, and deselect the Metadata services when scans are done (that freed about 3.7 GB RAM and cut CPU PSI from about 16-19% to about 10%). A 16-task lane went from 7.7 min to 3.5 min after the tuning.

# Evidence

Lane 7.7 min -> 3.5 min; PSI 16-19% -> ~10% (2026-09-29)[^evidence]

[^evidence]: Field evidence
