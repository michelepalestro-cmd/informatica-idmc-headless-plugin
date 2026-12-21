---
type: "IDMC Lesson"
title: "After a failover to a 2-vCPU Secure Agent, a CPU-bound data-quality mapping ran 2-2.5x slower than on the Hosted Agent, while a full-reprocess golden-record mapping kept its time"
description: "The same mappings, timed from the activity log."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-118"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After a failover to a 2-vCPU Secure Agent, a CPU-bound data-quality mapping ran 2-2.5x slower than on the Hosted Agent, while a full-reprocess golden-record mapping kept its time

The same mappings, timed from the activity log. A data-quality completeness mapping took 62 s on a 2-vCPU Linux Secure Agent running 4 mapping tasks at once, against a 26 s p50 on the Hosted Agent; it also started late because other jobs held the slots. A golden-record mapping that re-reads and rewrites every record (about 1,000 entities, about 10,000 rows) took 118 s on both runtimes (p50 about 116 s over 7 days): its time goes into reading and writing the full set, not agent CPU. Size a fallback Secure Agent for the CPU-bound share of the workload at the concurrency you run, and start the latency-critical task first in the chain. For full-reprocess mappings the lever is an incremental design, not a bigger runtime. Newer evidence: [L-MDM-085](../mdm/L-MDM-085.md).

# Evidence

per-task durations from the activity log, the 7-day p50 on the Hosted Agent against runs on the Secure Agent during an outage; agent load 1.6-2.9 on 2 vCPU during runs (2026-11-03)[^evidence]

[^evidence]: Field evidence
