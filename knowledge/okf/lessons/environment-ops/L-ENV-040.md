---
type: "IDMC Lesson"
title: "A read-only host watcher when two Secure Agents share one VM"
description: "Log one line a minute: MemAvailable, free swap, load, free disk on the data volume, each agent unit's memory and active state, each agent user's summed RSS and Java process count, the ports the second agent listens on w…"
tags: ["environment-ops", "process"]
x-idmc-id: "L-ENV-040"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A read-only host watcher when two Secure Agents share one VM

Log one line a minute: MemAvailable, free swap, load, free disk on the data volume, each agent unit's memory and active state, each agent user's summed RSS and Java process count, the ports the second agent listens on with a clash check against the first agent's critical ports (7080, 7443, 8443, 7005, 14479, 5432), app container health, and each agent's service-status line and recent ERROR count. Stop it after a few hours. It shows capacity trouble before jobs fail.

# Evidence

The watcher log was kept through a cutover[^evidence]

[^evidence]: Field evidence
