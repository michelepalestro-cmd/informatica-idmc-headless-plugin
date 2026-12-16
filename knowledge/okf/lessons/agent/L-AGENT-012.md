---
type: "IDMC Lesson"
title: "Restart the agent detached from your session"
description: "`<agent_home>/apps/agentcore/infaagent shutdown`, then `nohup <agent_home>/apps/agentcore/infaagent startup &` (or `setsid ./agent_start.sh`, or tmux)."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-012"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Restart the agent detached from your session

`<agent_home>/apps/agentcore/infaagent shutdown`, then `nohup <agent_home>/apps/agentcore/infaagent startup &` (or `setsid ./agent_start.sh`, or tmux). A dropped SSH or IAP session in the middle of a startup can leave the agent down. After the restart, confirm all engines RUNNING (DIS `subState` 0) and re-test one connection.

# Evidence

8 engines RUNNING and JDBC test 200 after a nohup restart (2026-06-27); 23 engine processes back after a setsid restart (2026-07-06)[^evidence]

[^evidence]: Field evidence
