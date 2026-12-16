---
type: "IDMC Lesson"
title: "Ask on the board before acting on a sudden data drop, and keep the pre-drop backup"
description: "If a nightly dump or a table count collapses unexpectedly, do not change alert thresholds or \"repair\" data first: post the evidence (row counts, delete counters, earliest timestamps, backup location) as a question to th…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-083"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ask on the board before acting on a sudden data drop, and keep the pre-drop backup

If a nightly dump or a table count collapses unexpectedly, do not change alert thresholds or "repair" data first: post the evidence (row counts, delete counters, earliest timestamps, backup location) as a question to the owning session, keep the last good dump, and act only after the cause is confirmed; it may be an intended reset.

# Evidence

A 220 MB to 19 MB drop was an intended reset; the owner confirmed before any change[^evidence]

[^evidence]: Field evidence
