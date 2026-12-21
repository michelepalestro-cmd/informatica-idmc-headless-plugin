---
type: "IDMC Lesson"
title: "Before staging a full lane, add missing reads and keep it exclusive with subset lanes"
description: "A full lane that shares targets with smaller event lanes must never run at the same time as them."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-127"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before staging a full lane, add missing reads and keep it exclusive with subset lanes

A full lane that shares targets with smaller event lanes must never run at the same time as them. Its declared reads were incomplete (reads through raw views were missing), which would let a task start before its input landed. Fix the declared reads, or add barriers, before staging. If an IDMC schedule starts the full lane, unbind it and let the orchestrator start it inside the slot window.

# Evidence

4 undeclared landing reads through raw views found before the switch[^evidence]

[^evidence]: Field evidence
