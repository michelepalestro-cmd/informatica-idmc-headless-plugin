---
type: "IDMC Lesson"
title: "Monitoring baseline for the cloud project that hosts agent VMs and the warehouse: uptime, real host metrics, a budget, replication freshness"
description: "Set this up before production pipelines run."
tags: ["environment-ops", "process"]
x-idmc-id: "L-ENV-074"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Monitoring baseline for the cloud project that hosts agent VMs and the warehouse: uptime, real host metrics, a budget, replication freshness

Set this up before production pipelines run. (1) Uptime: an alert per VM on the absence of the instance uptime metric for more than 5 minutes. (2) Host metrics: confirm they actually arrive. On three VMs with the Ops Agent installed only the agent's self-telemetry (`agent.googleapis.com/agent/*`) was flowing, while `disk/percent_used`, `memory/percent_used` and `cpu/utilization` were absent, so no disk-full alert was possible; a full disk is the recurring outage on agent hosts ([L-AGENT-004](../agent/L-AGENT-004.md)), so enable host-metrics collection, then add disk and memory alerts. (3) Cost: the Billing Budget API (`billingbudgets.googleapis.com`) was disabled by default; enable it and create a project-scoped budget (for example based on last period's amount, alerts at 50/90/100/120%) on an existing notification channel, and pair it with `maximum_bytes_billed` because on-demand BigQuery is otherwise uncapped ([L-ENV-041](../environment-ops/L-ENV-041.md)). (4) Replication feeds into the warehouse: alert on freshness (for a GCP Datastream feed `datastream.googleapis.com/stream/freshness` above 1,800 s, aligned with ALIGN_MAX over 10 minutes). Hold off on log-based warehouse job-failure alerts while pipeline builds are still being iterated, because every failed build would page ([L-ENV-077](../environment-ops/L-ENV-077.md)).

# Evidence

A budget and three alert policies created and verified; host metrics missing on three VMs that had the agent installed (cause not determined)[^evidence]

[^evidence]: Field evidence
