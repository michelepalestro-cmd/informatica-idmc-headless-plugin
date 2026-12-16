---
type: "IDMC Lesson"
title: "A hyphenated systemd slice name nests the agent under another slice and inherits its memory cap"
description: "systemd reads a hyphen in a slice name as hierarchy: `<name>-<suffix>.slice` is a child of `<name>.slice`."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-110"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A hyphenated systemd slice name nests the agent under another slice and inherits its memory cap

systemd reads a hyphen in a slice name as hierarchy: `<name>-<suffix>.slice` is a child of `<name>.slice`. A Secure Agent put in such a slice inherited the parent's MemoryMax=4G and CPUQuota=100%, while the child's own caps applied to a cgroup that was never created. Pressed against 4 GB, the agent's page cache was evicted again and again; its JVMs re-read their files from disk until the database host's persistent disk ran out of IOPS (load above 100, IO pressure 98%, CPU idle). Name agent slices without a hyphen (or deliberately nest them) and verify the caps on the real cgroup: `cat /sys/fs/cgroup/<slice>/memory.max io.max cpu.max`. An idle agent needs about 3-4 GB; give it headroom above that. Newer evidence: [L-AGENT-119](../agent/L-AGENT-119.md).

# Evidence

Agent on a shared database VM: load 125 with the agent's JVMs as the only significant disk readers; after moving it to a top-level slice with MemoryHigh 10G, io.max present and refaults flat, a full 100M-row DQ run kept load under 12[^evidence]

[^evidence]: Field evidence
