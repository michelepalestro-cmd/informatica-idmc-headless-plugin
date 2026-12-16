---
type: "IDMC Lesson"
title: "Query Azure Log Analytics without the CLI extension: az rest against api.loganalytics.io, naming the real mount points"
description: "When `az monitor log-analytics query` is unavailable (extension not installed), get the workspace GUID (customerId) through ARM and run `az rest --method post --resource https://api.loganalytics.io --url https://api.log…"
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-126"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-15"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-15"}]
stale_after: "2027-01-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Query Azure Log Analytics without the CLI extension: az rest against api.loganalytics.io, naming the real mount points

When `az monitor log-analytics query` is unavailable (extension not installed), get the workspace GUID (customerId) through ARM and run `az rest --method post --resource https://api.loganalytics.io --url https://api.loganalytics.io/v1/workspaces/<guid>/query --body @q.json` with `{"query":"Perf | where CounterName=='% Free Space' | where InstanceName in ('/','/data') | summarize arg_max(TimeGenerated, CounterValue) by InstanceName"}`. Name the mount points explicitly, because an unfiltered disk query is flooded by snap and overlay mounts. Use it to re-check an agent host's data disk before trusting an old 'disk nearly full' note (a remembered 97% was really 77%).

# Evidence

2026-09-15: agent-host monitoring data flowing; free space per mount returned; unfiltered output dominated by snap/overlayfs mounts[^evidence]

[^evidence]: Field evidence
