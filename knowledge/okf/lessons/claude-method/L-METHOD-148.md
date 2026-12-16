---
type: "IDMC Lesson"
title: "Claude Code reaps a laptop background shell under memory pressure: run multi-hour IDMC orchestrators on a server, with a done-ledger"
description: "A 6-hour off-peak profiling runner started as a Claude Code background command on a laptop was stopped after about 2 h, with the message 'stopped because the system is running low on memory'."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-148"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-05"}]
stale_after: "2027-03-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Claude Code reaps a laptop background shell under memory pressure: run multi-hour IDMC orchestrators on a server, with a done-ledger

A 6-hour off-peak profiling runner started as a Claude Code background command on a laptop was stopped after about 2 h, with the message 'stopped because the system is running low on memory'. The harness tells the session not to restart it on its own (the reaper can be turned off with CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1). Nothing broke in IDMC, because the runner submitted one profile at a time and kept a ledger of finished ones. But the work stopped until a human came back, and the laptop also had to stay awake and online for the whole window. Run long orchestrators on the agent VM or another server, detached (setsid/nohup or a scheduler, [L-ENV-006](../environment-ops/L-ENV-006.md)), with a resumable ledger. Keep only short polls in the chat session. Refines [L-ENV-006](../environment-ops/L-ENV-006.md).

# Evidence

Runner killed at 02:21Z after 22 of 315 profiles; 0 IDMC jobs left running; restart resumes from the ledger (2026-11-05)[^evidence]

[^evidence]: Field evidence
