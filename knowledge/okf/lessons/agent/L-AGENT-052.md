---
type: "IDMC Lesson"
title: "Size the host before enabling services; an over-subscribed agent OOM-kills its neighbours"
description: "Enabling every service put 23 engines on a 7.8 GiB / 4 vCPU host whose `-Xmx` values summed to about 9.2 GB: 27 OOM-kill events (co-located databases were killed), load 54 on 4 cores, engines flapping RUNNING/STOPPED, `…"
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-052"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-12"}]
stale_after: "2027-01-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Size the host before enabling services; an over-subscribed agent OOM-kills its neighbours

Enabling every service put 23 engines on a 7.8 GiB / 4 vCPU host whose `-Xmx` values summed to about 9.2 GB: 27 OOM-kill events (co-located databases were killed), load 54 on 4 cores, engines flapping RUNNING/STOPPED, `<agent_home>` at 25 GB (19 GB of `downloads/`), root disk 79% -> 95%. Rotating connection-test errors on an undersized host are OOM churn, not configuration. Rules: sum the `-Xmx` of what you enable first; budget at least 16 GB RAM once Data Integration is on (inferred from heaps, not vendor guidance); keep about 20 GB free disk; add swap; cap the agent with a systemd slice (one 4 vCPU / 31 GiB host was given about 12 GiB and 2.5 CPUs); never co-locate a full engine set with production databases on a small host.

# Evidence

27 OOM kills, load 54 (2026-07-26); OOM-driven rotating errors on another host (2026-09-12)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-084](../agent/L-AGENT-084.md)
