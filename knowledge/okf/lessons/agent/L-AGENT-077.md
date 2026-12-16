---
type: "IDMC Lesson"
title: "An agent in a lifecycle restart loop is fully down in each trough"
description: "A runtime environment can enter a recurring lifecycle (LCM) crash/restart loop: hundreds of restart events a day, agentcore doing USER_REQUEST shutdowns, and troughs of about 5 minutes in which the agent reads `active=F…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-077"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An agent in a lifecycle restart loop is fully down in each trough

A runtime environment can enter a recurring lifecycle (LCM) crash/restart loop: hundreds of restart events a day, agentcore doing USER_REQUEST shutdowns, and troughs of about 5 minutes in which the agent reads `active=False` and all engines STOPPED before `agent_start.sh` brings it back. Scheduled runs that land in a trough fail. Look at 'Service Status Distribution' lines in agentcore.log and the restart count before trusting a single health read.

# Evidence

462 restart events in one day with ~5 min troughs (2026-07-05)[^evidence]

[^evidence]: Field evidence
