---
type: "IDMC Lesson"
title: "Wait on the exact agent label, not a substring"
description: "When polling for a subagent, lane or reviewer to finish, match its exact label or id."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-081"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Wait on the exact agent label, not a substring

When polling for a subagent, lane or reviewer to finish, match its exact label or id. A substring match fired early and a deploy went out before its review had finished.

# Evidence

An API was redeployed after the early trigger[^evidence]

[^evidence]: Field evidence
