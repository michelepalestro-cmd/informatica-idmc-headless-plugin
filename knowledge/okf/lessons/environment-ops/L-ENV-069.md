---
type: "IDMC Lesson"
title: "Resize or reboot a VM that hosts Secure Agents: one reboot, then a fixed post-boot checklist"
description: "Resizing is spend: get the approval first (L-METHOD-065)."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-069"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Resize or reboot a VM that hosts Secure Agents: one reboot, then a fixed post-boot checklist

Resizing is spend: get the approval first ([L-METHOD-065](../claude-method/L-METHOD-065.md)). Before it, tell every session and job that uses the host (BI publish chains, lane controllers), drain the lane controller and wait for their holds. On Azure, when the target size is listed by `vm list-vm-resize-options` on the current cluster, `az vm resize -g <resource-group> -n <vm-name> --size <new-size>` (from git-bash `python -m azure.cli vm resize ...`, [L-ENV-016](../environment-ops/L-ENV-016.md)) is one reboot with no deallocation, about 10 min; a static public IP and the OS and data disks are kept, a CanNotDelete lock does not block it, and the rollback is the same command with the old size. After boot check, in order: the host (nproc, memory, swap, load); the units (docker, each agent unit, cron) and the agent processes themselves, because a `Type=forking` + `RemainAfterExit=yes` unit reads `active (exited)` even when agentcore is dead (`pgrep -u <agentuser>`, [L-AGENT-007](../agent/L-AGENT-007.md)) and a second agent unit ordered `After=` the first stays inactive for about 2 min; stale app `.pid` files that kill agentcore about 40 s after start ([L-AGENT-095](../agent/L-AGENT-095.md)); an unscoped orphan reaper ([L-AGENT-013](../agent/L-AGENT-013.md)); containers that are not Up or are unhealthy: a compose service with a dynamic address can take another service's static `ipv4_address`, which then exits 255 'Address already in use', so give every service on that network a fixed address or an `ip_range` that excludes the static ones; the lane controller's health; the Process Server (`https://localhost:7443/process-engine/status` = 200 and its ports listening, including the embedded Postgres port); per agent `GET /api/v2/agent/<agentId>` (`active`, `readyToRun`) and `GET /api/v2/agent/details/<agentId>` (engines not RUNNING); each CDC task's `GET /dbmi/api/v1/task/<taskId>/job`: deployed jobs pass through `awaiting_auto_restart` and return to running by themselves about 20 min after boot, so do not redeploy them ([L-DBMI-028](../dbmi-cdc/L-DBMI-028.md)); and the replication-slot lag. /tmp is cleared at boot ([L-CDGC-150](../cdgc/L-CDGC-150.md)). Disk on such hosts: a stopped agent installation still takes about 46 GB; reclaim Docker build cache (`builder prune --filter until=24h`), journals and package caches first, and never prune Docker volumes, the agent's `downloads/` ([L-AGENT-094](../agent/L-AGENT-094.md)) or a live agent's directory. From 4 to 8 vCPU with the same 32 GiB, a 17-service agent plus a second agent went from load 12-31 with swap 100% to load 11 at the same work, and per-task runtimes fell (a database-ingest mapping from a 123 s to a 41 s median), but a mapping consolidation and a writer poll-interval fix landed the same day, so the gain cannot be credited to the resize alone ([L-CDI-119](../cdi/L-CDI-119.md)). Newer evidence: [L-ENV-122](../environment-ops/L-ENV-122.md).

# Evidence

One resize of a host running two agents, CDC and about 35 containers (4 to 8 vCPU, about 10 min, one reboot): the post-boot script surfaced three traps (an agent killed by a stale pid file, an unscoped reaper, a Docker address collision), all fixed the same morning; both CDC jobs back to running about 20 min after boot; 6.3 GB freed safely[^evidence]

[^evidence]: Field evidence
