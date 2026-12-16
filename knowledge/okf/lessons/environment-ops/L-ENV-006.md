---
type: "IDMC Lesson"
title: "Launch long remote jobs detached and poll a log"
description: "Write the whole sequence to a script, ship it on its own, start it with `setsid` (or `nohup ..."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-006"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-17"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Launch long remote jobs detached and poll a log

Write the whole sequence to a script, ship it on its own, start it with `setsid` (or `nohup ... </dev/null > log 2>&1 &`) so it survives SSH and IAP drops, then poll the log for a done marker with short, independent calls. Do not ship and background in the same remote command (the pipe wrote 0 bytes). An orchestrator finalizes only on an explicit DONE sentinel, confirmed process death or a wall-clock limit, never on the end of an SSH output stream, and marks unrun lanes as not evaluated rather than failed. Newer evidence: [L-METHOD-148](../claude-method/L-METHOD-148.md).

# Evidence

Clean-slate redeploys completed despite SSH drops; 0 gap-filled lanes after the orchestrator fix[^evidence]

[^evidence]: Field evidence
