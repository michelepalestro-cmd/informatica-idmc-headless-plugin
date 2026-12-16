---
type: "IDMC Lesson"
title: "After editing a safety switch, assert it actually changed"
description: "A purge script's \"validate\" mode once ran as \"apply\" because a string replacement silently failed to match."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-015"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After editing a safety switch, assert it actually changed

A purge script's "validate" mode once ran as "apply" because a string replacement silently failed to match. After any edit to a dry-run/apply flag, a feature flag or a guard, read the new value back (or print it) and assert it before running the script.

# Evidence

Validate ran as apply[^evidence]

[^evidence]: Field evidence
