---
type: "IDMC Lesson"
title: "Without systemd, an @reboot crontab entry keeps the agent alive across reboots"
description: "An agent with neither a systemd unit nor an @reboot entry stays down after a host reboot and every schedule silently stops, with no alert."
tags: ["agent", "workaround"]
x-idmc-id: "L-AGENT-010"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Without systemd, an @reboot crontab entry keeps the agent alive across reboots

An agent with neither a systemd unit nor an @reboot entry stays down after a host reboot and every schedule silently stops, with no alert. A user crontab line `@reboot sleep 30 && <agent_home>/apps/agentcore/infaagent startup` (older installs: `infaagent.sh startup`) is a zero-cost, reversible self-heal; verify with `crontab -l`. Keep a break-glass ladder: restart, reboot, re-register, reinstall, each checked from both sides (per-agent API and on-host `getstatus`). Prefer the systemd unit ([L-AGENT-009](../agent/L-AGENT-009.md)).

# Evidence

Crontab entry verified after hardening (2026-07-04 to 2026-07-08)[^evidence]

[^evidence]: Field evidence
