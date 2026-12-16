---
type: "IDMC Lesson"
title: "Code-edit traps"
description: "Inserting a helper between a decorator and its `def` binds the decorator to the helper and silently unregisters the original route; anchor edits on the decorator plus def as one unit."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-109"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Code-edit traps

Inserting a helper between a decorator and its `def` binds the decorator to the helper and silently unregisters the original route; anchor edits on the decorator plus def as one unit. A gate that decides a legacy script is live by substring-matching a marker string also flags a retired file that only mentions the marker in a comment: match the activation, not the string.

# Evidence

A route restored and 142 tests passing; a false 'live shadow' flag cleared[^evidence]

[^evidence]: Field evidence
