---
type: "IDMC Lesson"
title: "Guard a Secure Agent on a shared database host with a watchdog that kills its cgroup on load or IO thresholds"
description: "A Secure Agent placed on the production database VM drove load into the same overload class as an earlier incident during its first full DQ run, and a graceful `systemctl stop` hung in 'deactivating' while load kept cli…"
tags: ["agent", "pattern"]
x-idmc-id: "L-AGENT-119"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Guard a Secure Agent on a shared database host with a watchdog that kills its cgroup on load or IO thresholds

A Secure Agent placed on the production database VM drove load into the same overload class as an earlier incident during its first full DQ run, and a graceful `systemctl stop` hung in 'deactivating' while load kept climbing. Killing the agent's control group outright was safe: agent state lives on disk and IDMC only marks the running job failed. Ship a guard unit with the agent that SIGKILLs and disables it when 60-second IO pressure or load crosses a threshold, run the agent under hard caps (memory, CPU, IO bandwidth), and after any restart watch it idle for about 10 minutes before giving it work. The root cause here was a hyphenated slice that inherited a 4 GB parent cap ([L-AGENT-110](../agent/L-AGENT-110.md)). Refines [L-AGENT-110](../agent/L-AGENT-110.md).

# Evidence

Load 79.6 -> 125 during the run; stop stuck 'deactivating'; guard thresholds io avg60 > 40% or load > 30; caps 8 GB / 2 CPU / 40 MB/s at first; after the slice fix a full 100M-row run kept load low (monitor sample load 2.9, io60 0.03)[^evidence]

[^evidence]: Field evidence
