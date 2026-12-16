---
type: "IDMC Lesson"
title: "A rejected or interrupted tool call may already have run: read back and report"
description: "When a user rejects or interrupts a call mid-run, the server-side work may still have happened (68 FRS deletes had landed)."
tags: ["org-cleanup", "law"]
x-idmc-id: "L-CLEAN-017"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A rejected or interrupted tool call may already have run: read back and report

When a user rejects or interrupts a call mid-run, the server-side work may still have happened (68 FRS deletes had landed). Read back the real state and report exactly what happened before continuing.

# Evidence

68 deletes found after the rejection (2026-09-28)[^evidence]

[^evidence]: Field evidence
