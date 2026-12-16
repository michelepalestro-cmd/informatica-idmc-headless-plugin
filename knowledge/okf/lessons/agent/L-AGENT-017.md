---
type: "IDMC Lesson"
title: "Set agent memory and CPU limits with systemctl set-property, and make sure every agent process and heap fits inside the cap"
description: "`systemctl set-property <unit> MemoryHigh=12G MemoryMax=14G CPUWeight=100 IOWeight=100` applies live without a restart."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-017"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Set agent memory and CPU limits with systemctl set-property, and make sure every agent process and heap fits inside the cap

`systemctl set-property <unit> MemoryHigh=12G MemoryMax=14G CPUWeight=100 IOWeight=100` applies live without a restart. Persistent set-property drop-ins land in `/etc/systemd/system.control/<unit>.d/` and take precedence over `/etc/systemd/system/<unit>.d/`; with `--runtime` the change is lost at reboot. Check throttling in the unit's `memory.events` (`high=0` means never throttled) and PSI (`/proc/pressure/cpu`, `memory`). Add swap for idle JVM pages if RAM is tight (a second swapfile with `nofail` in fstab). A cap works only if (1) every agent process runs inside it: an agent first started from an interactive SSH session lived in that session's scope, uncapped (8.8 GB RSS, 41 processes), while under its own unit it used 3.6 GB, so helper scripts that start or redeploy agent components must run through `systemd-run --scope --slice=<agent-slice>`; (2) the configured `-Xmx` of every agent JVM (agentcore, the DIS Tomcat, Mass Ingestion runtimes, other engines) plus the DTMs fits under it: about 9.5 GB of configured heap inside a 4 GB cap throttled constantly even when idle (`memory.events` high about 12 million, CPU throttled in 24% of periods at a 0.5-vCPU quota), so deselect unneeded services and lower their heaps, or raise the cap; and (3) there are no duplicate JVMs: three orphaned copies of the agent's Administrator app JVM (none bound to its port) pushed the slice over MemoryHigh (memory.pressure full avg10 62%), and killing them dropped pressure to 4% and freed about 1 GB. Read `memory.events`, `memory.pressure` and `cpu.stat` (`nr_throttled`) under `/sys/fs/cgroup/<slice>/` to see the cap biting.

# Evidence

Limits raised live 2026-09-29 00:00Z; unit never throttled; second 8 GB swapfile active; an agent moved into its slice went from 8.8 GB to 3.58 GB RSS, and killing 3 orphan JVMs cut memory pressure from 62% to 4% (2026-10-03)[^evidence]

[^evidence]: Field evidence
