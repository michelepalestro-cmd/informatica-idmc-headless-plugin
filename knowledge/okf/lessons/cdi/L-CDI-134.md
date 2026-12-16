---
type: "IDMC Lesson"
title: "Cap concurrency near the host's vCPU count and select only the agent services you need"
description: "On a small host shared by two agents, 4 concurrent task jobs was the working point, and more mostly added contention."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-134"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cap concurrency near the host's vCPU count and select only the agent services you need

On a small host shared by two agents, 4 concurrent task jobs was the working point, and more mostly added contention. The agents contended for CPU, not memory. Give each agent its own OS user and systemd unit with memory limits and CPU/IO weights, add swap for idle JVM pages, and enable only the services and connectors the lanes need. Turn heavy catalog metadata services on only for scans (3.7 GB freed after deselecting them).

# Evidence

selecting all services pulled 18 GB of packages in 8 minutes, load 189 on 4 vCPU, swap exhausted; concurrency 8 gained little over 4[^evidence]

[^evidence]: Field evidence
