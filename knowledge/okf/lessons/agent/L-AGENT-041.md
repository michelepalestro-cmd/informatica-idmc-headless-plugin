---
type: "IDMC Lesson"
title: "Never select every service on a small or shared agent host"
description: "Selecting all ~17 services and 26 connectors made a new agent download about 18 GB in about 8 minutes, pushed the load average to about 189 on 4 vCPU, filled swap and made an app container go unhealthy."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-041"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never select every service on a small or shared agent host

Selecting all ~17 services and 26 connectors made a new agent download about 18 GB in about 8 minutes, pushed the load average to about 189 on 4 vCPU, filled swap and made an app container go unhealthy. Enable only what the scope needs (for example Platform, Data Integration, Mass Ingestion-Databases, Data Quality plus the needed connectors), keep the catalog Metadata services and the Process Server off unless needed, and check free disk before any selection change. Deselecting a service does not make its downloaded packages safe to remove: never prune or move `downloads/` to win back space (services run from it, [L-AGENT-094](../agent/L-AGENT-094.md)); size the disk for the full download instead.

# Evidence

Load 189, swap 8/8 GB, 18 GB pulled; after the trim load 3.9 and all containers up (2026-09-28); a hold-folder prune of downloads/ broke 14 of 20 services (2026-09-30)[^evidence]

[^evidence]: Field evidence
