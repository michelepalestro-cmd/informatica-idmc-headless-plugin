---
type: "IDMC Lesson"
title: "Target-side capacity bills separately from IPUs"
description: "Warehouse or target capacity is its own bill."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-014"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Target-side capacity bills separately from IPUs

Warehouse or target capacity is its own bill. A pay-as-you-go Microsoft Fabric capacity bills per second while Active, idle or not, and costs nothing only while paused (July 2026, East US 2 public pricing: an F2 was about $0.36 per CU-hour, about $262 a month 24x7). For parity tests or demos keep a small capacity paused, resize up only for the window, then scale back and pause.

# Evidence

Azure pricing read (2026-07-04)[^evidence]

[^evidence]: Field evidence
