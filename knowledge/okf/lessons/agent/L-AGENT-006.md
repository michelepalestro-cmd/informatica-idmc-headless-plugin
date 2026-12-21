---
type: "IDMC Lesson"
title: "Run consoleAgentManager from the agentcore directory"
description: "`consoleAgentManager.sh` sources `./version.sh` relative to the current directory, so calling it by absolute path dies with 'cannot open ./version.sh' and looks like a dead agent."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-006"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run consoleAgentManager from the agentcore directory

`consoleAgentManager.sh` sources `./version.sh` relative to the current directory, so calling it by absolute path dies with 'cannot open ./version.sh' and looks like a dead agent. Use `su - <agentuser> -c 'cd <agent_home>/apps/agentcore && ./consoleAgentManager.sh getstatus'` and expect READY.

# Evidence

Observed 2026-07-26[^evidence]

[^evidence]: Field evidence
