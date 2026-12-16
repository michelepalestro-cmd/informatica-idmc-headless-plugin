---
type: "IDMC Lesson"
title: "A message to a running background agent starts a second copy of it"
description: "Sending a message to a subagent or workflow agent that is still running does not reach the running copy: the harness resumes the agent from its transcript in a new process, so two copies then work the same task, the sam…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-128"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A message to a running background agent starts a second copy of it

Sending a message to a subagent or workflow agent that is still running does not reach the running copy: the harness resumes the agent from its transcript in a new process, so two copies then work the same task, the same UI session and the same objects in parallel. Do not message running agents. Read the output file for progress, wait for the completion notice, then resume the agent with the message. If it already happened, stop one copy at once and give the other sole ownership.

# Evidence

two copies of one agent writing the same scratch files after one message; stopping the parent workflow stopped the original[^evidence]

[^evidence]: Field evidence
