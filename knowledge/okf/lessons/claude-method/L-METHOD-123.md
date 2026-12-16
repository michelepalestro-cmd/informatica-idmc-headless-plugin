---
type: "IDMC Lesson"
title: "To prove a process is NOT in a data path, measure bytes on its existing sockets and run a reversible stop test, not a new-connection sampler"
description: "A sampler that flags only new outbound connections misses traffic on long-lived tunnels and keep-alive connections."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-123"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# To prove a process is NOT in a data path, measure bytes on its existing sockets and run a reversible stop test, not a new-connection sampler

A sampler that flags only new outbound connections misses traffic on long-lived tunnels and keep-alive connections. Sampling every 2 s for 6 minutes around one CLAIRE data query, no local process opened a new connection to the warehouse, which led to the conclusion that the query ran entirely in the vendor cloud and the local agent could be retired; stopping the agent then broke the feature, because the Data Gateway sends queries over tunnels it keeps open ([L-AGENT-051](../agent/L-AGENT-051.md)). To prove absence, compare per-socket byte counters (`ss -tinp`, bytes_sent and bytes_received for the process's sockets) or `/proc/<pid>/io` read and write deltas, plus the process's own log lines, before and during one triggered request; then do the reversible stop test with the restart command ready. A negative from a new-connection sampler is not evidence.

# Evidence

A new-socket sampler gave a false 'not in the path' verdict; the stop test failed the feature within 4 minutes and the restart restored it[^evidence]

[^evidence]: Field evidence
