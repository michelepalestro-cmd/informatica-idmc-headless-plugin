---
type: "IDMC Lesson"
title: "A 17-service agent needs about 11-12 GB and hits a 12 GB cgroup high mark"
description: "With 17 services selected (CDI, CDC, catalog metadata, Process Server, B2B, CIH, file, streaming, DAM ...), one agent's systemd unit held about 11.2 GB, and `memory.events high` climbed steadily under a 12 GB `MemoryHig…"
tags: ["agent", "fact"]
x-idmc-id: "L-AGENT-093"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 17-service agent needs about 11-12 GB and hits a 12 GB cgroup high mark

With 17 services selected (CDI, CDC, catalog metadata, Process Server, B2B, CIH, file, streaming, DAM ...), one agent's systemd unit held about 11.2 GB, and `memory.events high` climbed steadily under a 12 GB `MemoryHigh`, which throttles job JVMs. Raise the unit's MemoryHigh/MemoryMax (for example to 14 GB/16 GB) only when the host still has at least 9 GB available, and re-check swap afterwards.

# Evidence

memory.current 11,324 MB and rising high events at MemoryHigh 12 GB (2026-09-30)[^evidence]

[^evidence]: Field evidence
