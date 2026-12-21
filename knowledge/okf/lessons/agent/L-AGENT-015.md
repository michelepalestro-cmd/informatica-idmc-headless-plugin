---
type: "IDMC Lesson"
title: "Run a second Secure Agent on the same host"
description: "Give it its own OS user, home and install directory (its own singleton lock and environment) and a separately named systemd unit: `Type=forking`, `RemainAfterExit=yes`, `KillMode=control-group`, `User=<agentuser2>`, no…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-015"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run a second Secure Agent on the same host

Give it its own OS user, home and install directory (its own singleton lock and environment) and a separately named systemd unit: `Type=forking`, `RemainAfterExit=yes`, `KillMode=control-group`, `User=<agentuser2>`, no `Restart=`, and an `ExecStartPre` guard that refuses to start while a manual instance runs (match with a `[.]` pattern such as `pgrep -f '<agent_home2>/apps/agentcore[.]...'` so pgrep does not match the guard itself; the first attempt was refused by its own guard). Add `MemoryHigh`/`MemoryMax` and `CPUWeight`/`IOWeight` so it cannot starve the first agent or the apps. Deny the new user read access to the applications' secret files, and share file-lane directories through a group-writable directory instead of the first agent's home. Expect exactly one agentcore MainApp per install directory.

# Evidence

Second agent READY under systemd, 7 services RUNNING, 0 ERROR lines, peak unit memory 5.2 GB with memory.events high=0, first agent's pid unchanged (2026-09-28)[^evidence]

[^evidence]: Field evidence
