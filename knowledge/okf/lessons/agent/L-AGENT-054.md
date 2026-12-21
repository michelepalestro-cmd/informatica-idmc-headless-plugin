---
type: "IDMC Lesson"
title: "Agent JVMs can dominate a shared VM's load"
description: "On a VM shared with application and test workloads the agent's engine JVMs alone drove the load average to about 35, leaving no quiet window for deterministic test runs."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-054"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-13"}]
stale_after: "2026-11-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent JVMs can dominate a shared VM's load

On a VM shared with application and test workloads the agent's engine JVMs alone drove the load average to about 35, leaving no quiet window for deterministic test runs. Keep agent hosts separate from test and app hosts, or schedule heavy agent work away from measurement windows.

# Evidence

Load ~35 attributed to agent JVMs (2026-07-13)[^evidence]

[^evidence]: Field evidence
