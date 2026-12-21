---
type: "IDMC Lesson"
title: "Subagent traps: inherited effort, missing definitions, big joins, barriers"
description: "Subagents inherit the parent's reasoning effort, so one deep generation can exceed an agent's time window and return empty: pass a low effort level for bulk review and chunk inputs (for example 24 claims or fewer per ag…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-082"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Subagent traps: inherited effort, missing definitions, big joins, barriers

Subagents inherit the parent's reasoning effort, so one deep generation can exceed an agent's time window and return empty: pass a low effort level for bulk review and chunk inputs (for example 24 claims or fewer per agent). `Agent type '<name>' not found` means the agent definition files are missing or the host was not restarted after adding them. Build large deterministic joins and matrices in code from agents' structured partial results; one agent asked to emit the whole matrix thrashed. A workflow barrier over parallel agents stalls on its slowest agent under a shared rate limit; a pipeline shape avoids that.

# Evidence

Stalls stopped after low effort plus chunking; a stalled matrix agent was replaced by a deterministic script[^evidence]

[^evidence]: Field evidence
