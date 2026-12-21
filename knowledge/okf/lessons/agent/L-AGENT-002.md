---
type: "IDMC Lesson"
title: "Install and register a Linux Secure Agent in the right order"
description: "1) Create a non-root OS user (the installer refuses root)."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-002"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Install and register a Linux Secure Agent in the right order

1) Create a non-root OS user (the installer refuses root). 2) As that user, download `downloadUrl`, verify the published SHA-256, `chmod +x` and run `./agent64_install_ng_ext.<build>.bin -i silent`. 3) `cd <agent_home>/apps/agentcore` and start the daemon first: `./infaagent startup` (under nohup or its systemd unit). 4) Register: `./consoleAgentManager.sh configureToken <user> '<installToken>'` answers 'Login succeeded' (`configureTokenWithRuntime` also exists). Registering before the start fails with 'Cannot connect to the Agent'. 5) `./consoleAgentManager.sh getstatus` must say READY and `isConfigured` true. 6) Check the cloud side: `GET /api/v2/agent` shows the agent `active: true` in the expected org, and the agent created its own runtime environment. Then read `agentEngines[]`. An idle agent uses about 1 GB RAM.

# Evidence

Checksum-verified installs registered READY on three orgs (2026-07-01, 2026-07-25/26, 2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-078](../agent/L-AGENT-078.md)
