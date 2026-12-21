---
type: "IDMC Lesson"
title: "Make restarts safe: an orphan reaper in ExecStartPre/ExecStopPost plus a port guard, both scoped to their own install"
description: "`agent_start.sh` respawns agentcore in place, which can leave engine JVMs and the Process Server's embedded Postgres behind; they hold ports and lock files and the next start stalls."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-013"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make restarts safe: an orphan reaper in ExecStartPre/ExecStopPost plus a port guard, both scoped to their own install

`agent_start.sh` respawns agentcore in place, which can leave engine JVMs and the Process Server's embedded Postgres behind; they hold ports and lock files and the next start stalls. Install a reaper as `ExecStartPre` and `ExecStopPost` in a drop-in (`/etc/systemd/system/<unit>.service.d/10-reap-orphans.conf`) plus a */5 cron check: it kills leftover processes of the agent user (TERM, 30 s, KILL) and refuses to start, loudly, while ports 7005/14479 or `*.mv.db` files are still held. Proven: kill -9 of agentcore and its respawn loop, then `systemctl restart`: 0 orphans and 20/20 engines RUNNING in about 6 min, with CDC and CAI unaffected. Add a Process Server port guard ([L-AGENT-073](../agent/L-AGENT-073.md)). When a second agent on the host also runs a Process Server (give its embedded Postgres its own port, for example 5434, and its own port guard, [L-AGENT-089](../agent/L-AGENT-089.md), [L-CAI-072](../cai/L-CAI-072.md)), scope every reaper and guard to its own install: count a port holder only if the PID belongs to that agent's OS user (`stat -c %U /proc/<pid>`), and count `*.mv.db` lock files only under that agent's home. An unscoped guard ('any holder of 7005/14479, any *.mv.db') refused every start of the first agent once the second agent's Process Server held 7005; it surfaced only at the next reboot. After a reboot check the agent process (`pgrep -u <agentuser> -c -f agentcore.impls.MainApp`, [L-AGENT-007](../agent/L-AGENT-007.md)), not the unit: a `Type=forking` + `RemainAfterExit=yes` unit reads `active (exited)` even when agentcore is dead.

# Evidence

Forced crash and restart: 0 orphans, 20/20 engines RUNNING in ~6 min (2026-09-26); after a host reboot an unscoped guard blocked every start of the first agent, and with the owner and path filter both agents started (2026-09-30)[^evidence]

[^evidence]: Field evidence
