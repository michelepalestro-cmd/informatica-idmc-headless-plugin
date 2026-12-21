---
type: "IDMC Lesson"
title: "A systemd unit for the Secure Agent that survives reboots"
description: "`infaagent` forks and resolves paths relative to its own directory, so a naive unit fails silently ('cannot open ./agent_start.sh', `systemctl is-active` inactive while the agent runs)."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-009"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A systemd unit for the Secure Agent that survives reboots

`infaagent` forks and resolves paths relative to its own directory, so a naive unit fails silently ('cannot open ./agent_start.sh', `systemctl is-active` inactive while the agent runs). Working unit: `Type=forking`, `RemainAfterExit=yes`, `User=<agentuser>`, `WorkingDirectory=<agent_home>/apps/agentcore`, `ExecStart=<agent_home>/apps/agentcore/infaagent startup`, `ExecStop=<agent_home>/apps/agentcore/infaagent shutdown`, `KillMode=control-group`, `TimeoutStopSec=300`. Leave out `Restart=`: `agent_start.sh` already respawns agentcore, and a second supervisor fights the singleton lock. Stop any manual instance, confirm one JVM, `systemctl restart`, and confirm READY.

# Evidence

systemctl restart -> active -> READY (2026-07-26); second-agent unit active in its own cgroup (2026-09-28)[^evidence]

[^evidence]: Field evidence
