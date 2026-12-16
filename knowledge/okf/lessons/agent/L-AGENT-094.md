---
type: "IDMC Lesson"
title: "Never clear, prune or move the agent's downloads folder: installed services run from it"
description: "`<agent_home>/downloads/package-<name>.<n>/` looks like a pile of old installer packages, but it is not a re-fetchable cache: services under `apps/` load jars and run scripts from inside those package folders (agent log…"
tags: ["agent", "overturned"]
x-idmc-id: "L-AGENT-094"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never clear, prune or move the agent's downloads folder: installed services run from it

`<agent_home>/downloads/package-<name>.<n>/` looks like a pile of old installer packages, but it is not a re-fetchable cache: services under `apps/` load jars and run scripts from inside those package folders (agent logs show 'Actual JAR location: .../downloads/package-<x>.<n>/package/lib/...', and scripts such as `status.sh` resolve there), and an older version number can be the one a running service's current appspec pins. Deleting 'all but the newest version per package' put 14 of 20 services into ERROR ('./status.sh: not found', 'No such file or directory'); clearing the folder entirely, or moving 'unreferenced' packages into a hold folder, does the same. Recovery: restart the agent service; agentcore re-checks every appspec, logs 'package is not available', re-downloads the pinned packages and redeploys them (about 10 min to all RUNNING), after which disk usage is back where it was, so nothing is gained. Size the agent volume for package growth up front (about 20 GB after many enablements, [L-AGENT-041](../agent/L-AGENT-041.md), [L-AGENT-052](../agent/L-AGENT-052.md)) and free disk elsewhere (agent and session logs, the systemd journal, Docker build cache, other volumes). This overturns [L-AGENT-055](../agent/L-AGENT-055.md).

# Evidence

Keep-newest prune: 14 of 20 services went to ERROR; one agent restart recovered them in about 10 min; net space saved 0 because every pruned version was still referenced (2026-09-30)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-055](../agent/L-AGENT-055.md)
