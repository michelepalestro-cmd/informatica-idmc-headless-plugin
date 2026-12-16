---
type: "IDMC Lesson"
title: "Make sshd OOM-immune on a database host that also runs a Secure Agent, or memory pressure locks you out exactly when you need in"
description: "On an 8 GB host running a warehouse plus a full Secure Agent (about 10 JVMs of 300-550 MB), sshd could not fork at about 2 GB available: logins failed with 'kex_exchange_identification: Connection reset by peer' and the…"
tags: ["environment-ops", "recipe", "550"]
x-idmc-id: "L-ENV-103"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-01"}]
stale_after: "2026-11-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make sshd OOM-immune on a database host that also runs a Secure Agent, or memory pressure locks you out exactly when you need in

On an 8 GB host running a warehouse plus a full Secure Agent (about 10 JVMs of 300-550 MB), sshd could not fork at about 2 GB available: logins failed with 'kex_exchange_identification: Connection reset by peer' and the provider's own agent rebooted the box three times in one day. Add a drop-in `/etc/systemd/system/ssh.service.d/10-oom-immune.conf` with `[Service] OOMScoreAdjust=-1000` (auth children inherit it), add swap, cap the database server memory, add a second break-glass key, and create provider monitoring alerts for memory, load and disk (there were none). Do not install fail2ban with defaults on a host whose port 22 is limited to a corporate proxy range: the 'invalid user' log lines came from the operator's own proxy egress, and banning it is the lockout. The durable fix remains moving the agent off the database host ([L-AGENT-052](../agent/L-AGENT-052.md)).

# Evidence

3 reboots in one day, load1 up to 11.7 on 4 vCPU; OOMScoreAdjust -1000 verified on the unit and the live process after a reboot (2026-08-01)[^evidence]

[^evidence]: Field evidence
