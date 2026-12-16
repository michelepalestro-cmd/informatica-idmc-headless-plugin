---
type: "IDMC Lesson"
title: "A chat 'yes' does not clear an auto-mode block on a production deploy: stage everything, then run the cutover with the user approving each step in ask mode"
description: "In auto mode the permission classifier refused a subagent's publish-and-switch of live CAI processes as a production deploy, and the user's approval typed in chat did not change that verdict."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-151"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A chat 'yes' does not clear an auto-mode block on a production deploy: stage everything, then run the cutover with the user approving each step in ask mode

In auto mode the permission classifier refused a subagent's publish-and-switch of live CAI processes as a production deploy, and the user's approval typed in chat did not change that verdict. Do not retry the action in pieces or through another agent ([L-METHOD-121](../claude-method/L-METHOD-121.md)). Keep the agent on staging, then have the user switch the session to the normal ask-each-time mode and run the scripted cutover step by step with their approval. That is narrower than adding a permanent allow rule. Refines [L-METHOD-121](../claude-method/L-METHOD-121.md).

# Evidence

one 'production deploy' denial on a cutover; staging continued; cutover parked for step-by-step approval (2026-10-12)[^evidence]

[^evidence]: Field evidence
