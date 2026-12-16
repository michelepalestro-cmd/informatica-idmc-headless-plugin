---
type: "IDMC Lesson"
title: "A tool call the user rejected may already have run: read back before reporting"
description: "When a user interrupts or rejects a tool call, the request may already have reached the server."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-021"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A tool call the user rejected may already have run: read back before reporting

When a user interrupts or rejects a tool call, the request may already have reached the server. Before saying that nothing happened, read the affected objects back and report what actually changed.

# Evidence

68 FRS deletes had already landed when a call was rejected mid-run[^evidence]

[^evidence]: Field evidence
