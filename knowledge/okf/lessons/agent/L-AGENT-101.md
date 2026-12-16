---
type: "IDMC Lesson"
title: "An OOM kill of one agent JVM stops the whole infaagent systemd unit as 'failed': it does not restart itself"
description: "On a Linux Secure Agent run as a systemd service, the kernel OOM killer took one java process; systemd then stopped every agent service (orderly shutdown in agentcore.log, which reads like a manual stop) and left infaag…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An OOM kill of one agent JVM stops the whole infaagent systemd unit as 'failed': it does not restart itself

On a Linux Secure Agent run as a systemd service, the kernel OOM killer took one java process; systemd then stopped every agent service (orderly shutdown in agentcore.log, which reads like a manual stop) and left infaagent.service in 'failed' (result oom-kill). IDMC shows the agent active=false and every engine STOPPED. Check `journalctl -u infaagent` for 'oom-kill' before suspecting a person or the IDMC login. Recover with `systemctl reset-failed infaagent && systemctl start infaagent` (about 9 minutes until every engine is RUNNING), then resume any failed CDC jobs. Adding engines (for example the CAI process engine, about 1.8 GB resident) raises memory use; size the host or set Restart=on-failure.

# Evidence

journalctl 'Failed with result oom-kill'; restart brought 10/10 engines RUNNING (2026-10-19)[^evidence]

[^evidence]: Field evidence
