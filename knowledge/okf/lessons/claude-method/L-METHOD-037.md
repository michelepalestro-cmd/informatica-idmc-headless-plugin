---
type: "IDMC Lesson"
title: "The wall is usually a UI-only final step or a gate, rarely licensing"
description: "When a capability looks blocked, assume first that reads and runs work and the missing piece is a UI-only final action (a publish, a deploy, an accept), a spend gate or a production-cutover gate."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-037"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The wall is usually a UI-only final step or a gate, rarely licensing

When a capability looks blocked, assume first that reads and runs work and the missing piece is a UI-only final action (a publish, a deploy, an accept), a spend gate or a production-cutover gate. Prepare everything headless up to that step (specs, worklists, clones), hand over one precise UI step, and later re-test the step's headless route by capturing the UI's own API call. Keep purchase conversations for engines genuinely absent from every agent.

# Evidence

Of 44 catalogued walls in one program almost none were licensing; many September 'UI-only' steps later proved headless[^evidence]

[^evidence]: Field evidence
